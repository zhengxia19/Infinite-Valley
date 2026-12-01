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


if __name__ == '__main__':
    if sys.argv[1:] == ['--self-test']:
        self_test()
    elif not sys.argv[1:]:
        with ThreadPoolExecutor(max_workers=3) as executor:
            results = list(executor.map(probe, TARGETS))
        for result in results:
            print(json.dumps(result, ensure_ascii=False), flush=True)
        sys.exit(0 if all(r['status'] in ('HEADER_OK', 'JSON_OK') for r in results) else 1)
    else:
        sys.exit('usage: probe_hexagonal.py [--self-test]')
