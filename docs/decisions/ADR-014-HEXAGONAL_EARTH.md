# ADR-014 · Hexagonal Earth 宏观地理数据研究

- 日期：2026-12-01；历史授权：2026-11-27。
- 状态：**研究方向已确认；实际数据集成 BLOCKED（当前访问/下载问题；商业及再分发许可审计已延后）；正式采用待验证及用户确认。** B02-01决策归档 DONE，B02-02研究数据契约 DONE；真实数据获取/适配仍BLOCKED，不代表正式地图采用。
- 适用：B02-01/02、G3-02/05；关联 ADR001/002/003/007/008/013、[D05](../design/WORLD_GENERATION.md)、[D18](../REFERENCES.md)、[D21](../../THIRD_PARTY_NOTICES.md)、[D17](../ROADMAP.md)。
- 仓库核查基线：[main @ 1055749](https://github.com/zhengxia19/Infinite-Valley/tree/105574916b8e626cea21d819d2f54d56a246dc22)。不替代原ADR003、D05的确定性方格世界契约，不变更已确认设计。

## 1. 背景及已确认范围
2026-11-27用户提出以 http://hexagonal.earth 作为本项目地图的可能性。历史建议B为借鉴真实地理数据构建虚构世界，仅用作宏观生成约束，保留现有Phaser、正方形网格、像素美术；用户随后明确回复“按建议执行”。当时执行口径是先验证数据获取与许可、仓库和预览入口；不直接替换正式地图引擎或生成算法，不把验证性尝试当作正式采用批准。历史助手报告仓库读取恢复，但外部GitHub和Hexagonal Earth域名无法解析，未完成真实数据下载、依赖安装或完整预览。此为历史对话记录，不是本轮下载实测或正式授权证明。用户批准的研究方向继续有效；任何实质地图方案变更需另行确认。
本次用户授权B02-01的文档归档和核查，不包含代码、资源、依赖、正式地图、世界Seed、坐标、存档或美术变更。

**2026-12-01用户后续确认（ADR015，覆盖此前许可前置口径）**：私人研究与测试，不因商业及再分发许可未闭合停止本地技术验证。第3节为已经核实的来源/许可事实，保留作为未来分发审计依据，不是当前研究评分或选型否决项。Holdridge、HydroRIVERS等可在适用的私人研究范围内作为候选数据；原始/衍生受限数据本地隔离，不能写入现有公开GitHub仓库。未改变原方案B，未证明已下载或已适配。

## 2. 项目身份、能力及真实访问结果
目标是 Alex Van de Sande 的 [Hexagonal Earth](https://hexagonal.earth/)，不是名称相似的 hexagonearth.com，也不是Esri的H3地理数据项目。官网为球面投影、六边形展开、Gosper层级、专题地图与地形视觉展示，提供可调方向、投影、河流与相对高度展示。它不是已经证实的游戏世界生成器、服务器、游戏碰撞系统或公开稳定的结构化地图API。
| ID | 2026-12-01验证对象/方法 | 实际结果 | 证据边界 |
|---|---|---|---|
| HE-01 | 通过网页检索打开 [官网](https://hexagonal.earth/) 与 [about](https://hexagonal.earth/about/) | 可读页面与来源说明 | 文本抓取成功；未实际运行浏览器交互、地图导出或WebGL |
| HE-02 | 读取官网明确链接的 [maps/sources.json](https://hexagonal.earth/maps/sources.json) | 可读取完整来源及编码描述（203行抓取文本） | 实际元数据获取成功；未下载对应栅格、未核对二进制内容、校验和或实际像素 |
| HE-03 | 官网指向的 [GitHub源码](https://github.com/alexvansande/hexagonal-world)、[LICENSE](https://github.com/alexvansande/hexagonal-world/blob/main/LICENSE)；另通过GitHub API读取仓库信息 | 两个网页链接均返回404，API GET /repos/alexvansande/hexagonal-world 同样404 NOT_FOUND | 不能判断仓库删除、转私有或改名；当前不能取得源码、commit及仓库许可原文，不推断无源码或不开放 |
| HE-04 | 网页方式尝试 [height manifest](https://hexagonal.earth/maps/height/manifest.json)、[river manifest](https://hexagonal.earth/maps/hydrorivers/v2/manifest.json)、[isometric](https://hexagonal.earth/isometric/) | 本轮网页工具未能读取 | 未取得HTTP状态，不宣称文件不存在 |
| HE-05 | 本轮隔离容器Python socket.getaddrinfo对hexagonal.earth及github.com；urllib.request.urlopen请求sources.json与ecology-data-v2.png | 两域名均 gaierror [Errno -3] Temporary failure in name resolution；两HTTP请求均URLError同一DNS原因 | 历史DNS阻塞在本容器重现；不是所有用户网络或网站宕机的证据。网页抓取服务能读元数据与容器失败可以同时成立 |
| HE-06 | 当前Infinite-Valley Git树、package.json、src/world/generator.ts | 无Hexagonal Earth/HydroRIVERS/Holdridge数据或集成路径；无其依赖，实际仍纯本地生成 | 未执行数据适配、双端一致性测试或游戏预览；现有原型CI不证明外部数据集成成功 |

## 3. 数据来源、技术价值及历史许可初核（分发审计证据，不作当前研究门禁）
以下尺寸、版本及编码来自实际读取的 sources.json；并非本轮对二进制的独立解码结果。数据许可独立于网页作者原创内容许可，不能整体套用CC BY 4.0或本仓MIT。
| 数据 | 公开元数据及能力 | 局限 | 许可核查及结论 |
|---|---|---|---|
| 原创网页/投影/地图表现 | 主页声明作者原创内容和源码（另注明除外）CC BY 4.0 | GitHub及LICENSE不可读；不能固定源码版本或确认具体文件权利 | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)允许含商业用途的分享和改编，须适当署名、许可链接、标记修改；官网同时声明第三方条款另适用。仅核实官网声明，源码实际引入仍PENDING_AUDIT |
| 相对高度 | NASA Earth Observatory/Jesse Allen与GEBCO衍生的8位灰度合成，21600×10800经纬等距矩形栅格；赤道约1.85 km/像素；元数据描述海平面灰值143及独立显示阈值 | 灰度不等于米制DEM；海陆合成及阈值不可直接作为物理高程或坡度；全图约233.28 MB未压缩单通道（不含解码开销） | [NASA媒体使用说明](https://www.nasa.gov/nasa-brand-center/images-and-media/)与原图第三方署名/GEBCO权利需分别核实；原旧使用政策URL本轮重定向，实际合成来源和逐文件许可仍待证 |
| Holdridge陆地生态 | Leemans 1992、气候基准1931–1960、原生0.5°；生态栅格1440×720 RGB，R为类别（0海洋、254未分类陆地），不是当前实测植被 | 约55.6 km/原始纬度采样；六角显示或插值不能提高真实分辨率；不能直接映射游戏5群系 | [原数据记录](https://resources.unep-wcmc.org/products/31d5e80482834f6ba6ee51a2813b82e7)、[通用数据条款](https://www.unep-wcmc.org/en/general-data-license)第2–5节限制商业使用（含衍生作品，需预先书面许可）、再许可和数据再分发，并要求引用。未见特定额外授权；**当前不能将该层或含其编码的合成生态PNG引入可公开再分发的MIT仓库或商用发布**。是否另有有效许可需补证；不自行选替代数据 |
| 海温 | NOAA OISST v2，1991–2020，原生1°，12月气候常态按日加权；生态B通道0缺失，其余1+round((摄氏温度+5)×4)，0.25°C编码步长 | 海表温度并非陆地温湿度或深水气候；赤道原生约111 km；编码步长不等于测量精度 | [NOAA PSL引用与使用说明](https://psl.noaa.gov/data/obs/download/Citation.html)：未另行标注的政府数据通常公开领域；不得冒充自有、官方或暗示背书。实际netCDF及注记未读取，须逐文件核对 |
| 海底深度与国界 | Natural Earth bathymetry/SRTM Plus，BINS 200/1000/2000/4000m；生态G通道0–4；Admin0 v5.1.1、1:50m尺度 | 深度离散类别而非精细连续海底；行政边界非虚构游戏需求 | [Natural Earth条款](https://www.naturalearthdata.com/about/terms-of-use/)明确官网栅格/矢量数据属公有领域，可商业及修改，无强制署名；建议登记来源；仅核原数据政策，不自动清除合成图其他权利 |
| 河流 | HydroRIVERS v1.0；官网元数据称8,477,883段河道，12层按流量阈值累计，最低5 m³/s；桌面4320×2160、移动1440×720；栅格距离/宽度遮罩 | 栅格化后相邻河流可能合并，放大不增加细节；小溪缺失，北纬60°以上源质量较低；遮罩不包含完整拓扑，不能直接保证区块河流连通 | [产品页](https://www.hydrosheds.org/products/hydrorivers)允许科学/教育/商业使用；实际阅读 [HydroSHEDS v1.4技术文档](https://data.hydrosheds.org/file/technical-documentation/HydroSHEDS_TechDoc_v1_4.pdf) Appendix A §§2.1–2.2（印刷24–25页），并核对25页页面图。禁止独立再分发许可材料，衍生作品内分发受保护性终端许可、复制保护与署名义务约束；不能等同MIT自由再分发。实际采用须确认适用条款及发布边界，当前不引入原始或衍生栅格 |
| 其他底图 | sources.json列出Wikipedia Equirectangular projection SW（CC BY-SA 3.0）、Tissot图（CC BY-SA 4.0）、Blue Marble 2002（NASA公有领域声明）；另有用户提供Blue Marble及预着色地形图 | 仅视觉参考，不能用作正式地块/素材或数字高程 | 按每个原图及修改作品许可核实署名/相同方式共享；作者自供图具体权利待证。本轮不下载、复制或纳入任何图像 |

元数据说明生态RGB中红/绿/蓝的含义不同；分类型数据不得按连续数值盲目插值。陆地类别为气候潜在植被，海洋类别为作者显示组合，不是一套实测统一生态分类。未确定所有层的实际数据字节、有效下载地址、版本、hash及授权，禁止以元数据推定数据包完整可用。

## 4. 适配评估及选择边界
| 路线 | 评价 | 当前决定 |
|---|---|---|
| A：直接改为六角地球地图/移植整个网页 | 全球球面有限，特殊连接与平铺断缝；会改变正方形碰撞、八向邻接、地块/资源ID、地形尺度、存档和美术；另有源码及多源授权缺口 | 不属于已授权研究方向，不实施 |
| B：地理数据作为虚构世界宏观生成约束 | 可借鉴大陆、相对地形、湿润度及河流分布，低频地貌与局部细节分离；仍需实际可获取的数据、固定版本、坐标映射、跨Region水系与可达性实测 | 保持2026-11-27用户确认的验证性方向；正式采用未批准，当前实际集成受阻 |
| C：现有程序化生成并参考地理规划思想，不引入外部原始数据 | 已有可运行原型、无新增数据分发依赖，仍缺完整自然水系、聚落、道路与统一渲染 | 保持现有实现为对照基线，不自行宣布替代已批准研究方向 |

实际 [generator.ts](../../src/world/generator.ts) 使用 prototype-0.1、Seed NFC/稳定hash、多尺度Simplex、32×32 Tile Chunk/512×512 Tile Region常量、34×34含halo采样、八邻域连接mask、树石稳定ID、25区块缓存、有限坐标上限±1,000,000 Tile。没有外部栅格输入或正式区域级连续河流/聚落算法。原D05仍权威；不存在已实现的六角转方格适配层。两个现有Phaser入口分别为占位探索和真实素材固定诊断，不能以Hexagonal Earth截图作为游戏素材或地图验收。

候选集成层次（供B02-02细化，非新增已确认技术契约）：可获取、固定版本的宏观地理研究数据 → 确定性采样/坐标与缺失处理 → D05区域级规划（Region 512×512 Tile，跨区共享边界端口） → Chunk 32×32 Tile及halo/资源归属 → 32px地块与48×64人物的Phaser渲染。数据的真实公里尺度不能直接定义虚构世界的Tile尺寸；不改变原Seed、逻辑坐标、世界唯一性或玩家权限。六角形投影与Gosper层级仅为研究参考，不作为正式游戏网格。宏观分辨率远粗于田园场景，不生成完整小径、桥、房屋、水车或细部生态；这些仍由D05及后续素材/渲染契约生成。若采用，外部数据不得在每个Chunk生成时实时请求网站；需固定本地研究快照及生成器版本，数据不可用时显式失败，禁止静默更换已存在世界的底图。具体坐标映射、尺度、缓存、文件格式与失败契约由B02-02提出并核实，不在本ADR擅自选定。

## 5. 当前阻塞、解除条件与验收
| ID | 状态 | 解除条件/责任 |
|---|---|---|
| HE-B01 | BLOCKED：当前容器DNS、上游GitHub 404 | 可访问且经核实的源仓库/版本或不依赖上游代码的明确数据来源，实际可访问的下载环境；B02-02进一步核实，不能虚构commit |
| HE-B02 | DEFERRED：Holdridge商业/再分发及混合生态栅格权利审计；不阻塞私人研究 | 按ADR015使用本地研究样本；若未来公开分发或商业化则复核适用条款及必要授权，D21 LIC-06；不因本项更换数据源 |
| HE-B03 | BLOCKED：实际文件下载DNS失败，解码/完整性未测；分发许可审计DEFERRED | B02-02已明确来源及接口；恢复获取后G3核对文件版本、hash、实际解析/格式；分发许可按ADR015延后 |
| HE-B04 | NOT_RUN：映射、性能、确定性、跨边界及视觉 | B02-02/03/04/05/06/07/08完成契约；对应G3-02/05实现后实际验证T02/T03/T04/T14/T15、WORLD01–06、D03/D09，测试正负边界、同seed/version/数据快照、逆序/并发/双端hash、连续河流/道路、出生可达、1000 Chunk内存与实际视觉。不得把已有原型CI当验证通过 |
| HE-B05 | NEEDS_CONFIRMATION（正式采用前） | 汇总实际可用研究数据、对照原生成器的实测差异、存档/性能/美术影响，提交用户确认正式采用；当前不请求无前置证据的确认 |

B02-01验收对象是研究决策归档及当前证据核实，已完成；不是数据下载、地图集成或发布许可验收。B02-02可以开展独立的数据契约研究并如实标注不可取得的文件；如果必需输入仍不可用，记录实际阻塞，不假设成功。除ADR015调整项目用途及许可审计时点外，无新产品技术决策；不删除现有方案、不安装依赖、不改变生成器、不导入素材/数据、不部署。保持原有用户确认和正式验收门禁。B02-01之后按治理台账继续。


## 6. B02-02 数据契约核查（2026-12-01）
[D05宏观地理数据契约](../design/WORLD_GENERATION.md)已建立。官网及sources.json复读成功，H/E/R及同源下载入口登记；HydroRIVERS全球/亚洲Shapefile链接可定位但网页工具不支持ZIP。容器8个Range请求均DNS Errno -3，两manifest及两PNG网页读取失败。真实字节/hash/河流通道仍未知。10组人工栅格断言通过，只验证候选公式与坐标等式，非真实解码、引擎或双端验证。详见[OPEN_WORLD_01](../validation/OPEN_WORLD_01.md)。不变更原方案B、D05原规则、正式生成器或采用状态；HE-B02许可审计延后，HE-B01/B03实际获取及适配待G3。下一项B02-03。


## 7. B02-03 生成兼容边界（2026-12-01）
[D05世界生成执行契约](../design/WORLD_GENERATION.md)明确生成身份与worldId/epoch、完整规范Seed/版本、固定数据快照和映射、边界及生命周期。B02-02的尺度初值仅研究：P64/128不适合原世界完整纬度范围，P256仍须实际覆盖与halo验证；不改变世界技术上限或选择最终比例。正式采用前固定可恢复数据、避免静默换底图、验证双端与跨Region；HE-B01/B03真实获取阻塞保留，本轮未重试，HE-B04/05未通过，HE-B02按ADR015延后。B02-03仅契约完成，下一项B02-04；不新增正式地图决策。
