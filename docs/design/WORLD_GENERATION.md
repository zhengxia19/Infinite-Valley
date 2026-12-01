# 无限地表世界生成 D05
v2.0 · 2026-11-27 · 算法契约与初始参数，待 G3 验证
依赖 D02、D03。非目标：地下层、地形自由雕刻、真实水文学/流体模拟。

**B02-01研究补记（2026-12-01）**：[ADR-014](../decisions/ADR-014-HEXAGONAL_EARTH.md)记录Hexagonal Earth宏观数据验证方向、实际访问结果及许可限制；仅作为研究候选，不替代以下D05规则，不更改方格、Seed/生成器版本、坐标或存档契约。实际尚未集成；B02-02研究规格见本文件末尾宏观地理数据契约。

## 坐标与确定性
Tile = 有符号整数 (x,y)，世界以地块计；Chunk 32×32；Region 16×16 Chunk = 512×512 Tile。chunkX=floor(x/32)，localX=x-32*chunkX（0..31），Y同理；region 用 floor 除法。禁止负数使用截断取整。设计安全上限 |tile|≤1,000,000，超过提示地图边界（技术保护、普通探索不可见，待测试）；绝不宣称数学无限。全局整数坐标用于逻辑；画面以当前 Chunk/原点重定位，避免 WebGL 浮点精度损失。ID 由 generatorVersion、seed、类型、全局坐标/模板实例和局部槽号导出。

管理员创建唯一世界时选择Seed，UTF-8 NFC固定编码，空值使用随机128位十六进制；固定哈希和 PRNG 实现及测试向量，严禁 Math.random/时间/加载顺序参与地图。算法函数纯输入输出；按层使用不同 salt，禁止共享会受加载顺序影响的 RNG。噪声实现及依赖锁版本，阈值附近采用量化结果，跨浏览器黄金测试通过才发布 generatorVersion。生成器升级不得让已有存档重建不同底图；见 D11。

## 生成管线
1. 全局连续宏观高度/湿度/温度场，Simplex 多尺度噪声（候选波长1024、256、64、16 tile、振幅1/.5/.25/.125；量化到整数）。五类区域：草地、森林、湿地/河流、丘陵/山地、海岸/沙滩；水域为地表类型而非第六生态群系。水域阈值和坡度待样片；草地优先出生。通过低频场生成多片大陆与岛屿，不模拟全球气候。
2. 区域级水系：每条共享边由 canonical edge key（两个 region 坐标排序）生成同一组河流通道与位置、宽度和切向；邻区必须共享接口。选择宏观高度较低的邻区为候选流向（同高以坐标总序破平，禁止逆序环）。区域内对通道使用粗网格最小代价路径+平滑样条，确定性排序；可在低地生成湖泊/海湾。源头可在区域内起始，终点必须接水面/湖或有效出口；不得无故断在区块/区域边界。不承诺真实全局水文学，避免递归追踪无界上游；G3 验证接缝、河流连贯与可达性，不达标修订 ADR。
3. 聚落与道路：每 Region 根据独立 salt 产生0–2候选锚点；检查干燥平坦地形、与水源的距离、模板足迹、周围 Region 候选。跨区冲突以全局稳定优先级选胜者；共享道路端口由同一 edge key 确定，粗网格寻路避开深水/陡坡，必要时桥梁。不强制所有远区道路都联网。预制村庄模板5种，出生点附近保证至少一个可达交易点。
4. 生物群系按温湿高、水距离确定；用多尺度区域分布减少噪声椒盐。资源/树木/动物出生点使用 coordinate hash 与邻域间距规则，建筑、路径和水体不被树木覆盖。跨边界大 sprite 由接地点所属 Chunk 唯一拥有，渲染查询含足够 halo。
5. 地块分类后按8邻域 bitmask autotile（角只有相邻边成立才连接），图集映射固定。对每 Chunk 使用至少1 tile 邻域生成；大对象/道路/水系通过更大的查询 halo；两侧从同一全局场采样。季节只改变视觉/资源状态，不改变基础地形和永久 ID。

## 出生与可达性
Seed 确定候选顺序，从原点附近搜索（初值半径256 tile）；要求5×5 连续可走公共出生草地，附近另有可申领的可建草地、100 tile 内淡水/木材/石材、256 tile 内可达交易点；以可走图 BFS 验证。若无候选，用固定版本的出生安全覆盖层在原点附近生成草地、资源、浅水边和桥/道路、交易点，覆盖层也确定性，不取随机 Seed 重试。禁止生成玩家无法离开的孤岛。普通玩家不得修改海拔、水体或自然村落。桥梁跨有限宽水格、两端接可走陆地；详见 D06。

## 生命周期
初始活跃3×3、加载5×5，以玩家 Chunk 为中心，额外按视口、移动方向预取；渲染范围与模拟范围分离，硬预算见 D12。服务器按兴趣范围并集请求权威生成 → 校验 epoch/generation → 加载共享增量 → 应用离屏结算 → 激活碰撞及发送区块状态；客户端 Worker 可重建同版 base 并应用权威快照。最后一个订阅者离开活跃范围才停模拟，确认持久化后释放缓存；客户端自行释放不可见view。失败或未加载地块为不可进入，显示轻量载入提示，绝不能虚空坠落。快速旅行须先确保目标 chunk 已载入、碰撞可用，再迁移玩家。地图探索按视口覆盖区域记 bitset；地图远处只读取已知摘要，不触发全量生成。

## 数据契约
ChunkBase: generatorVersion, cx, cy, terrain Uint16Array(1024), flags Uint8Array, biome Uint8Array, staticEntities[]；ChunkDelta: removed/respawnAt、地块改造、建筑/实体变更、lastSettledDay；每玩家 explored bitset 单独保存；所有字段使用稳定 ID。Region 缓存只保存可重算规划，LRU 回收。所有玩家共享唯一 worldId+epoch；可变状态服务端唯一权威，客户端只缓存兴趣范围快照/增量。玩家不得指定Seed、生成新世界或删除世界。

## 验收 WORLD01–06
同 seed/版本/坐标在服务器与客户端、逆序、并发、重新载入生成 byte-identical；至少30 seed×跨区域边界样例，正负坐标与原点，水岸/道路/资源无裂缝重复；每 seed 出生可达且资源充足；长途穿越1000 chunk 内存不持续增长；传送不落入障碍；保存后重新生成底图仍保留修改。用黄金 hash、截图、连通性自动测试和人工景观评审。初始波长、阈值、搜索半径和上限是设计者提出的可调初值，不是实测。

## 共享世界唯一性契约
服务器保存Seed及生成器版本、权威生成碰撞及基础资源，客户端可由服务端下发seed/version重建可见原始图块（公开seed不属于秘密，但正式观察API不揭示未探索资源）。不要求防止用户离线分析公开地形算法；隐藏私有资产/背包绝不下发。服务器 Chunk 生命周期采用所有在线角色兴趣范围并集、引用计数、LRU；附近3×3活跃、5×5加载初值，离屏按D25结算。客户端 Worker仅重建/装饰/寻路，不创造资源。生成消息与状态包均含worldEpoch、chunkRevision，拒绝旧epoch。服务器每个资源实例唯一，采集、建设、再生需原子验证占地和领地权限。出生安全区是所有玩家共用公共区，禁止圈占，出生点从安全格分配；出生交易点可达。区域规划与坐标细节继续有效。世界永久增量及探索地图分开：共享世界变化由服务端保存；每玩家个人探索/标记按身份保存，游客退出删除。长途、并发边界、两个玩家同地块同时操作纳入T20–T29。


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
