"""Private research source probe; never stores or publishes map payloads."""
import hashlib
import json
import struct
import sys
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor

BASE = 'https://hexagonal.earth/maps/'
TARGETS = (
    ('sources', 'sources.json', 'json', None),
    ('height_manifest', 'height/manifest.json', 'json', None),
    ('river_manifest', 'hydrorivers/v2/manifest.json', 'json', None),
    ('ecology', 'ecology-data-v2.png', 'png', (1440, 720)),
    ('river_mobile', 'hydrorivers/v2/mobile/level-12.png', 'png', (1440, 720)),
    ('river_desktop', 'hydrorivers/v2/desktop/level-12.png', 'png', (4320, 2160)),
    ('continents', 'continents.png', 'png', (4320, 2160)),
)
LIMIT = 64 * 1024 * 1024


def inspect(payload, kind, expected):
    if kind == 'json':
        obj = json.loads(payload)
        if not isinstance(obj, dict):
            raise ValueError('expected JSON object')
        return {'keys': sorted(obj)}
    if len(payload) < 33 or payload[:8] != b'\x89PNG\r\n\x1a\n' or payload[8:16] != b'\x00\x00\x00\rIHDR':
        raise ValueError('invalid PNG header')
    w, h, depth, color = struct.unpack('>IIBB', payload[16:26])
    if (w, h) != expected:
        raise ValueError(f'unexpected PNG dimensions: {w}x{h}')
    return {'width': w, 'height': h, 'bit_depth': depth, 'color_type': color}


def probe(target):
    name, path, kind, expected = target
    result = {'id': name, 'url': BASE + path}
    try:
        req = urllib.request.Request(result['url'], headers={'User-Agent': 'Infinite-Valley research probe/1'})
        with urllib.request.urlopen(req, timeout=20) as response:
            result.update(http=response.status, final_url=response.geturl(), content_type=response.headers.get('Content-Type'))
            payload = response.read((1024 * 1024 if kind == 'json' else LIMIT) + 1)
        if len(payload) > (1024 * 1024 if kind == 'json' else LIMIT):
            raise ValueError('response exceeds probe budget')
        result.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
        result.update(inspect(payload, kind, expected), status='HEADER_OK' if kind == 'png' else 'JSON_OK')
    except urllib.error.HTTPError as exc:
        result.update(status='HTTP_ERROR', http=exc.code)
    except (OSError, ValueError, UnicodeError) as exc:
        result.update(status='ERROR', error=str(exc))
    return result


def self_test():
    assert inspect(b'{"b":1,"a":2}', 'json', None) == {'keys': ['a', 'b']}
    header = b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR' + struct.pack('>IIBB', 1440, 720, 8, 2) + b'\x00' * 7
    assert inspect(header, 'png', (1440, 720)) == {'width': 1440, 'height': 720, 'bit_depth': 8, 'color_type': 2}
    for payload, kind, expected in [(b'[]', 'json', None), (b'<html>', 'png', (1, 1)), (header, 'png', (1, 1))]:
        try:
            inspect(payload, kind, expected)
        except ValueError:
            continue
        raise AssertionError('invalid payload accepted')
    print('5 synthetic inspection checks passed; no real PNG decoding')


from urllib.parse import urljoin, urlsplit


def declared_paths(value, manifest_url):
    if isinstance(value, dict):
        values = value.values()
    elif isinstance(value, list):
        values = value
    elif isinstance(value, str) and value.lower().endswith('.png') and '{' not in value:
        u = urljoin('https://hexagonal.earth/' if value.startswith('maps/') else BASE if value.startswith(('height/', 'hydrorivers/')) else manifest_url, value)
        parsed = urlsplit(u)
        return {u} if parsed.scheme == 'https' and parsed.netloc == 'hexagonal.earth' and parsed.path.startswith('/maps/') else set()
    else:
        return set()
    return set().union(*(declared_paths(v, manifest_url) for v in values))


def discover():
    paths = set()
    for path in ('height/manifest.json', 'hydrorivers/v2/manifest.json'):
        url = BASE + path
        try:
            with urllib.request.urlopen(url, timeout=20) as r:
                obj = json.loads(r.read(1024 * 1024 + 1))
            found = declared_paths(obj, url)
            print(json.dumps({'manifest': path, 'declared_png_urls': sorted(found), 'encoding': obj.get('encoding'), 'overview_size': obj.get('overviewSize'), 'tile_size': obj.get('tileSize'), 'gutter': obj.get('gutter')}), flush=True)
            paths.update(found)
        except (OSError, ValueError) as exc:
            print(json.dumps({'manifest': path, 'error': str(exc)}), flush=True)
    # Fixed public source URLs already documented in D05; only first 64 bytes.
    candidates = [(u, 'png') for u in sorted(paths)[:32]] + [
        ('https://datadownload-production.s3.dualstack.us-east-1.amazonaws.com/Holdridge_Life_Zones.zip', 'zip'),
        ('https://data.hydrosheds.org/file/HydroRIVERS/HydroRIVERS_v10_as_shp.zip', 'zip'),
        ('https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/60s/60s_surface_elev_gtif/ETOPO_2022_v1_60s_N90W180_surface.tif', 'tiff'),
    ]
    def sample(candidate):
        url, kind = candidate
        out = {'url': url, 'kind': kind}
        try:
            req = urllib.request.Request(url, headers={'Range': 'bytes=0-63', 'User-Agent': 'Infinite-Valley research probe/1'})
            with urllib.request.urlopen(req, timeout=15) as r:
                data = r.read(64)
                out.update(http=r.status, content_range=r.headers.get('Content-Range'), content_length=r.headers.get('Content-Length'), final_url=r.geturl(), bytes=len(data))
            magic = {'png': (b'\x89PNG\r\n\x1a\n',), 'zip': (b'PK\x03\x04',), 'tiff': (b'II*\x00', b'MM\x00*', b'II+\x00', b'MM\x00+')}
            out['signature_ok'] = data.startswith(magic[kind])
            if kind == 'png' and out['signature_ok'] and len(data) >= 26:
                out['width'], out['height'], out['bit_depth'], out['color_type'] = struct.unpack('>IIBB', data[16:26])
        except urllib.error.HTTPError as exc:
            out.update(http=exc.code, status='HTTP_ERROR')
        except (OSError, ValueError) as exc:
            out.update(status='ERROR', error=str(exc))
        return out
    with ThreadPoolExecutor(max_workers=4) as executor:
        for result in executor.map(sample, candidates):
            print(json.dumps(result), flush=True)


