# D05 · 宏观地理数据

本页是 [D05 世界生成总纲](WORLD_GENERATION.md) 的权威子契约，2026-12-01 B02-05 按用户要求从原D05原文迁移；下方保留原文、原日期与固定验证证据。段末“下一项”、当时CI和访问状态是历史交付记录，不代表当前任务状态；当前进度见 [项目状态](../PROJECT_STATUS.md)，实际验证归 [OPEN_WORLD_01](../validation/OPEN_WORLD_01.md)。不改变原设计或验收。

## 宏观地理数据契约（B02-02，2026-12-01）

状态：研究接口设计完成，真实数据字节尚未取得，正式适配未实施。依据 [ADR014](../decisions/ADR-014-HEXAGONAL_EARTH.md)、ADR015与原D05。私人研究以实际可用性和技术效果为准，商业/公开再分发审计延后；受限数据仅本地隔离。以下为方案B的研究规格及待实测参数，不是正式地图采用批准或新生成器版本。当前 prototype-0.1 仍使用原纯程序生成器；不改变Tile、Chunk、Region、Seed、唯一世界、原D05生成规则或存档。

### 1. 数据输入与获取

本轮实际读取[官网](https://hexagonal.earth/)及[来源清单](https://hexagonal.earth/maps/sources.json)（203行抓取文本）。下列形状、编码为上游声明，不是本地解码结果。优先使用上游准备好的栅格，不依赖六角网页程序；原始来源仅作为同源离线重建候选，不等于自动替换或字节等价。

| 层/ID | 入口与版本 | 预期结构 | 用途及未决 |
|---|---|---|---|
| H | [height/manifest.json](https://hexagonal.earth/maps/height/manifest.json)，来源清单声明原21600×10800、8位灰度、经纬等距矩形，NASA/GEBCO衍生合成 | 原灰度、低分辨率overview、6个全分辨率tile、1像素环绕gutter；实际tile名/范围/gutter方向待读manifest | 相对高度、海陆候选；143是合成背景灰值，不是正式海平面阈值，不称米制DEM |
| E | [ecology-data-v2.png](https://hexagonal.earth/maps/ecology-data-v2.png)，1440×720 | RGB：R为Holdridge类别（0海洋、254未分类陆地、有效类别1–38，具体以枚举为准）；G深度类别0–4；B海表温度 | 陆地生态先验非实测温湿度；海温不得作陆温；各通道独立，G精确bin映射待核 |
| R | [river manifest](https://hexagonal.earth/maps/hydrorivers/v2/manifest.json)、[mobile level-12](https://hexagonal.earth/maps/hydrorivers/v2/mobile/level-12.png)；hydrorivers/v2/{desktop,mobile}/level-{1..12}.png | HydroRIVERS v1.0衍生掩码；desktop4320×2160、mobile1440×720；累计平均流量阈值10000/5000/2000/1000/500/200/100/50/30/20/10/5 m³/s；声明归一距离/名义宽度，具体通道、alpha、比例和缺失码未知 | 宏观河流候选走廊、密度，不是河网拓扑、流向、阶次或游戏碰撞宽度；必须实测解码，不猜通道 |
| L | [Holdridge原始ZIP](https://datadownload-production.s3.dualstack.us-east-1.amazonaws.com/Holdridge_Life_Zones.zip)，Leemans 1992、1931–1960气候基准，原生0.5° | ZIP内文件名、CRS、NoData、编码待核 | E同源重建候选，不凭0.25°输出提高真实精度 |
| S | [NOAA OISST v2 climatology](https://downloads.psl.noaa.gov/Datasets/noaa.oisst.v2/sst.ltm.1991-2020.nc)，1991–2020，原生1° | NetCDF，须核变量/单位/轴/月序/missing/scale/offset；E按12月天数加权年均 | E海洋B通道同源重建；B=0缺失，否则温度=(B-1)/4-5 °C；0.25°C为编码步长非测量精度 |
| D | [Natural Earth bathymetry](https://naturalearth.s3.amazonaws.com/10m_physical/ne_10m_bathymetry_all.zip)，bins 200/1000/2000/4000m | ZIP矢量，实际CRS、几何及属性待验 | E海洋G通道候选，不参与陆地米制高程 |
| V | [HydroRIVERS v1.0下载页](https://www.hydrosheds.org/products/hydrorivers)，[全球Shapefile](https://data.hydrosheds.org/file/HydroRIVERS/HydroRIVERS_v10_shp.zip)、[亚洲Shapefile](https://data.hydrosheds.org/file/HydroRIVERS/HydroRIVERS_v10_as_shp.zip) | 产品页标全球544MB、亚洲91MB（非本地实测大小）；实际属性、CRS、连接字段待核 | R同源矢量候选；原始产品集水面积≥10km²或平均流量≥0.1m³/s，R阈值最低5m³/s，不能混称同一网络 |
| N | [NASA topography/bathymetry](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/topography-bathymetry-maps/)（73934/73963均重定向此页） | H原始来源线索，具体合成输入及步骤待证 | 不自行制造与H等价快照；预着色图、Blue Marble彩色图与国界不作为数值输入 |

实际8个HTTP Range请求均DNS失败，网页两manifest与两PNG也未能读取；HydroRIVERS原始ZIP链接已定位，网页工具不支持ZIP，未获字节。详见[实际验证](../validation/OPEN_WORLD_01.md)。H/E/R均未验收，先取得小样本/manifest再取全量；无须先下载全球矢量包才能核对低分辨率掩码。无上游源码仍可独立实现采样器。

### 2. 坐标与尺度（研究规格）
- 世界保留有符号整数Tile、x向东/y向南的候选映射、32px方格、Chunk32、Region512；全局Tile查询，不能每Chunk重新归一化、随机偏移或把屏幕像素当经纬度。负数floor不变。
- 研究profile固定lon0/lat0、正有理数增量dLon/dLat、轴向、有效矩形、采样版本及源空间元数据。候选Tile中心公式 lon=lon0+(x+1/2)·dLon，lat=lat0−(y+1/2)·dLat；用有理数/固定点。不是正式世界经纬度或真实米/Tile比例。
- 仅当源确认覆盖整球等距矩形、北朝上、无额外边框/翻转时，W×H像元中心公式 u=((lon+180) mod 360)·W/360−1/2，v=(90−lat)·H/180−1/2。mod为非负余数，源经度索引mod W；纬度[-90,90]内v钳制[0,H−1]，越界拒绝，不环绕纬度。其他CRS、裁切/像元注册按空间元数据，不能套公式。
- 经度环绕仅源接缝，不连接游戏左右边界或重复拼贴地球。profile有效域须包含所需halo，域外OUT_OF_COVERAGE。正式采用前验证原±1,000,000技术上限下完整策略、出生区及边缘；有限源与长途虚构世界融合由B02-03/04实测，不能暗中缩小世界或沿边界重复数据。
- H双线性、确定性量化；R/G分类最近邻，平局取较大索引（极点钳制，经度环绕），不插值类别ID；B先解码有效温度再插值，四邻有缺失则标记缺失（不做补洞）。R河流掩码需先核实通道再确定采样。舍入、字节序、量化版本固定，禁止颜色管理/GPU过滤改变权威取样。
- 赤道1°约111.2km：H 1/60°约1.85km；E显示1/4°约27.8km、Holdridge原生1/2°约55.6km、OISST原生1°约111.2km；R桌面1/12°约9.27km、移动1/4°约27.8km。经向尺度乘cos(lat)，不等面积。研究对比初值H每像元64/128/256 Tile，步长1/(60·P)°/Tile，原生生态像元约30P Tile、R桌面显示像元约5P Tile。只用于候选尺度比较，不是最终取值，实际域须满足纬度/halo约束，不变更世界上限。地貌细节、山坡、岸线、小溪、道路与村庄由D05程序生成，不放大真实栅格当地图贴图。

### 3. 固定快照及数据接口
获取：源清单→本地临时文件→检查HTTP状态/实际长度/魔数→SHA-256→解码/尺寸/空间元数据/通道/值域校验→规范化切片→完整校验后原子发布。重定向记录最终地址；URL、ETag、网页日期不能替代hash。ZIP校验路径/文件数/解压体积；PNG检查bit depth/color type/channel；NetCDF检查CF坐标、fill/missing、scale_factor/add_offset。工具/参数版本固定。缺真实字节不填伪造文件名、hash、NoData或成功状态。
- SnapshotManifest逻辑字段：schemaVersion、sourceProfileId；各层sourceId/sourceVersion/requestURL/finalURL/retrievedAt/byteLength/sha256、format/CRS/bounds/width/height/axisOrder/pixelRegistration/channelEncoding/noData；decoderVersion/normalizerVersion/采样量化版本；规范化分片索引（坐标、尺寸、字节、hash）；mappingProfile（坐标、尺度、有效域、必需层）；manifestHash。未取文件hash为空、UNVERIFIED、不可加载。manifestHash候选为固定字段顺序UTF-8规范清单SHA-256（排除自身），机器化序列化及黄金向量待G3锁定。
- 规范化候选为行主序、北朝上、明确通道的无压缩整数块；H U8、E通道U8、温度解码为四分之一摄氏度整数，独立有效位图/缺失状态；多字节明确little-endian与固定单位。河流格式待实测。实际块尺寸、压缩和overview由性能试验确定，不新增正式依赖。
- 逻辑只读接口 open(snapshotId,mappingProfile)→READY或错误；sample(globalTileX,globalTileY)→{heightRelative,landClass,depthClass,sstQuarterC,riverEvidence,validity,sourceSnapshotId}。字段各自有效状态；I/O预取在生成函数外，Region/Chunk仅消费已验证不可变采样。权威生成不依赖网页/DOM/Phaser；宏观数据只是先验，碰撞、河流端口、道路和资源ID仍由D05生成。
- 独立研究测试世界记录seed/generatorVersion/snapshotHash/mappingProfileHash；若正式采用，数据身份纳入兼容版本，持久字段和客户端分发由B02-03/B04/G3细化。当前不改数据库/worldId/epoch；prototype-0.1独立对照，不是缺数据时自动回退。

### 4. 缓存和失败语义
外网请求仅发生准备阶段，游戏tick不依赖外部网站。样本、原始/派生文件和缓存本地隔离，不提交公开仓库或未确认素材；按ADR015保留来源。H原灰度233,280,000B≈222.47MiB；E RGB≈2.97MiB；R桌面单通道每级≈8.90MiB、12级约106.79MiB，移动每级≈0.99MiB；实际通道、压缩、复制与纹理内存未测。不能把全图放入手机首屏。磁盘按内容hash只读；分片key含snapshotHash/normalizerVersion/layer/tileIndex；区域key另含seed/generatorVersion/mappingProfileHash/regionX/Y。同key并发合并、全局边界同采样；按字节/引用LRU与AOI预取，不按玩家复制全量数据。D12原Region LRU服务端64/客户端16、3×3活跃/5×5加载、首屏10MB、PC512MiB/手机256MiB目标保留；分片内存限额待实测。服务器权威，客户端只取验证的必要局部数据/权威结果；不跨版本混用缓存。

| 研究错误语义 | 处理 |
|---|---|
| DNS/超时/HTTP/中断 | 记录URL、时间、错误和次数，有限重试或人工重试，临时文件不发布；游戏不阻塞外网 |
| DATA_MISSING / INTEGRITY_MISMATCH | 必需层、清单/文件/hash缺失或不符，拒绝READY；保留旧有效快照，不冒充当前版本 |
| UNSUPPORTED_FORMAT / INVALID_METADATA | CRS、编码、尺寸、通道、值域、缺失码不明或矛盾，停止解析，不猜 |
| OUT_OF_COVERAGE / NO_DATA | 源越界或缺失，必需输入失败则区域不可加载；可选层只按固定profile缺失语义，不临时换规则 |
| SNAPSHOT_VERSION_MISMATCH | 与世界/profile/生成器/客户端版本不符，拒绝生成或复建；加载正确版本或明确迁移/测试世界 |
| CACHE_EXHAUSTED / LOAD_PENDING | 释放无引用缓存、限预取、待权威数据齐全后重试；未加载/失败地块不可通行，不生成永久假资源、不影响已有增量 |
错误为文档级语义标签，不是现有协议错误码，B04统一。

### 5. 实际验证及剩余门禁
本轮本地Python fractions精确有理数4×2人工栅格，10组断言全部通过（中心、经度接缝、双线性、分类平局、极点、负Chunk/Region、非法纬度、逆序、共享全局坐标等式）；1027点量化行SHA、计算口径及8次真实网络失败见[OPEN_WORLD_01](../validation/OPEN_WORLD_01.md)。共享边界断言仅为同一坐标等式，不是独立Region生成或河流拼接测试。未实现项目采样器、未比较JS双端、未解码真实数据，不能通过WORLD01–06或T02–04/T15。
HE-B01/B03需取得H/E/R实际样本/清单、来源/hash、真实解码/方向/通道/值域/接缝验证，再对照原生成器同seed与固定profile，验证宏观/局部地貌、正负Region、出生可达、内存/缓存、实际渲染。B02-03–08细化契约，G3实现实测，用户确认前不正式采用。正式尺度/分片及有限源融合不在本任务锁定；实际获取受阻不阻塞后续文档设计，但阻塞真实适配和正式采用。



**2026-12-01 联网复查更新：** [实际验证](../validation/OPEN_WORLD_01.md)记录三份JSON成功；H六分片及overview、R桌面与移动24层、E及continents均404。H清单声明overview 5400×2700、tile 7200×5400、gutter 1；R清单声明R距离/名义半径×64（255外部）、G名义像素宽×64、B保留，尚无栅格实际解码。原始Holdridge（全球、含TIFF及多边形Shapefile）与HydroRIVERS（亚洲分包、线Shapefile）完整ZIP通过CRC及头部检查；[ETOPO 2022 60角秒全球GeoTIFF](https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/60s/60s_surface_elev_gtif/)入口206/魔数正确，[ERDDAP](https://oceanwatch.pifsc.noaa.gov/erddap/griddap/ETOPO_2022_v1_60s.html)局部61×61点已完整解析，米制高程非原H灰度。按已确认优先级研究这些回退输入，尚需地理同域、实际CRS/字段/解码、分类转换、确定性和持久快照验证；不锁定正式数据、比例或生成器。研究样本未公开上传。