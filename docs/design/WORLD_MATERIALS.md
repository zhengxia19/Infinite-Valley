# D05 · 地形与素材映射契约

2026-12-01 · B02-06 · 文档契约完成，正式程序化地图集成/视觉验收待G3。依据 [D05总纲](WORLD_GENERATION.md)、[生成核心](WORLD_GENERATION_CORE.md)、[自然地形](WORLD_TERRAIN.md)、[村庄道路](WORLD_SETTLEMENTS.md)、[D03](../../DESIGN.md)、[D06](GAMEPLAY_SYSTEMS.md)、[D09素材流程](../art/ASSET_PIPELINE.md)。固定基线 [a7a49ce](https://github.com/zhengxia19/Infinite-Valley/tree/a7a49ce456a8744d1c2ef3c103804f3bf2f6eeee)。本页为地表语义到批准素材及接缝规则的权威子契约；D03负责视觉规格，B03负责逐资产需求/确认/归档，B02-07负责Phaser运行层、资源生命周期、遮挡排序。保持32px方格、48×64人物、五生态、原玩法/碰撞及用户确认；不新增D编号、资产或正式算法选型。

## 1. 实际素材来源与覆盖

已批准五组环境母版的[清单](../../assets/source/environment/approved_components_v1/masters_manifest.json)、[组件ZIP](../../assets/source/environment/approved_components_v1/components.zip)、[批准HTML](../../tools/art/approved_components_v1/approved_review.html)为来源证据，历史确认范围见[素材目录](../art/ASSET_CATALOG.md)。实际读取固定Git blob cf9b25f7fb7a5766c9d245cbdd2f6f5b7ccd3a0f，解析HTML的sources对象得到163个ID；下列64个陆地组件的PNG签名、IHDR尺寸、8bit RGBA格式已核对（仅PNG头，未解码像素或复算ZIP/母版SHA）。[archive.mjs](../../tools/art/approved_components_v1/archive.mjs)现行实现校验批准HTML SHA-256、163条存储ZIP记录及逐字节相等；[build.mjs](../../tools/art/approved_components_v1/build.mjs)从ZIP取组件、清孤立像素并生成图集/地表，既有CI已跑实际测试。

| 视觉材质键 | 实际批准组件ID（连续数字后缀） | 数量 | 逻辑/用途与限制 |
|---|---|---:|---|
| grass | grass0–grass5 | 6 | Grass开阔陆地、公共出生草地；不等同自动可建 |
| forest | forest0–forest5 | 6 | Forest林地底材；树干与树冠为独立实体 |
| hill | hill0–hill5 | 6 | Hill坡地视觉；陡坡通行由权威逻辑 |
| wetland | wetland0–wetland5 | 6 | Wetland陆地；不能把湿地全判水 |
| sand | sand0–sand5 | 6 | Sand海滩、河湖岸过渡；不定义淡咸水 |
| dirt | dirt0–dirt5 | 6 | 泥土/自然土路，允许的视觉覆盖 |
| wet_dirt | wet_dirt0–wet_dirt5 | 6 | 湿土候选视觉；现有构建加载，固定布局at并不返回；不冒充已验证浇水状态 |
| stone | stone0–stone5 | 6 | 石路/铺地；村庄固定预览在用 |
| brick | brick0–brick5 | 6 | 砖铺地；固定院落局部在用 |
| yard | yard0–yard5 | 6 | 院落；固定院落局部在用 |
| foundation | foundation0–foundation3 | 4 | 地基材质；仅合法建筑地面 |
| water | [water_deep.png](../../assets/source/environment/water_v3/water_deep.png) | 1 | 原V3批准深水，现行构建实际读取；ZIP中另有water，但不是现行水面来源 |
| shallow | [water_shallow.png](../../assets/source/environment/water_v3/water_shallow.png) | 1 | 原V3批准浅水；视觉子材质，不是独立群系/可走水格 |

陆地11组共64个32×32源组件（10组×6+1组×4），均达到D03每材质至少3变体的数量要求；是否非周期、接缝自然及季节覆盖尚须实际场景验证。water/shallow各一张现用底纹，其他V3水素材在Git树存在（water_clear、water_deep_glint、water_shallow_stone、bank_north/south_green/rock、foam、ripple、lily、lily_flower、river_stone），仅作为历史批准范围内的复用候选；不推定为完整水面动画、深浅各3种已验收变体或全方向岸线帧。现行12个MATERIALS键（11陆+water）另配shallow，绝非13种生态或逻辑terrain编号。

## 2. 权威逻辑到材质的单向映射

现有 [generator.ts](../../src/world/generator.ts) 原型Terrain编号：Water=0、Sand=1、Grass=2、Forest=3、Hill=4、Wetland=5；正式语义沿D05五生态及水域细分，不能把视觉键直接作为逻辑枚举或数据库字段。映射为 Water→water/shallow；Sand→sand；Grass→grass；Forest→forest；Hill→hill；Wetland陆地→wetland，合法湿土覆盖可选wet_dirt。原型biome把Water映射Wetland只是代码现况，不把湿地/水域混同。生成器、权威Delta、路桥和保护计划给出有效域、terrain、biome、flags、地表状态、共享水域轮廓/距离、道路/地基/院落足迹及实体引用；材质层只读，不修改碰撞、资源、所有权、基础Seed/ID。

渲染解析顺序：校验生成身份/有效域→基础材质→权威合法地表变化（如耕地、浇水）→合法陆地道路/地基/院落覆盖（冲突由D06/D25原子规则决定，不用视觉优先级替代）→同一水域轮廓岸带/深浅混合→实体独立层→季节/天气/动画表现。合法桥面是独立实体和权威通行覆盖，原水格始终保留water；道路不能用stone/dirt盖水。季节不改底图/flags/ID；湿润颜色不推断wateredDay，雪不等效浇水。无正式耕地或雪材质时明确缺口；不以dirt、wet_dirt或白色滤镜冒充正式耕地/雪素材。建筑入口可用性以真实脚底碰撞和D05村庄道路规划为准。

候选接口（非锁定Schema）：MaterialQuery(globalTile/pixel, generationIdentity, authoritativeRevision, season, assetMappingVersion)→baseMaterial、optionalSurfaceOverride、waterDistance/visualDepth、edgeMask、variantRefs、assetStatus；正式映射表由B03/B04/G3形成可校验数据，版本与批准源SHA关联；视觉版本不改变逻辑生成语义或旧存档。缓存键包括映射/素材版本、坐标、受影响权威修订/季节；邻接Delta变化按影响范围失效，跨块不能留旧接缝。具体资源生命周期B02-07负责。

## 3. 自动拼接、角落与变体

保留D05八邻接连接掩码：N/E/S/W=1/2/4/8，NE/SE/SW/NW=16/32/64/128；角仅在对应两个正交邻格均同材质且该角邻格同材质时置位。256种原始8bit状态可规范化为47种合法mask（不是47份必需独立原稿或现有图集帧）。内凹角：相邻两边连接、角缺失；外凸角：相邻两边断开；一边连一边断形成边缘/拐点；仅对角同色不能当正交连通。掩码按最终对应语义的全局邻域计算；基础Terrain edges与道路/变化材质的视觉mask分开，不错误复用。多材质交界必须保留邻格实际类别，不把所有异类合并成单一默认色。固定掩码与素材映射是原D05要求；未实现的专用边角帧可使用批准纹理的确定性组合进行候选验证，不宣称现行连续像素混合已经落实47-mask图集；具体正式组合/阈值与美术效果待G3确认。

复用[asset-review-core.mjs](../../src/world/asset-review-core.mjs)中的全局像素思路：对像素中心(x+0.5,y+0.5)，以floor及全局32px格采样，边带内smoothstep，四邻权重(1-u)(1-v)、u(1-v)、(1-u)v、uv，非负且总和1；同材质重复项合并，对陆地颜色按陆权重归一。当前诊断边带12px，宏观变体网格96px/混合带32px，hash选择变体、偏移及镜像重复；这些是现有实现参数，非正式锁值。正式使用稳定材质ID/固定变体顺序及全局Seed/salt，不能按图集装载顺序、Chunk局部原点、帧号或Math.random选择；原型Object.keys顺序需在正式实现验证，不在本任务改动。变体采样不以任意旋转/缩放替代已批准像素设计，纹理镜像是现有取样候选，方向性素材须按元数据/批准方向，不能镜像门、桥、文字。保持nearest和D09图集扩边，地表满覆盖且alpha=255；如存在透明源地表像素须检测并技术处理/报缺，不能读取透明黑RGB形成黑缝。现行cleanSprite将非孤立非零alpha变255、renderTerrain只混RGB，既有测试仅证明PNG非空及alpha二值，不证明每张源地表全不透明；完整逐像素覆盖检查留G3/B03。

同一全局像素必须与整图、任意分片、负坐标、四角、跨Region、逆序及逐出重建结果一致；floor/正模解决负坐标。基础mask/四格混合至少1 Tile halo；岸线距离、几何影响范围、跨块路径/地基、变体采样须按实际支持域扩展，不在Chunk边缘钳制或取邻块临时占位。实际水域轮廓从WORLD_TERRAIN共同几何派生，不能从块局部颜色推算。现有历史[terrain-stitch.mjs](../../src/world/terrain-stitch.mjs)有7种材质、8px带、2格水深halo且部分路径指向候选，禁止直接把其候选路径当批准映射；只参考已验证的全局取样方法。

## 4. 河岸、道路、地基及场景衔接

河/湖/海共享同一全局有符号距离（水内负），派生水覆盖、岸带及浅深混合；交汇、窄水、斜弯、内外角、四区交点必须保持全局几何。当前诊断使用1-smooth((dist+5)/10)水覆盖、sand岸带及浅深混合smooth((-dist-3)/25)，只针对固定曲线；正式阈值、岸边湿土/岩石过渡及水域类别对应素材待实测。沙岸不能机械覆盖所有道路/地基，应按合法足迹和共享岸线规划验证连接（不能以视觉抹去水或桥面），当前固定布局先判水、再判道路、再判25px岸带、再地基/院落/砖；渲染又混sand，不能直接将此顺序当权威建造规则。水体、岸带和桥独立，水流动画全局相位且不改变通行；现行预生成地表PNG为静态，未实现水面动画。

道路与地基消费WORLD_SETTLEMENTS规划的连续通行格、门外路节点、合法地基/台阶和桥门户。stone/dirt沿实际规划选择，砖/yard/foundation在批准建筑足迹内混合；路径交叉、T口、转角、端头、院落边界应无黑缝/断路，门外不得被地基、阶梯、围栏或装饰挡住；bridge deck保持独立，不以纹理代替桥。实际可复用组件包括wood/rope/stone/garden各自_example/_deck/_rail/_pier；五建筑cottage/shop/mill/market/tower及对应_base/_roof、wheel、door、window、step，另wood_steps、stone_steps、gate_closed、gate_open、gate_stone、fence/fence2、wall/wall2。源ID已从HTML核实；不保证所有方向/跨度/状态/独立遮挡已验收。B02-07负责这些实体图层/运行坐标、B03逐ID规格和缺口；不新增视觉变体或改变母版。

## 5. 缺失处理、验证与交接

| 缺口/状态 | 处理 |
|---|---|
| 未知逻辑类型、未知素材键、缺失/损坏核心PNG、非法frame | 构建/开发验证明确报错，记录语义/资产版本/坐标；正式未就绪按D05不可进入或维护恢复，禁止静默当草地/水格或伪造碰撞 |
| 同材质次要变体缺失 | 仅在诊断允许显式选用同语义、同版本已批准现存变体，记录降级；不替代D03数量及视觉验收，正式配置缺项不标通过 |
| 耕地/浇水状态、雪及四季地面变体 | 本批64陆地纹理未有专用耕地/雪或明确季节键；wet_dirt不等同耕地。全仓历史素材按B03逐ID核实，不推定完全不存在；缺项作为需求，不从历史候选静默导入 |
| 水面动画、完整方向岸线、特殊湖岸/瀑布、斜桥/台阶变体 | 部分已有批准源或历史样本，正式覆盖与配准待B03/G3；不能将单张水纹/桥样例视作全方向支持 |
| 可选装饰缺失 | 仅可在明确诊断模式省略非逻辑装饰并记录；权威实体及碰撞不能消失，正式必要视觉未齐不得请求最终用户验收 |

现有构建的packSprites采用1024px图集、2px extrusion、无旋转缩放；运行地表由renderTerrain按256px分片预生成，两48×32 Tile固定布局共48分片。256px=8 Tile，不是32×32 Tile逻辑Chunk；不可将诊断分片误称正式Region/Chunk。当前client season.onchange仅换树木，地表不切季；正式草/道路/屋顶/积雪等D03门禁未满足。D05输入/水系/道路仍无正式统一实现，B02-07需设计按真实世界坐标消费材质数据，不复制两套引擎或每Chunk图集。

沿用WORLD01–06、T02–05/T07/T08/T14/T15/T20及ART01–05，原编号/通过状态不改。G3验证：实际批准纹理逐ID校验版本、尺寸、像素覆盖、重复/缺失及变体；256原始→47合法mask、单/双/多材质边角、河弯汇流、道路T口/入口、合法桥面、耕地/雪与季节/雨湿状态（对应功能阶段）；至少30 Seed真实正负Region边、四角/域外、整图分片及独立重建、权威Delta邻域失效、碰撞与逻辑一致；实际Phaser操作两完整场景、D12真机及长途/负载、D09用户确认。当前既有A03测试98304像素在两固定布局整图/分片一致，不是正式生成器。独立合成核查：163个源ID、64个陆地PNG头（32×32、8bit RGBA）；256种原始邻域mask规范化为47种合法mask；518400组12材质四格权重组合（含水，5×5权重网格）归一且非负；49152个合成像素整图/分片一致，0失败。仅覆盖头部/掩码/数学权重/合成全局采样，不是实际PNG解码、正式Region、视觉或项目测试，详见[OPEN_WORLD_01](../validation/OPEN_WORLD_01.md)。本轮不生成素材、不修改代码/Manifest或引擎；外部地图数据阻塞未重试。