import csv
import io
import math
import zipfile


def inspect_zip(payload):
    with zipfile.ZipFile(io.BytesIO(payload)) as z:
        entries = [i for i in z.infolist() if not i.is_dir()]
        size = sum(i.file_size for i in entries)
        if size > 512 * 1024 * 1024 or len(entries) > 1000:
            raise ValueError('ZIP inspection budget exceeded')
        if z.testzip() is not None:
            raise ValueError('ZIP CRC failure')
        shapes = []
        for entry in entries:
            if entry.filename.lower().endswith('.shp'):
                with z.open(entry) as f:
                    header = f.read(100)
                if len(header) != 100 or struct.unpack('>I', header[:4])[0] != 9994 or struct.unpack('<I', header[28:32])[0] != 1000:
                    raise ValueError('invalid Shapefile header')
                shapes.append({'name': entry.filename, 'shape_type': struct.unpack('<I', header[32:36])[0]})
        return {'entries': len(entries), 'uncompressed_bytes': size, 'suffixes': sorted({i.filename.rsplit('.', 1)[-1].lower() for i in entries}), 'shapefiles': shapes, 'crc_ok': True}


def inspect_csv(payload):
    rows = list(csv.reader(io.StringIO(payload.decode('utf-8'))))
    if rows[:2] != [['latitude', 'longitude', 'z'], ['degrees_north', 'degrees_east', 'm']]:
        if not (len(rows) >= 2 and rows[0] == ['latitude', 'longitude', 'z'] and rows[1][:2] == ['degrees_north', 'degrees_east'] and rows[1][2:] == ['meters']):
            raise ValueError('unexpected ERDDAP CSV header/units')
    samples = [tuple(map(float, row)) for row in rows[2:]]
    if not samples or any(len(p) != 3 or not all(math.isfinite(v) for v in p) or p[2] == -99999 for p in samples):
        raise ValueError('invalid or missing sample')
    lats, lons, heights = zip(*samples)
    if len(set(zip(lats, lons))) != len(samples) or len(set(lats)) * len(set(lons)) != len(samples):
        raise ValueError('incomplete or duplicated grid')
    return {'rows': len(samples), 'latitudes': len(set(lats)), 'longitudes': len(set(lons)), 'latitude_range': [min(lats), max(lats)], 'longitude_range': [min(lons), max(lons)], 'elevation_m_range': [min(heights), max(heights)]}


def originals():
    targets = [
        ('holdridge', 'https://datadownload-production.s3.dualstack.us-east-1.amazonaws.com/Holdridge_Life_Zones.zip', 8 * 1024 * 1024, inspect_zip),
        ('hydrorivers_asia', 'https://data.hydrosheds.org/file/HydroRIVERS/HydroRIVERS_v10_as_shp.zip', 128 * 1024 * 1024, inspect_zip),
        ('etopo_sample', 'https://oceanwatch.pifsc.noaa.gov/erddap/griddap/ETOPO_2022_v1_60s.csv?z%5B(44):1:(45)%5D%5B(8):1:(9)%5D', 2 * 1024 * 1024, inspect_csv),
    ]
    for name, url, limit, fn in targets:
        out = {'id': name, 'url': url}
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'Infinite-Valley research probe/1'}), timeout=60) as r:
                out.update(http=r.status, final_url=r.geturl())
                payload = r.read(limit + 1)
            if len(payload) > limit:
                raise ValueError('response budget exceeded')
            out.update(bytes=len(payload), sha256=hashlib.sha256(payload).hexdigest())
            out.update(fn(payload), status='INSPECTED')
        except (OSError, ValueError, zipfile.BadZipFile) as exc:
            out.update(status='ERROR', error=str(exc))
        print(json.dumps(out), flush=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        self_test()
        assert declared_paths(['maps/hydrorivers/v2/mobile/level-12.png'], BASE + 'hydrorivers/v2/manifest.json') == {BASE + 'hydrorivers/v2/mobile/level-12.png'}
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, 'w') as z:
            z.writestr('test.txt', 'test')
        assert inspect_zip(buf.getvalue())['crc_ok']
        assert inspect_csv(b'latitude,longitude,z\ndegrees_north,degrees_east,m\n44,8,-50\n44,9,500\n45,8,100\n45,9,600\n')['rows'] == 4
        print('3 additional synthetic checks passed')
    elif sys.argv[1:] == ['--discover']:
        discover()
    elif sys.argv[1:] == ['--originals']:
        originals()
    elif not sys.argv[1:]:
        with ThreadPoolExecutor(max_workers=3) as executor:
            results = list(executor.map(probe, TARGETS))
        for result in results:
            print(json.dumps(result, ensure_ascii=False), flush=True)
        sys.exit(0 if all(r['status'] in ('HEADER_OK', 'JSON_OK') for r in results) else 1)
    else:
        sys.exit('usage: probe_hexagonal.py [--self-test|--discover|--originals]')
