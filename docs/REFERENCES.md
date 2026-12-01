# 参考研究 D18

**2026-12-01现况**：Phaser/TypeScript/Vite已进入原型依赖，Playwright用于CI；其他研究链接不自动构成代码、美术引入或许可证据。实际依赖及生成资产登记见 [D21](../THIRD_PARTY_NOTICES.md)；B02-01已归档地图数据研究，未引入外部地图。下文保留2026-11-27研究记录。

v2.0 · 2026-11-27 · 历史资料级研究；下述复用判断仅针对本轮研究候选，不是当前依赖库存。

| 来源 | 借鉴 | 边界 |
|---|---|---|
| [Cataclysm-DDA 文档](https://github.com/CleverRaven/Cataclysm-DDA/tree/master/doc) | 分离玩法、UX、数值与数据文档 | 不复用生存规则 |
| [Farmhand](https://github.com/jeremyckahn/farmhand) | 浏览器农业经济、离线状态 | 具体实现与许可证需源码审查 |
| [Luanti Mapgen](https://docs.luanti.org/for-creators/mapgen/) | 分块按需生成 | 不采用其3D引擎 |
| [Red Blob Games: noise](https://www.redblobgames.com/maps/terrain-from-noise/) | 多尺度高度湿度场 | 噪声不能保证完整水系或全局约束 |
| [Mapgen4](https://www.redblobgames.com/maps/mapgen4/) | 水系与地形规划思路 | 有限域算法不能直接用于无限地图 |
| [Wesnoth Art](https://wiki.wesnoth.org/Create_Art) | 美术贡献规范、动画一致性 | 不采用六角格或现成画风 |
| [Phaser 4 API](https://docs.phaser.io/api-documentation/4.0.0/typedef/types-core) / [TilemapLayer](https://docs.phaser.io/api-documentation/class/tilemaps-tilemaplayer) / [Cameras](https://docs.phaser.io/phaser/concepts/cameras) | pixelArt、相机、裁剪 | API 以锁定4.x版本为准，不复制示例许可证不明的素材 |
| [IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB) / [Storage quotas](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria) | 事务、配额、持久化与导出 | persist非保证，事务完成非绝对抗断电 |
| [Vite static deploy](https://vite.dev/guide/static-deploy) | 静态构建及base路径 | 无后端依赖 |
| [Playwright visual comparisons](https://playwright.dev/docs/test-snapshots) | 固定平台截图回归 | 不能代替人工审美/真机体验 |
| [MADR](https://adr.github.io/madr/) / [Diátaxis](https://diataxis.fr/) | ADR与文档组织 | 采用轻量版 |
| [Phaser Map Gen](https://github.com/blixxurd/phaser-map-gen)、[OpenWorld RPG](https://github.com/SihanXU/openworld)、[Isles of Inconstance](https://github.com/chrisriv10/Isles-of-Inconstance) | 区块、模拟分离、农业系统候选研究 | 前期发现的候选，未做源码/运行/许可证审计，不作为依赖 |

本轮重点复核了 Phaser API、Red Blob 噪声局限、MDN 存储与 Vite 静态部署。其余为前期调研入口，版本/commit 未固定。借鉴思想不等于复制源代码。私人研究复用时固定版本/commit、最小化依赖、运行测试、登记来源与已知条款；完整公开分发许可及NOTICE审计按ADR015延后至实际分发前。受限第三方资源只在允许的范围内本地测试，不写入公开仓库。研究记录包含来源、访问日期、复用决策、验证证据。不得将概念截图当授权素材。

## 共享世界与AI（新增）
| 来源 | 借鉴与边界 |
|---|---|
| [Luanti Mapgen](https://docs.luanti.org/for-creators/mapgen/) / [Map terminology](https://api.luanti.org/map-terminology-and-coordinates/) / [Persistence](https://docs.luanti.org/for-creators/api/persistence/) | 玩家附近生成与活跃区块、持久化；借鉴机制，不引入3D引擎。其世界也有实际坐标边界 |
| [Colyseus Rooms](https://docs.colyseus.io/room) / [State](https://docs.colyseus.io/state) | 权威房间与同步，autoDispose默认开启须禁用；显式定向AOI消息不全图广播，单房间容量需实测 |
| [Mineflayer](https://github.com/PrismarineJS/mineflayer) / [Voyager](https://github.com/MineDojo/Voyager) | 观察、合法动作、寻路、技能与反馈；不复用Minecraft代码或模型 |
| [Screeps](https://docs.screeps.com/) | Tick、程序化玩家预算；不执行用户代码于本站服务器 |
| [OWASP password storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) / [SQLite backup](https://sqlite.org/backup.html) | 密码哈希与在线备份；实现选库待验证 |
| [MCP specification](https://modelcontextprotocol.io/specification/) | 本地工具schema及stdio接入；外部AI真实验证待办 |
本轮已复核Luanti区块/生成/持久化及Colyseus房间/状态公开文档；其他为前轮参考入口。未进行源码复用、依赖锁版或负载验证。

## Hexagonal Earth 研究补记（B02-01，2026-12-01）
见 [ADR-014](decisions/ADR-014-HEXAGONAL_EARTH.md)。[官网](https://hexagonal.earth/)及[来源元数据](https://hexagonal.earth/maps/sources.json)可读；[官网指向的源码](https://github.com/alexvansande/hexagonal-world)和LICENSE网页及仓库API返回404，容器DNS失败重现，实际栅格未下载。独立来源包括Natural Earth、NOAA、NASA/GEBCO、Holdridge/UNEP-WCMC与HydroRIVERS，分别审查许可；其中Holdridge商业/再分发限制与HydroSHEDS v1独立再分发限制不能由官网CC BY 4.0声明覆盖。仅宏观约束研究，不采用六角网格或复制外部美术；原始许可及后续门禁见ADR014与D21。


2026-12-01 ADR015用户确认私人研究/测试口径：上述许可记录保留为历史及未来分发审计证据，当前优先实际数据获取、格式、质量与适配验证，不因商业许可未闭合切换研究方案。

## B02-02 数据入口复核（2026-12-01）
[D05](design/WORLD_GENERATION.md)登记官网H/E/R及同源原始URL、编码、坐标、尺度、快照/缓存/失败语义。[HydroRIVERS产品页](https://www.hydrosheds.org/products/hydrorivers)可读，全球/亚洲Shapefile链接已定位但网页工具不支持ZIP；NASA原两链接重定向至[合并资料页](https://science.nasa.gov/earth/earth-observatory/blue-marble-next-generation/topography-bathymetry-maps/)。8个真实HTTP范围请求均容器DNS失败，未取文件字节；[实际验证](validation/OPEN_WORLD_01.md)。不追加商业许可审计。

2026-12-01 联网复查：[验证记录](validation/OPEN_WORLD_01.md)含完整Holdridge/亚洲HydroRIVERS ZIP及真实ETOPO 2022局部DEM证据。NOAA [60角秒GeoTIFF索引](https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/60s/60s_surface_elev_gtif/)与[ERDDAP元数据及区域查询](https://oceanwatch.pifsc.noaa.gov/erddap/griddap/ETOPO_2022_v1_60s.html)为H缺失时的研究候选；原H灰度与米制DEM不等价。
