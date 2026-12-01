# Infinite Valley 文档完善实施计划
2026-12-01 · 用户已批准实施方向及任务清单。初始审查基线：main @ `6900d728667d94e0cde17b789fa43c05c842888e`。本文件为文档治理专项任务台账，不替代 D17 游戏开发路线图，不代表任何游戏功能已完成。

## 1. 目标与边界

**用户确认的执行标准（ADR015，2026-12-01）**：私人研究及测试；完整商业/公开分发许可审计延后至需要实际分发或商业化时，不阻塞当前技术研究。保留来源、已知条款与技术完整性记录；公开仓库不提交有再分发限制或权利不明的第三方数据/素材/代码。原任务数、技术目标、用户确认与正式发布门禁不变。
| 编号 | 目标 |
|---|---|
| O01 | 消除文档矛盾、过时描述和重复定义 |
| O02 | 准确归档用户已确认的设计决策 |
| O03 | 文档与实际代码、素材、测试状态一致 |
| O04 | 建立素材需求、生成、验收及提交机制 |
| O05 | 明确地图生成与美术渲染的统一路线 |
| O06 | 完善游戏功能与技术实施契约 |
| O07 | 不同 Agent 可独立接续开发，不重复已完成工作 |
| O08 | 建立长期维护与变更追溯机制 |

### 既定约束
- 唯一正式共享在线世界，仅管理员可创建/销毁；人类与 AI 同规则、同权限，服务器权威且不运行模型推理。
- Phaser 4 + TypeScript + Vite，不引入第二引擎；32×32px 正方形地块、48×64px 精细像素人物、两组已确认主视觉；无地下、战斗、死亡。
- 确定性世界生成、按区块加载。Hexagonal Earth 仅作为宏观地貌验证性集成方案，不视为正式地图替换批准；数据来源、实际可获取性及历史技术阻塞须核实；完整分发许可审计延后。
- Node.js、Colyseus、SQLite 等候选服务端技术保持原选型状态，未实测不得宣称锁定。
- 已确认素材不得擅自替换或重生成；新素材必须用项目 Phaser 体系实际渲染为完整可操作场景供用户确认；未经用户明确确认，不得提交新素材（包括候选、测试素材）。历史批准状态保留，不扩大为技术验收。
- 文件名英文、正文中文；保留 MIT LICENSE；每批修改完整提交并回读验证；需要决策时与用户确认。
- 本轮仅文档治理及技术契约细化：不生成/修改素材，不修改游戏源码、地图算法、Manifest/Atlas/校验报告，不安装依赖，不实施服务端、不部署正式世界，不擅自调整玩法及数值。机器可执行契约随对应功能实现；不得为凑齐文档虚构结果。

## 2. 批次总览
| 批次 | 任务数量 | 前置 | 优先级 | 状态 |
|---|---:|---|---|---|
| B01 状态同步与规范治理 | 10 | 无 | P0 | DONE（10/10） |
| B02 地图与世界渲染设计 | 8 | B01 | P0 | DONE（8/8） |
| B03 美术需求与验收体系 | 9 | B01/B02 | P0 | TODO |
| B04 游戏功能与技术契约 | 12 | B01–B03 | P1 | TODO |
| B05 文档质量与追溯机制 | 7 | B01–B04 | P1 | TODO |
合计 46 项任务，初始审查对象为原基线的 44 份 Markdown 文档（26 份正式设计基线、1 份文档规划索引、6 份美术专项、1 份独立验证、10 份附属说明）；计划另增 7 份专项文档。本计划文件自身额外计 1 份，若范围不变，最终合计 52 份 Markdown（不含未来 G6 文档、LICENSE、JSON、源码）。既有 D01–D28 编号保持稳定。B02-05按用户处理D05膨胀要求拆分四份权威子契约，实际目标由52调整为56份；B02-06另设地形素材映射子契约，当前目标57份，任务仍46项；4份原计划专项仍待建（B02-07已创建WORLD_RENDERING.md）。计划首次入库时46项尚未开始；当前 B01/B02全部18项已完成，28项待实施，具体见第12节。

## 3. B01：文档状态同步与规范治理（P0）
目标：建立唯一可信当前状态，消除失效描述，统一开发、提交及验收规则。
| ID | 状态 | 任务 | 工作及交付 |
|---|---|---|---|
| B01-01 | DONE | 重新核查基线 | 最新 commit、目录、源码、依赖、测试、素材、CI已核查；见第12节证据 |
| B01-02 | DONE | 建立项目状态 | 已建立 [PROJECT_STATUS.md](PROJECT_STATUS.md)，见第12节证据 |
| B01-03 | DONE | 重构文档索引 | 已重构 [DOCUMENTATION_PLAN.md](../DOCUMENTATION_PLAN.md)，46份现存文档及8份计划/延期文档登记，见第12节 |
| B01-04 | DONE | 修正路线图 | 已重构 [ROADMAP.md](ROADMAP.md)，保留21项原任务及依赖/验收，见第12节 |
| B01-05 | DONE | 修正项目入口 | 已重构 [README.md](../README.md)，核对脚本、实际入口及限制，见第12节 |
| B01-06 | DONE | 清理过时内容 | 工程、素材、历史验证及附属说明状态已同步；见第12节 |
| B01-07 | DONE | 强化 Agent 规范 | 已重构 [AGENTS.md](../AGENTS.md)，明确确认、范围、测试、提交与回读门禁；见第12节 |
| B01-08 | DONE | 同步测试状态 | [D13逐T01–29证据矩阵](engineering/TEST_AND_ACCEPTANCE.md)及验证记录已同步；见第12节 |
| B01-09 | DONE | 同步许可及来源 | [D21许可与来源审计基线](../THIRD_PARTY_NOTICES.md)，已核实上游许可原文、实际引用、素材来源及缺证；见第12节 |
| B01-10 | DONE | 一致性验收 | 第一批状态、路线图、规范、实际证据与范围交叉核查通过；见第12节 |
文档：新增 docs/PROJECT_STATUS.md；更新 README.md、DOCUMENTATION_PLAN.md、AGENTS.md、docs/ROADMAP.md、docs/engineering/DEVELOPMENT_GUIDE.md、DEPLOYMENT.md、TEST_AND_ACCEPTANCE.md、docs/validation/OPEN_WORLD_01.md、THIRD_PARTY_NOTICES.md、docs/decisions/README.md。
验收：以 commit、实际代码、测试、用户确认作为状态证据；区分历史和现行规则。CI 成功不等于正式游戏验收。不修改源码或新增功能。
建议提交：`docs: synchronize project status and repository governance`。

## 4. B02：地图与世界渲染设计完善（P0）
目标：宏观地理约束 → 确定性世界生成 → 512×512 Tile Region / 32×32 Tile Chunk → 实体及素材映射 → Phaser 4 实时渲染。消除程序化地图与美术验收场景之间的断层。
| ID | 状态 | 任务 | 工作及交付 |
|---|---|---|---|
| B02-01 | DONE | 地图决策归档 | [ADR-014](decisions/ADR-014-HEXAGONAL_EARTH.md)已归档研究授权、实查元数据、源码/DNS阻塞、许可限制及适配边界；正式采用未批准 |
| B02-02 | DONE | 宏观地理数据契约 | [D05宏观地理](design/WORLD_GEOGRAPHY.md)研究数据接口、来源、坐标/尺度、格式、快照、缓存及失败处理；原加工栅格仍受阻，原始研究样本已取得；适配未完成，详见第12节 |
| B02-03 | DONE | 世界生成契约 | [D05执行契约](design/WORLD_GENERATION_CORE.md)明确生成身份、全局坐标、确定性、Region/Chunk生命周期、快照及恢复边界；见第12节 |
| B02-04 | DONE | 自然地形 | [D05自然地形契约](design/WORLD_TERRAIN.md)细化五群系、水系共边/内部规划、湖岸及连续衔接；见第12节 |
| B02-05 | DONE | 村庄与道路 | [D05村庄道路子契约](design/WORLD_SETTLEMENTS.md)：选址、五模板、共享道路、桥/水车、出生交易与保护；D05拆分四子契约，实际实现待G3 |
| B02-06 | DONE | 地形与素材映射 | [D05材质子契约](design/WORLD_MATERIALS.md)明确批准纹理ID、逻辑/视觉边界、掩码/过渡、变体、缺失处理及正式验收；实际集成待G3 |
| B02-07 | DONE | 世界渲染契约 | [WORLD_RENDERING](engineering/WORLD_RENDERING.md)统一渲染输入、相机/层/锚点/碰撞/遮挡、跨区实体与资源生命周期、预算核算及验收；正式实现待G3 |
| B02-08 | DONE | 集成与验收规划 | [WORLD_RENDERING第9节](engineering/WORLD_RENDERING.md#9-b02-08-集成与验收实施规划)既有G3依赖、双入口统一迁移顺序、验收矩阵、B03/B04交接；B02文档收口，实际实现待G3 |
文档：新增 docs/decisions/ADR-014-HEXAGONAL_EARTH.md、docs/engineering/WORLD_RENDERING.md；更新 docs/design/WORLD_GENERATION.md、docs/engineering/ARCHITECTURE.md、PERFORMANCE.md、TEST_AND_ACCEPTANCE.md、docs/art/ENVIRONMENT_PLACEMENT.md、docs/REFERENCES.md、DESIGN.md、docs/ROADMAP.md、docs/decisions/README.md、docs/validation/OPEN_WORLD_01.md。
验收：核实宏观数据是否可用及历史 DNS/源码访问阻塞，保留已知许可记录（完整分发审计按ADR015延后），不把待验证描述为成功。保留方格、Seed 及存档兼容约束。正式地图替换必须另行实测并获用户确认。本批不修改地图算法。
建议提交：`docs(world): refine world generation and rendering contracts`。

## 5. B03：美术素材需求与验收体系（P0）
目标：明确每个素材所需规格、缺口、版本、批准范围、归档、集成与技术缺陷，防止重复生成或违规提交。
| ID | 状态 | 任务 | 工作及交付 |
|---|---|---|---|
| B03-01 | TODO | 全仓库素材盘点 | PNG、图集、Manifest、母版、派生组件、运行资产 |
| B03-02 | TODO | 素材需求分解 | A01–A14 细化为物件、方向、动作、季节、状态 |
| B03-03 | TODO | 技术规格统一 | 像素、比例、透明、锚点、碰撞、动画、遮挡、命名 |
| B03-04 | TODO | 生产清单 | 按玩法、阶段、依赖、优先级划分批次 |
| B03-05 | TODO | 批准台账 | 确认版本与范围、原稿、提交、哈希及证据 |
| B03-06 | TODO | 实时验收 | 真实场景、交互、资产覆盖、用户确认门禁 |
| B03-07 | TODO | 缺陷管理 | 分离缺失、技术缺陷、待确认、已批准未集成 |
| B03-08 | TODO | 修正历史文档 | 保留事实，清理过时规格和验收条款 |
| B03-09 | TODO | 完整性验收 | 与玩法、数值、世界、渲染契约对应 |
### 需求覆盖
| ID | 类别 | 范围 |
|---|---|---|
| A01 | 地表 | 草、泥、沙、石、耕地、雪及过渡 |
| A02 | 水体 | 深浅水、河湖岸、水流、瀑布、动画 |
| A03 | 树木 | 树种、四季、大小、树冠树干、资源状态 |
| A04 | 自然装饰 | 岩石、灌木、草花、菌群、自然资源 |
| A05 | 建筑道路 | 20类设施、分层建筑、桥梁、围栏、门、台阶 |
| A06 | 人类/AI人物 | 基础角色、方向动作、服装发型、工具、农事 |
| A07 | NPC | 商人、职业外观、交互动画 |
| A08 | 农作物 | 已设计16种及生长、成熟、收获状态 |
| A09 | 动物 | 家畜、宠物、野生动物、鱼及动画 |
| A10 | 室内家具 | 房屋内部、30类家具及状态 |
| A11 | 物品工具 | 120种物品对应图标及工具表现 |
| A12 | 环境特效 | 昼夜、雨雪、风、水面、交互 |
| A13 | UI | HUD、背包、地图、建造、交易、移动端 |
| A14 | 音频 | BGM、环境、动作、交互音效 |
具体数量以现有设计为准，不增加未经批准玩法。以上是覆盖范围，不代表全部重制。
### 素材状态模型
S0 需求登记；S1 候选原稿（本地）；S2 技术处理；S3 实际浏览器实时场景待用户验收；S4 用户视觉确认；S5 正式资产归档并提交；S6 正式游戏引擎集成；S7 完整技术验收。视觉确认、归档、集成、碰撞/遮挡/性能/真机验证应独立登记，阶段编号不能推定其他证据已通过。既往已批准素材保持确认状态。
生产：原稿→裁切/透明/对齐→组件、元数据及图集→Phaser 实际组合→实测交互→可操作入口→用户明确确认→提交→回读。确认前仅本地制作和测试；静态图、截图、图集、GIF、录屏不是验收交付。
文档：新增 docs/art/ASSET_REQUIREMENTS.md、ASSET_ACCEPTANCE.md；更新 docs/art/ASSET_CATALOG.md、ASSET_PIPELINE.md、ASSET_TOOLCHAIN.md、ASSET_SELECTION.md、CHARACTER_SAMPLE_V2.md、CHARACTER_SAMPLE_VALIDATION.md、ENVIRONMENT_PLACEMENT.md、DESIGN.md、THIRD_PARTY_NOTICES.md、AGENTS.md、docs/ROADMAP.md；核对第8节全部附属说明。
验收：已批准资产有版本、来源、范围和证据；缺证标待核实，技术缺陷不触发无理由重生成；不改 PNG、Manifest 或既有视觉确认。
建议提交：`docs(art): establish asset requirements and acceptance registry`。

## 6. B04：游戏功能与技术契约完善（P1）
目标：明确输入输出、数据结构、状态转换、异常处理和测试，简单优先，不新增无需求架构。
| ID | 状态 | 任务 | 工作及交付 |
|---|---|---|---|
| B04-01 | TODO | 用户需求追溯 | C01–C26 与功能、任务、测试对应 |
| B04-02 | TODO | 核心玩法契约 | 移动、体力、采集、制作、农业、建造、交易状态 |
| B04-03 | TODO | 内容数据契约 | 物品、配方、作物、建筑、家具、动物数据结构 |
| B04-04 | TODO | 数值核查 | 价格、资源守恒、成长周期、引用、套利路径 |
| B04-05 | TODO | 世界模拟契约 | Tick、动作队列、事件顺序、共享时钟、离屏结算 |
| B04-06 | TODO | 网络协议 | 请求、响应、快照、增量、错误码、幂等、重连 |
| B04-07 | TODO | 身份权限 | 游客、注册、会话、领地、授权、退出、恢复状态机 |
| B04-08 | TODO | 数据与持久化 | 逻辑 Schema、主键、索引、事务、迁移、故障恢复 |
| B04-09 | TODO | AI 接入 | SDK、MCP 工具、权限、配对、控制权状态机 |
| B04-10 | TODO | 客户端交互 | UI、控制、输入冲突、预测、错误反馈 |
| B04-11 | TODO | 安全与部署 | 配置、健康检查、管理权限、滥用防护、恢复 |
| B04-12 | TODO | 技术设计验收 | 接口、状态、数据、模块一致性 |
文档：新增 docs/engineering/PROTOCOL_SPEC.md、CONTENT_SCHEMA.md；更新 docs/design/PRODUCT_VISION.md、GAME_DESIGN.md、GAMEPLAY_SYSTEMS.md、CONTENT_AND_BALANCE.md、NPC_AND_ECOLOGY.md、PLAYER_IDENTITY.md、MULTIPLAYER_WORLD.md、AGENT_GAMEPLAY.md、UX_AND_CONTROLS.md；更新 docs/engineering/ARCHITECTURE.md、DATA_AND_SAVE.md、AGENT_API.md、WORLD_ADMINISTRATION.md、DEPLOYMENT.md、PERFORMANCE.md、TEST_AND_ACCEPTANCE.md、DEVELOPMENT_GUIDE.md。
验收：区分确认规则、设计初值、候选技术、实测及待决策；人类和 AI 共用同一协议及权威 dispatcher。SQL 迁移、TS 接口、机器可执行 JSON Schema、MCP 实现随对应开发阶段实施；发现影响玩法、经济、架构、世界规则的变更须请用户确认。
建议提交：`docs(engineering): refine gameplay and technical contracts`。

## 7. B05：文档质量与长期维护机制（P1）
目标：建立单一权威来源、变更触发、追溯及接续开发验证，防止文档再失效。
| ID | 状态 | 任务 | 工作及交付 |
|---|---|---|---|
| B05-01 | TODO | 权威体系 | 每类信息唯一权威，其他文档引用 |
| B05-02 | TODO | 需求追溯 | 用户需求→设计→任务→代码→测试→提交 |
| B05-03 | TODO | 更新触发机制 | 功能、素材确认、测试、选型变化同步文档 |
| B05-04 | TODO | ADR 管理 | 编号、状态、替代关系、理由、验证 |
| B05-05 | TODO | 全仓一致性 | 链接、路径、任务号、素材 ID、引用、矛盾 |
| B05-06 | TODO | 接续开发验证 | 新 Agent 仅依仓库识别约束、状态、下一任务 |
| B05-07 | TODO | 最终验收 | 汇总修改、剩余问题、证据、提交 |
文档：AGENTS.md、DOCUMENTATION_PLAN.md、README.md、docs/PROJECT_STATUS.md、docs/ROADMAP.md、docs/decisions/README.md、docs/engineering/DEVELOPMENT_GUIDE.md、TEST_AND_ACCEPTANCE.md、docs/validation/OPEN_WORLD_01.md，并审查全部文档。
建议提交：`docs: establish documentation traceability and finalize baseline`。

## 8. 全量文档处理矩阵
路径相对仓库根目录。核对不代表必改；历史记录应保留。每批同步本计划任务状态、项目状态及路线图（相关任务）。
| 文件 | 操作 | 批次 |
|---|---|---|
| README.md | 更新 | 1/5 |
| AGENTS.md | 重点修正 | 1/3/5 |
| DESIGN.md | 完善 | 2/3 |
| DOCUMENTATION_PLAN.md | 重构 | 1/5 |
| THIRD_PARTY_NOTICES.md | 修正 | 1/3 |
| docs/PROJECT_STATUS.md | 新增 | 1/5 |
| docs/ROADMAP.md | 重构、持续同步 | 全部 |
| docs/REFERENCES.md | 更新 | 2 |
| docs/decisions/README.md | 更新 | 1/2/5 |
| docs/decisions/ADR-014-HEXAGONAL_EARTH.md | 新增 | 2 |
| docs/validation/OPEN_WORLD_01.md | 更新 | 1/2/5 |
| docs/design/PRODUCT_VISION.md | 核对完善 | 4 |
| docs/design/GAME_DESIGN.md | 完善 | 4 |
| docs/design/WORLD_GENERATION.md | 总纲及子契约入口 | 2 |
| docs/design/WORLD_GEOGRAPHY.md | 新增D05子契约 | 2 |
| docs/design/WORLD_GENERATION_CORE.md | 新增D05子契约 | 2 |
| docs/design/WORLD_TERRAIN.md | 新增D05子契约 | 2 |
| docs/design/WORLD_SETTLEMENTS.md | 新增D05子契约 | 2 |
| docs/design/WORLD_MATERIALS.md | 新增D05子契约 | 2 |
| docs/design/GAMEPLAY_SYSTEMS.md | 重点完善 | 4 |
| docs/design/CONTENT_AND_BALANCE.md | 核查修正 | 4 |
| docs/design/NPC_AND_ECOLOGY.md | 完善 | 4 |
| docs/design/PLAYER_IDENTITY.md | 完善 | 4 |
| docs/design/MULTIPLAYER_WORLD.md | 完善 | 4 |
| docs/design/AGENT_GAMEPLAY.md | 完善 | 4 |
| docs/design/UX_AND_CONTROLS.md | 完善 | 4 |
| docs/art/ASSET_REQUIREMENTS.md | 新增 | 3 |
| docs/art/ASSET_ACCEPTANCE.md | 新增 | 3 |
| docs/art/ASSET_CATALOG.md | 重构 | 3 |
| docs/art/ASSET_PIPELINE.md | 重点修正 | 3 |
| docs/art/ASSET_SELECTION.md | 修正 | 3 |
| docs/art/ASSET_TOOLCHAIN.md | 修正 | 3 |
| docs/art/CHARACTER_SAMPLE_V2.md | 核对更新 | 3 |
| docs/art/CHARACTER_SAMPLE_VALIDATION.md | 核对更新 | 3 |
| docs/art/ENVIRONMENT_PLACEMENT.md | 重构 | 2/3 |
| docs/engineering/ARCHITECTURE.md | 重点完善 | 2/4 |
| docs/engineering/WORLD_RENDERING.md | 新增 | 2 |
| docs/engineering/PROTOCOL_SPEC.md | 新增 | 4 |
| docs/engineering/CONTENT_SCHEMA.md | 新增 | 4 |
| docs/engineering/DATA_AND_SAVE.md | 重点完善 | 4 |
| docs/engineering/AGENT_API.md | 重点完善 | 4 |
| docs/engineering/WORLD_ADMINISTRATION.md | 完善 | 4 |
| docs/engineering/DEVELOPMENT_GUIDE.md | 修正完善 | 1/4/5 |
| docs/engineering/DEPLOYMENT.md | 修正完善 | 1/4 |
| docs/engineering/PERFORMANCE.md | 完善 | 2/4 |
| docs/engineering/TEST_AND_ACCEPTANCE.md | 重构完善 | 1/2/4/5 |
| assets/candidates/character_v2/README.md | 核对迁移和确认 | 3 |
| assets/candidates/environment_v1/README.md | 核对历史候选状态 | 3 |
| assets/derived/environment_layers_v1/README.md | 核对派生图层及范围 | 3 |
| assets/source/characters/farming_actions_v1/README.md | 核对动作确认及运行状态 | 3 |
| assets/source/environment/README.md | 更新资产索引 | 3 |
| assets/source/environment/environment_v4/README.md | 核对 V4 状态 | 3 |
| assets/source/environment/masters_v1/README.md | 核对母版归档及引用 | 3 |
| tools/art/placement_v1/README.md | 核对历史实施范围 | 3 |
| tools/art/placement_v2/README.md | 核对历史实施范围 | 3 |
| tools/art/placement_v3/README.md | 核对遮挡和拼接验证 | 3 |

LICENSE 保持原样；CHANGELOG.md、docs/PLAYER_GUIDE.md 延后 G6。矩阵共56份（44既有+7原计划新增+5 D05子契约）；本文件为额外的实施台账。

## 9. 权威文档关系（目标）
| 信息 | 权威文档 |
|---|---|
| 用户确认范围 | PRODUCT_VISION.md |
| 总体设计 | GAME_DESIGN.md |
| 玩法 | GAMEPLAY_SYSTEMS.md 及对应专项 |
| 世界生成 | WORLD_GENERATION.md 总纲及其五份权威子契约 |
| 美术视觉 | DESIGN.md |
| 素材生产 | ASSET_PIPELINE.md |
| 素材需求、实际库存、验收 | ASSET_REQUIREMENTS.md、ASSET_CATALOG.md、ASSET_ACCEPTANCE.md 分别负责 |
| 世界渲染 | WORLD_RENDERING.md |
| 架构、协议、内容模型、持久化 | ARCHITECTURE.md、PROTOCOL_SPEC.md、CONTENT_SCHEMA.md、DATA_AND_SAVE.md 分别负责 |
| 当前状态、开发任务 | PROJECT_STATUS.md、ROADMAP.md |
| 文档治理专项任务 | 本文件 |
| 验收要求、实际证据 | TEST_AND_ACCEPTANCE.md、docs/validation/及测试报告 |
| 历史决策 | docs/decisions/ |
| Agent 强制规范 | AGENTS.md |
新增文档未创建前不可引用其为已生效实现；本表为治理目标。

## 10. 执行与提交
状态：TODO 尚未实施；IN_PROGRESS 正在实施；BLOCKED 受阻；NEEDS_CONFIRMATION 待用户决策；PARTIAL 部分完成；DONE 具备验收证据；DEFERRED 延后至指定阶段；SUPERSEDED 已替代。
每个任务记录目标、前置、输入依据、文档、边界、结果、验收证据、未完成事项、对应 commit。任务实施时补充证据记录，不能仅凭文档完成标记游戏功能 DONE。
流程：确认范围→读取最新仓库及权威文档→核对代码、证据、历史决策→修改文档→核查事实、链接、引用、一致性→处理用户待确认事项→独立完整可回滚提交→远端回读→记录结果与下一批依赖。禁止强推、覆盖用户修改。每批至少一独立提交，可合理拆分；任何功能、素材确认、技术选型或测试状态变化须在对应提交同步相关文档。历史记录与当前规范分离。
本文件任务状态随各批提交更新。提交 ID 可由 Git 历史回溯，不要求在同一提交内填写该提交自身 SHA。

## 11. 最终验收清单（初始均未完成）
### 完整性
- [ ] 44份原有文档完成审查。
- [ ] 7份计划新增专项文档建立。
- [ ] 全部有效文档及本实施台账纳入索引。
- [ ] G6发布文档未提前编造。
### 一致性
- [ ] 所有用户确认规则保留。
- [ ] 地图研究决策准确归档。
- [ ] 无有效规范之间的矛盾。
- [ ] 无失效像素规格和素材验收规则。
- [ ] 文档与代码、素材、测试状态一致。
### 可实施性
- [ ] 剩余开发工作有明确任务。
- [ ] 素材需求可指导生产。
- [ ] 地图和渲染接口有明确依据。
- [ ] 技术契约有输入、输出、异常说明。
- [ ] 任务依赖和验收门禁明确。
### 仓库治理
- [ ] 禁止未经确认素材提交的规则明确。
- [ ] 文档变更可追溯。
- [ ] 未测内容未标通过。
- [ ] 每批修改均提交。
- [ ] 所有提交均远端回读。
- [ ] 无未经批准源码或资产变更。

## 12. 执行记录
- 2026-12-01：按用户要求将5批46项任务及文档变更范围保存入库；仅创建本计划并增加文档索引入口，不开始 B01–B05。原审查未重跑全部测试或逐文件验证素材，历史结论须在对应任务核实。
- 2026-12-01：回读原基线 Git 树，确认实际44份既有 Markdown，原统计漏计 DOCUMENTATION_PLAN.md；矩阵覆盖全部44份既有文档及7份计划新增，无重复或遗漏。本实施台账另计。
- 下一任务：B03-01。B02八项文档契约与集成验收规划完成；实际世界渲染、水网、道路、真实外部快照仍待验证，原正式门禁不变。


### B01-01 基线核查证据（2026-12-01）
- 状态：DONE（仅完成基线核查，不代表 G3 或其余 B01 任务完成）。审查输入：[main 固定提交 d664ce4](https://github.com/zhengxia19/Infinite-Valley/tree/d664ce49db6c4ccdea23f78c9cf07e03ae2a1566)，Git 树 `43c3685df2f1fbf8c68d84f95584fd9206811d2c`，递归结果未截断。与原审查基线 `6900d72` 比较，仅 DOCUMENTATION_PLAN.md 与本台账变化，源码、资产及工作流不变。当前核查提交前共305个树条目（264个文件、41个目录）、45份Markdown、160个独立PNG文件（不含ZIP内部及运行生成图片）、176个 assets/ 文件、6个 src/ 文件、2个 tests/ 文件。
- 文档矩阵：44份原有文档全数存在，另有本台账1份；计划新增的7份专项文档尚不存在，G6的 CHANGELOG.md、docs/PLAYER_GUIDE.md 未创建，符合既定范围。此处为存在性核验，不是44份文档内容最终审查。
- 实际源码：`src/world/generator.ts` 为 prototype-0.1 确定性地表生成器，32×32 Tile Chunk、512×512 Tile Region 常量、负坐标、NFC种子、噪声地形、稳定资源ID、邻域mask、25区块缓存及预览出生点；`src/client/main.ts` 为占位图形探索预览，`/?review=1` 动态导入 `src/client/asset-review.ts`，实际人物与素材、两隔离场景、季节、缩放、门和遮挡；`asset-review-core.mjs`、`terrain-stitch.mjs` 为组合及地形处理。两入口同用Phaser，不是两套正式引擎；未统一为正式程序化村庄/自然世界。区域连续水系道路、正式出生BFS、跨区域建筑与碰撞以及服务端/客户端黄金hash仍待验证。仓库无 src/server、src/simulation、src/protocol、src/content、src/agent、skills/infinite-valley 实现；正式账号、SQLite权威存档、多人同步、AI SDK/MCP及管理员CLI未实现。未发现 Hexagonal Earth 集成文件或依赖；历史研究细节待 B02 核实。
- 工程依赖：`package.json` 版本0.0.1，Node >=22.12.0、Phaser 4.2.1、TypeScript 5.9.3、Vite ^8.0.8；CI实际解析Vite 8.4.0。Playwright 1.56.1 在CI临时安装。无 package-lock.json，CI用npm install而非npm ci；Node 22大版本及 Actions v4 未完全锁定。已提供 dev、typecheck、build、test、assets:review、predev、prebuild；尚无正式服务端、lint、多人e2e/load脚本。生成的 public/asset-review/、dist/ 不入Git。依赖锁定属后续工程实施，不在本任务修改。
- CI直接证据：[运行46567940607](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46567940607)，[job 142371534063](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46567940607/job/142371534063)，2026-12-01 UTC，head为上述固定提交。直接读取工作流步骤与原始job日志：Node原生测试12项通过、0失败（world 4、asset-review 8）；npm install、资产构建、tsc、Vite生产构建、Chromium安装、浏览器交互及artifact上传均成功。源码测试覆盖负坐标/NFC、30种子边界/顺序/资源归属、1000区块缓存上限、坐标边界、163组件归档、分层合成、分区像素一致、桥/门/碰撞、建筑入口/水车、图集等；不等于正式服务端或真实设备性能验收。
- 最新CI实际测量：构建日志 source=163、refined=199、registered=18、atlasPages=2、removed=20、chunks=48；浏览器 crossedX=922.7576、occluded=1，脚本含离开遮挡后清零断言，页面 errors=[]；帧率23.5977 FPS、p95帧间隔50.1ms，采样约2秒，headless CI runner，不是PC/手机性能基准，不宣称D12通过。测试artifact ID15449022324，名称 asset-review-browser-results，526388字节，查询时未过期（2027-03-01 UTC到期）；仅核验artifact元数据，未下载查看内部截图。CI日志另有Actions v4的Node20运行时弃用警告，留B01-09/B04/B05及后续工程任务评估，非当前构建失败。
- 素材实存核验：160个独立PNG包括 environment_v1候选36（34组件+2预览）、environment_layers_v1派生30、男女V2角色各14共28、农事动作4、旧环境母版5、V3水体14/岩石12、V4环境23、新批准母版5、placement_v3预览3。统计不等于资产ID或用户验收数。components.zip 存在，1415543字节；approved_review.html 存在，1881798字节；本次CI资产构建读取两者并逐组件核验163个PNG一致，构建199运行组件及2页图集。五张新母版全部存在，Git树字节数与 masters_manifest.json 一一吻合：
  - terrain_ground.png 3518517字节
  - building_components.png 2125872字节
  - bridge_modules.png 2423708字节
  - trees_refined.png 3079098字节
  - fences_and_props.png 2220293字节
  本次没有重新下载五张大PNG逐字节计算SHA-256；历史归档记录称已复验，当前仅核实文件存在、长度、清单及历史证据。不得将母版存在、原稿视觉确认、技术处理或隔离Phaser场景通过等同于正式世界/完整D09验收。原批准状态保持。
- 后续文档修正线索：README仍称完整构建待确认；OPEN_WORLD_01仍称CI待执行；DEVELOPMENT_GUIDE称无源码；DEPLOYMENT称无实际构建；TEST_AND_ACCEPTANCE整体未执行；THIRD_PARTY_NOTICES仍称依赖未安装及AI素材未生成；ROADMAP状态未跟进；旧32×48人物规格、旧图片验收措辞、环境资产历史状态需要区分现行规则和历史。B01-02至B01-09分别处理，不在本次提前修订。原C01–C26、单一世界及素材确认门禁保持。
- 验收范围：已读取最新远端提交/完整树、变更比较、计划矩阵、主要实现与配置、测试源码、CI步骤与日志、素材清单及文件元数据。B01-01所需基线证据已具备；未本地重跑测试、未做逐素材内容/许可审计、未访问正式运行实例、未完成用户实时验收或真机/多人/性能测试；这些不属于本任务完成声明。无新素材、源码、配置或设计修改，无待用户决定事项。
- 交付：本台账内基线证据与任务状态，同一独立 Git 提交（提交号从本段所在Git历史回溯，避免自引用）。下一任务 B01-02，建立 PROJECT_STATUS.md；B01-02 至 B05-07 保持 TODO。

### B01-02 项目状态文档（2026-12-01）
- 状态：DONE。输入：main @ [eca03fd](https://github.com/zhengxia19/Infinite-Valley/tree/eca03fd2d7b3f07ccd032fe79a6739d9eb1f79d7)、B01-01核查记录、D01/D15/D17/D19、素材目录及D12。重读Git树确认264文件/45 Markdown，原状态文档不存在；已读取最新CI [46570133915/job 142378950625](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46570133915/job/142378950625) 原始日志，12测试全通过、Vite 8.4.0、资产构建与浏览器交互成功，23.4099FPS/p95 50ms，不代表真机达标。
- 交付：[PROJECT_STATUS.md](PROJECT_STATUS.md)，涵盖设计边界、G0–G6状态、源码/依赖、预览入口、测试、素材确认/归档/集成、文档治理进度、缺口与门禁、待决策和下一任务。状态证据与对应固定提交关联；未将未完成的G3标为通过。
- 边界：仅新增状态文档及同步本台账，未修改源码、配置、素材、设计、旧路线图或索引（后者为B01-03/04）。未本地重跑测试、下载PNG复算哈希或进行新用户验收；初次连接中断后重试成功，无当前实施阻塞。无需要立即确认的决策。
- 验收：状态与最新CI及B01-01证据一致，区分已完成、部分、待办、历史阻塞待复核、待用户验收、延后；下一任务 B01-03。提交号由本段Git历史回溯，同一提交完成文档与任务状态更新。

### B01-03 文档索引重构（2026-12-01）
- 状态：DONE。输入：main @ [79b6cab](https://github.com/zhengxia19/Infinite-Valley/tree/79b6cab04a406ca34a45c7582e72c52ef7a0fe0b)、完整Git树（未截断）、原D01–D28索引、项目状态、D15/D17及现有专项/附属文档内容。核对46份现存Markdown（26正式设计+10治理/专项/验证+10附属）；另有6份未建专项与D22/D23两份G6延期文档。
- 交付：[DOCUMENTATION_PLAN.md](../DOCUMENTATION_PLAN.md) 重构，保留D01–D28及原编写阶段，明确职责、权威域、依据/关联、适用阶段、存续状态，新增按任务选读和同步维护矩阵。阅读/接口关联不等于D17实施依赖，不改变核心决策。
- 验收：用固定Git树逐一比对索引路径，46份现存全覆盖、无重复、无缺失；8份待建路径未生成链接；正式基线26份、治理最终52份统计一致。任务台账、项目状态同步为3/46；下一项B01-04。
- 边界：仅修改索引、台账与状态汇总，未修改源码、配置、素材、D17或其他专项；未重跑本地测试，不将全量文档内容审查标完成。无需要立即由用户确认的决策或实施阻塞。提交由本段Git历史回溯。

### B01-04 路线图状态同步（2026-12-01）
- 状态：DONE。输入：main @ [d012368](https://github.com/zhengxia19/Infinite-Valley/tree/d012368324ac90f2fe80f7c2d61243bab029bf64)，原D17、D01/C01–26、D12、D13、D03/ART01–05、B01-01及项目状态。比较eca03fd至d012368仅三个治理Markdown变更；直接读取最新CI [46576740497/job 142401006591](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46576740497/job/142401006591) 原始日志，12通过/0失败、Vite8.4.0、素材构建/Chromium成功，18.4281FPS/p95 66.7ms，非真机验收。
- 交付：[ROADMAP.md](ROADMAP.md) 重构，保持原21项任务ID、前置依赖及原交付/验收列逐项一致；补充各任务已有证据、未完成工作、G0–G6阶段状态、原依赖图文字表达、G3–G6门禁与维护规则。G0–G2仅设计成稿DONE，G3-01/02/05 PARTIAL，G3其余4项、G4三项、G5六项TODO，G6两项DEFERRED；不以设计/治理完成率表示游戏完成率。
- 验收：程序逐项比较原任务ID/前置/交付及验收内容不变，状态合计21；核对新增内部链接及状态/台账同步；下一项B01-05。无新设计决策、无立即待确认或实施阻塞；未重跑本地测试、未修改源码/素材/配置、未提前执行工程任务或更改原门禁。提交由本段Git历史回溯。

### B01-05 项目入口修正（2026-12-01）
- 状态：DONE。输入：[main @ 673a3e2](https://github.com/zhengxia19/Infinite-Valley/tree/673a3e2191eba2b529abe7ee91a06c8c82ae254a)、原README、package.json、index.html、src/client/main.ts及asset-review.ts、项目状态与D17。实际核对Node要求、npm脚本、127.0.0.1监听、根路径及review=1分流、方向控制、场景/季节/缩放/门/复位控件、素材预构建；Git树无lockfile。对照实际源码，点击目标移动不宣称完整寻路。
- 实测证据：读取最新完成CI [46577654268/job 142404073989](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46577654268/job/142404073989) 原始日志，12通过/0失败、Vite8.4.0、实际素材构建及Chromium交互成功，crossedX=920.132、occluded=1、errors=[]、33.1568FPS/p95 33.4ms；仅headless短时诊断，不是设备或完整游戏验收。B01-04至本基线仅治理文档变化。
- 交付：[README.md](../README.md)，区分目标与现况、环境要求、克隆安装/启动、两种实时预览及操作、实际工程命令、限制、文档导航与许可边界。明确本地地址非公网，原型不具备正式服务端或多人功能；保留用户确认及素材门禁。
- 验收：逐项比对npm命令、入口和控件与源码/配置；核对全部README相对路径存在并同步状态/台账，进度5/46；下一项B01-06。未本地重新安装或启动，不宣称根路径完整浏览器验收；未修改代码、素材、配置、D17任务依赖或设计，无当前阻塞及新增待确认事项。提交由本段Git历史回溯。

### B01-06 过时内容清理（2026-12-01）
- 状态：DONE。输入：main @ [7923651](https://github.com/zhengxia19/Infinite-Valley/tree/792365184a4943a3ea55c44e8724f4415819b104)、完整Git树46份Markdown、B01-01至05已核实证据、实际脚本/素材/历史确认记录。核查工程与设计、艺术专项、素材及工具附属说明，识别无源码、无构建、未安装/生成、待CI、已批准未迁移、未归档/未接入、旧尺寸及旧候选验收措辞。未将仍真实未完成项当作过时描述删除。
- 最新已核实CI：[46578295814/job 142406207059](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46578295814/job/142406207059)，12测试通过/0失败，Vite8.4.0、163源/199运行组件、18配准对象、2页图集、48诊断区块，跨桥x=922.5416、occluded=1、errors=[]、35.7995FPS/p95 33.4ms（短时headless，非真机）。本次读取原始日志，不重跑本地测试或素材哈希。
- 交付：D16/D14/D13/D21/D18、OPEN_WORLD_01、ADR索引，8份相关美术文档中的7份（ASSET_TOOLCHAIN、ASSET_SELECTION、CHARACTER_SAMPLE_V2、CHARACTER_SAMPLE_VALIDATION、ASSET_CATALOG、ENVIRONMENT_PLACEMENT、ASSET_PIPELINE）及10份素材/工具附属说明更新；README/D17/项目状态/本台账同步。D13只修正总状态，逐T证据映射B01-08；D21只同步实际引入，完整许可审计B01-09/B03；D15规范强化B01-07；地图契约与逐ID素材台账/技术规范仍留B02/B03；不改变历史确认或扩大技术验收。
- 保留2026-11-27各阶段DNS、离线实验、原图未传输、候选待确认等当时记录，增加当前状态提示；真实仍缺的早期原稿/脚本、锁文件、正式服务器、完整视觉/真机等不标完成。已确认新素材不重生成，未确认素材不得提交（含候选及测试），非新增政策。
- 验收：核对修改范围仅Markdown、路径、状态及证据，治理6/46，下一项B01-07。未进行全仓最终一致性验收（B01-10/B05）、未修改源码、配置、二进制、Manifest、核心设计或正式依赖。无需立即确认事项；分组检索遇单次调用数量上限，拆分读取完成，不影响交付。提交由本段Git历史回溯。

### B01-07 Agent开发规范强化（2026-12-01）
- 状态：DONE。输入：[main @ e290a5a](https://github.com/zhengxia19/Infinite-Valley/tree/e290a5a758ce1da8cae6977c514316df2590578f)、原D15、D01/C01–26、文档权威索引、D03/D09、D17及既有用户确认/禁止未批准素材提交要求。完整树仅有根AGENTS.md，无下级同名规范。B01-06相对前版仅28份Markdown修改。
- 交付：[AGENTS.md](../AGENTS.md)，7节：接手依据、用户确认及范围、基线、实时素材交付、测试证据、Git提交回读、最终自检。明确已授权定义任务无需重复审批，实质性决策先确认；未批准素材（含候选、测试、派生及内嵌组合）禁止提交任何分支；本地实时场景确认后才归档。明确每次修改提交不覆盖素材确认门禁，禁止以提前提交规避。保留设计、阶段依赖、证据要求及既往批准范围；新增表格/自检是既有规则的执行化，不是新产品决策。
- 本次核对最新CI [46579055981/job 142408720827](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46579055981/job/142408720827) 原始日志：12项通过/0失败，Vite8.4.0、素材构建及Chromium成功，crossedX=922.7836、occluded=1、errors=[]、23.6838FPS/p95 50.1ms（headless短时，非真机）。仅文档任务，未本地重跑游戏测试；完整逐T证据映射留B01-08。
- 验收：核对D15与D03/D09/D17/治理台账的确认边界、链接、原约束保留、任务进度7/46及下一任务B01-08；仅修改Markdown，未修改代码、配置、素材或核心设计。提交由本段Git历史回溯；无新增待确认决策或实施阻塞。

### B01-08 测试与验收状态同步（2026-12-01）
- 状态：DONE（文档证据矩阵交付，不是正式游戏验收通过）。输入：[main @ f0d07bf](https://github.com/zhengxia19/Infinite-Valley/tree/f0d07bfacde5e7319635ee1530eaae27beaa9db6)、原D13的T01–29、D03/D09/D12/D17、实际world.test.ts、asset-review.test.mjs、browser-test.mjs、CI工作流及历史验证记录。
- 最新[CI 46581285269/job 142416195489](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46581285269/job/142416195489)：原生测试12/12通过、0失败；构建与单页Chromium成功，163源/199运行组件、18配准对象、2图集、48诊断区块；栅格71ms、启动608ms、跨桥921.3904、遮挡1/复位清零、errors=[]、35.7995FPS/p95 33.4ms（短时headless）。artifact 15454154356元数据已核实，未下载内部截图；未本地重跑。历史环境故障和素材拒绝记录保留。
- 交付：[D13](engineering/TEST_AND_ACCEPTANCE.md) 保留29项原验收文字，逐项增加状态、证据ID、范围与剩余验收；原生W01–04/A01–08与额外B01脚本证据索引，ART/PERF状态及失败/未测口径。正式T共0 PASS、9 PARTIAL、19 NOT_RUN、0 FAIL（无正式失败证据）、1 NEEDS_CONFIRMATION（T14技术前置未齐，不请求当前批准）；与原型CI通过数分离。更新OPEN_WORLD_01、ENVIRONMENT_PLACEMENT、D17及PROJECT_STATUS。
- 验收：逐项比较原T编号/要求保持一致，29项唯一、状态统计一致，原门禁保留；核对内部路径与实际差异仅Markdown、任务状态8/46、下一项B01-09。无新产品决策、未修改源码、素材、配置、测试脚本或实际验收标准，无实施阻塞及需立即确认事项。提交由Git历史回溯。

### B01-09 许可与来源审计基线（2026-12-01）
- 状态：DONE（许可登记和缺证审计基线完成，实际许可闭环PARTIAL，G6授权门禁未通过）。输入：[main @ b59241a](https://github.com/zhengxia19/Infinite-Valley/tree/b59241a3d38e86ea63eb34a1d1f495deb24b4eaa)、Git树、LICENSE、package.json、实际31份源码/脚本/HTML引用及来源线索扫描、核心代码实现、资产目录、生成ID及Manifest/README历史证据。无新增依赖或素材。
- 直接核实12组特定上游版本/commit许可文本及blob SHA：Phaser4.2.1、TS5.9.3、Vite8.4.0、Playwright1.56.1、Node22.23.5、npm10.9.9、三个实际Actions SHA及历史Pillow12.3.0/NumPy2.3.5/SciPy1.17.0；另核TS第三方通知、Vite包级与根许可、Playwright NOTICE/core声明、上游依赖范围。公开OpenAI个人条款已查询，不能证明每批历史适用及输入权利。初次网页直接读取上游文件失败，改用GitHub固定ref读取成功；未下载实际npm包/构建物或重算素材PNG哈希。
- 最新[CI 46581864403/job 142418140749](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46581864403/job/142418140749)：12项通过/0失败，Node22.23.5、npm10.9.9、Vite8.4.0，实际Actions提交SHA及Node20运行时弃用警告已记录，构建/Chromium成功，33.6550FPS/p95 33.4ms（headless非真机）。未本地重跑游戏测试。
- 交付：[THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md)，L01–19软件/依赖项、C-L01–05代码、A-L01–10素材来源、LIC-01–06未闭合事项；明确实际运行/开发/参考边界、许可原文及再分发要求，缺lockfile/实际传递依赖和bundle清单、内置算法出处、AI输入/模型/当时条款、早期原稿与新资源许可待审。未发现已证实冲突，不宣称完整合规。后续B02/B03/B04/G3/G6按责任闭合；不更改核心设计、现有视觉批准、LICENSE或任何源码/二进制/配置。
- 验收：核对实际源码/配置/素材路径、12组上游许可引用及文档内部链接、任务状态9/46、下一项B01-10；本任务无剩余执行阻塞，无需立即决定新方案。实际权利缺证及发布限制如实保留；提交由Git历史回溯。

### B01-10 第一批一致性验收（2026-12-01）
- 状态：DONE；B01 10/10完成。输入：[main @ 92403eb](https://github.com/zhengxia19/Infinite-Valley/tree/92403eba758529c1706df3158f545baff7a91166)，原始设计基线6900d728667d94e0cde17b789fa43c05c842888e，两棵完整Git树及所有46份现存Markdown；实际源码/测试/CI、资产清单及D21审计记录。只验收本批文档交付，非游戏G3或全部B01–B05最终验收。
- 树对比：原基线263文件/44 Markdown，当前265文件/46 Markdown、41目录、160独立PNG。原44份文档均保留；新增治理台账、项目状态；原28份Markdown有变化，所有非Markdown blob SHA一致、无删除或新增非Markdown。LICENSE、源码、配置、PNG/ZIP/HTML、Manifest/Atlas均未改。本次未重新下载大PNG计算SHA-256；Git blob比对不是重新校验历史母版内容。
- B01范围核查：46份现存文档索引全覆盖、无重复，另6份计划专项与2份G6延期分列；原D01–D28路径和编写阶段保持；原21项D17任务ID/前置/交付及29项T原验收文字逐项比对一致。46份文档按15/15/16分组读取，242处Markdown相对链接引用目标存在（184+36+22；含2处同一B01-01标题片段，标题存在），不含外部链接可用性/代码内动态引用审计。初次整批读取超工具调用上限，分组完成。最终B05仍负责全仓权威内容、所有引用、追溯及接续验收。
- 逐项结论：项目状态与源码/构建/两入口一致；G0–G2仅成稿、G3-01/02/05 PARTIAL、其余G3四项/G4/G5未实施、G6延期；D13状态0 PASS/9 PARTIAL/19 NOT_RUN/0正式FAIL证据/1 NEEDS_CONFIRMATION（T14前置未齐）。D15/D09禁止未确认素材提交、要求实际Phaser可操作场景、明确用户确认与技术验收边界；D21的12组上游许可文本、19软件记录、5代码分类、10素材分类及LIC-01–06缺口保留。核对V3/V4/V2、农事与母版历史生成记录，不把视觉批准当作许可证明。地图未集成/服务端未实现/真实设备与容量未验收均保留。
- 最新[CI 46582742016/job 142421082110](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46582742016/job/142421082110)，对应92403eb，Ubuntu24.04、Node22.23.5/npm10.9.9、Vite8.4.0，12/12自动测试、0失败，资产/构建/Chromium与报告上传成功，163源/199运行/18配准/2图集/48诊断区块，栅格73ms、ready689ms、跨桥922.0156、遮挡1及退出清零、errors=[]、29.8701FPS/p95 50ms，约2秒headless诊断而非真机验收。读取实际源码断言及原始日志，未本地重跑。D13保留B01-08原E01固定证据并追加本次回归。
- 收口修正：状态基线与下一任务、已完成任务的过时指向、D09候选交付版本标识（基线commit+本地版本而非先提交未批准资产）、截图仅证据；项目状态区分本批完成与后续契约未完成。未改变原阶段门禁、用户确认范围、产品规则及开发依赖；原最终20项验收清单仍待B05逐项最终确认，不预填通过。
- 验收：第一批10项交付均已登记，实质性未完成项在D13/D21/PROJECT_STATUS及B02–B05明确责任，不影响本批文档状态验收。总体10/46，36待实施，下一项B02-01（地图决策归档，先核实实际数据、许可、研究范围及历史阻塞；不正式替换地图）。本次无需要立即确认的设计决策或剩余文档实施阻塞。提交由Git历史回溯；远端差异仅文档。

### B02-01 地图决策归档（2026-12-01）
- 状态：DONE（文档归档）；输入main @ [1055749](https://github.com/zhengxia19/Infinite-Valley/tree/105574916b8e626cea21d819d2f54d56a246dc22)、原2026-11-27建议B及用户“按建议执行”、D05/ADR003/D19/D21/D17、实际generator.ts、package.json与完整Git树。原授权仅宏观数据验证性方向，不是正式六角地图替换批准。
- 核查：[官网](https://hexagonal.earth/)及[sources.json](https://hexagonal.earth/maps/sources.json)实际可读；官网源码及LICENSE网页404，GitHub API同样404；height/river manifest与isometric网页抓取失败，未取得HTTP状态。容器socket及urllib实测两域名DNS Errno -3，无法下载实际栅格。已读取各上游公开许可；Holdridge/UNEP-WCMC商业及再分发限制，HydroRIVERS v1许可对独立再分发及衍生作品分发限制，Natural Earth公有领域、NOAA/NASA来源边界，官网原创CC BY 4.0声明非整包许可；详细URL、依据、版本及缺证见ADR014。实际数据集成BLOCKED；未实测二进制、适配、浏览器、性能或双端hash。
- 交付：[ADR-014](decisions/ADR-014-HEXAGONAL_EARTH.md)，同步D19/D05/D18/D21、文档索引、路线图、当前状态和本台账；保留原D05、Seed、方格、世界规则、视觉与正式门禁。新增1份计划专项，现存47份Markdown、剩5份计划专项，最终52份口径不变。HE-B01–05记录实际阻塞及后续验证/用户确认；无源码、素材、数据、依赖、配置、LICENSE或算法变更。B02-01归档完成不代表地图已采用或数据可再分发。未重跑游戏测试，引用既有B01-10回归作为原型基线，不用作本研究通过证据。
- 验收：用户授权与技术/许可边界独立登记、可追溯来源、实际访问失败如实记录、原D05正文不变（仅ADR补记）；任务11/46，B02 1/8，下一项B02-02。无新增实质性决策，不提前确认正式采用；待证事项见ADR014及LIC-06。提交由Git历史回溯。


### 用户决策补记：ADR015 私人研究标准（2026-12-01）
- 用户明确指示：“忽略许可的问题。本项目是作为私人研究、测试项目。按这个标准”。按私人非商业研究优先，将完整商业/再分发许可审计从当前技术前置中移出；保留既有许可事实与未来公开发布审计。GitHub仓库API核实public，不调整可见性，不上传受限第三方样本。
- 同步D01/D15/D19/D21/D09、ADR014、参考、入口、状态、路线图、索引及工具链；HE-B02转DEFERRED，实际DNS/404及数据未下载事实不变；不更换地图方案。B02-02按可获取性、格式、坐标、尺度、版本、缓存、失败处理验证，不再因商业许可缺证否决研究候选。
- 本次为用户决策同步，不是新增治理任务或B02-02实施。维持11/46、B02 1/8，下一项B02-02；不改原开发/验收编号、代码、数据、素材、配置或LICENSE。提交由Git历史回溯。


### B02-02 宏观地理数据契约（2026-12-01）
- 状态：DONE（文档契约），基线[5b6fafd](https://github.com/zhengxia19/Infinite-Valley/tree/5b6fafd0422589a2ad266618901fa74c3e222c04)。依据D05/ADR014/015/D10/D12及官网/实际sources.json；不追加商业许可审计或更换路线。
- 数据核查：官网/来源JSON可读，H/E/R与L/S/D/V/N同源URL、声明版本/格式/尺寸/编码登记；两manifest及两PNG网页不可读；HydroRIVERS产品页与全球/亚洲Shapefile入口已定位，工具不支持ZIP；NASA原链接重定向。8个真实容器HTTP Range请求均DNS Errno -3，未获真实字节、hash、河流通道或解码；HE-B01/B03仍BLOCKED。
- 交付：[D05](design/WORLD_GENERATION.md)宏观数据契约，包括全局Tile中心、候选经纬映射/尺度、分类与连续采样、有效域/缺失、固定快照/manifest/规范化、只读接口、缓存内存估算、失败语义及G3真实验证。候选比例、分片、正式融合待实测或确认；原D05正文、Seed/版本、方格、边界、采用状态不变。
- [OPEN_WORLD_01](validation/OPEN_WORLD_01.md)记录实际网络失败和Python人工4×2栅格10组断言/1027点行SHA；非项目测试或实际独立Region/双端/真实数据验证；未重跑CI，原正式验收状态不变。
- 文档治理12/46，B02 2/8，下一项B02-03；真实下载/解码/集成仍需G3验证。仅Markdown更新，原21项开发任务/依赖及既有设计不变；无新增正式选型、代码、素材、配置、数据或LICENSE变更。提交由Git历史回溯。


### B02-03 世界生成契约（2026-12-01）
- 状态：DONE（文档契约）。输入[main @ 0116c28](https://github.com/zhengxia19/Infinite-Valley/tree/0116c285d9d8c14d113e0ab5adf4eb510a88adb6)、D05/ADR014/015/D10/D11/D12/D13/D25/D28、实际generator.ts/world.test.ts/client/main.ts。原prototype-0.1、Seed选择权、世界边界、正方网格、唯一世界、阶段验收与原设计保持。
- 交付：[D05](design/WORLD_GENERATION.md)新增世界生成执行契约：规范Seed与世界身份/epoch/生成版本区别、固定快照/映射兼容身份、负坐标及部分边缘Chunk/Region、纯生成及salt/共享边/halo/唯一归属、ChunkBase编码与权威Delta、加载/活跃/渲染及引用/请求代次/惰性结算/释放、失败与恢复、原WORLD/T验收映射。同步D10/D11/D28/D13/OPEN_WORLD_01/ADR014及状态/路线图。具体新hash、正式二进制编码、schema/CLI及尺度不锁定；原D05及既有正式验收表保留。
- 独立JavaScript复算16个坐标、NFC与hello测试向量，找到不同Seed research-72520c1d/research-ae64d46d同32位hash 0x42446389；证明hash非身份。P64/128完整映射纬度超180°，P256仅候选；原型数组5120B/Chunk非实测RSS。证据与复现口径见[OPEN_WORLD_01](validation/OPEN_WORLD_01.md)。不当作项目测试或正式验收失败。实际[CI 46591076477/job 142448769870](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46591076477/job/142448769870)日志12/12通过、0失败、Vite8.4.0/Chromium成功、29.8626FPS/p95 33.4ms短时诊断；未本地重跑。真实快照未取得，本轮未重试下载或新增商业许可审计，原阻塞保留。
- 验收：原正文及原21项开发任务/依赖、29项T状态不变；仅Markdown变更，文档13/46，B02 3/8，下一项B02-04。原正式数据/网络/持久化/视觉/性能均未新增通过证据。无新增正式选型或待立即确认决策；未修改源码、素材、实际数据、配置或LICENSE。提交由Git历史回溯。


### B02-04 自然地形契约（2026-12-01）
- 状态：DONE（文档契约）；基线[main @ ba67b7b](https://github.com/zhengxia19/Infinite-Valley/tree/ba67b7bc5a4c09843e5c07f5eae08dace6550f38)；D05/B02-02/03/D03/D06/D08/D25、实际generator.ts、terrain-stitch.mjs、asset-review-core.mjs、两项目测试及历史V3验证。五生态、原方格/坐标/世界界限、出生资源与交易可达、原视觉/性能/用户确认不变。
- 交付：[D05](design/WORLD_GENERATION.md)自然地形执行契约：连续场到地表分类、共享边端口身份/方向/宽度/切向、下降秩避免跨区有向环、有限查询及区域内部路径/汇流/合法终点、跨界湖岸与水域掩码、岸线距离/多材质/halo及逻辑碰撞、资源归属和下游选址接口、失败策略及G3验收。同步环境组合、D13与验证、项目状态/路线图；原D05保留。具体阈值、尺度、河流密度、端口几何和正式算法待实测，不增加群系或玩法、不擅自选择外部数据替代。
- 实际独立JS合成30 Seed×7×7有限Region图，2520共边、1138有效端口直线水格带、1470起点路径、96首边同高破平、332无出边起点、最长6步、0失败。仅候选秩/端口算术，不是实际河网、湖泊、内部寻路或视觉通过；复现口径见[OPEN_WORLD_01](validation/OPEN_WORLD_01.md)。最新[CI 46594489896/job 142460112483](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46594489896/job/142460112483)（ba67b7b）12/12通过、0失败、Vite8.4.0/Chromium成功，39.9401FPS/p95 33.4ms短时诊断。未本地重跑项目测试或重试外部数据下载，不追加商业许可审计。实际Region、水系、外部快照和正式渲染未实现或未验收，原D13状态不改。
- 验收：原正文、21项G任务/依赖、29项T要求和状态保持，修改仅Markdown；任务14/46、B02 4/8，下一项B02-05。无新增待立即确认的正式决策，未改源码、素材、数据、配置或LICENSE。提交由Git历史回溯。

### B02-05 村庄与道路、D05拆分（2026-12-01）

- 状态：DONE（文档契约）；固定基线 [8b210cf](https://github.com/zhengxia19/Infinite-Valley/tree/8b210cff004261423e10b6912b2195aff92ccfd6)；用户明确执行B02-05并处理D05膨胀，依D05/B02-02–04/D06/D07/D08/D25、环境组合、现有generator.ts及asset-review-core.mjs。保留五模板/每村5–12栋、0–2候选/Region、出生5×5/100/256 Tile初值、公共保护与原门禁。
- 交付：[D05总纲](design/WORLD_GENERATION.md)保留原基础规则、原三个标题锚点及专题入口；B02-02/03/04原完整正文逐字迁入[WORLD_GEOGRAPHY.md](design/WORLD_GEOGRAPHY.md)、[WORLD_GENERATION_CORE.md](design/WORLD_GENERATION_CORE.md)、[WORLD_TERRAIN.md](design/WORLD_TERRAIN.md)；新增[村庄道路](design/WORLD_SETTLEMENTS.md)作为第四子契约，按职责限定选址/有限halo仲裁、跨Region道路端口、桥/水车、出生及交易点BFS、保护和失败语义。候选算法、阈值、距离度量、正式数据编码/素材映射待G3/B02-06/07，不改变核心设计。历史证据保持；不增加D编号或任务，实际51份Markdown，预计56份（原52+4），5份原计划专项仍待建。
- 核查：30 Seed×5×5 合成Region，1200条共边正反复算、1371对重叠候选、152个胜出候选、30次逆序胜者集合比对，另5个固定栅格BFS（连续桥面:可达；断桥:不可达；无桥:不可达；入口阻断:不可达；桥入口阻断:不可达），0失败。仅独立合成候选模型；[验证记录](validation/OPEN_WORLD_01.md)列出方法及局限。固定基线CI 46601275295/job 142482799143 已成功，未本地重跑。真实外部快照未取得，未重试；真实Region路网、完整出生/交易与权威碰撞待实施。
- 验收：原21项G任务、29项T要求及状态不改变；仅Markdown变更。文档15/46、B02 5/8；下一项B02-06。无新的已锁定正式技术选型或需立即确认事项；未改源码、素材、数据、配置、LICENSE。提交由本段Git历史回溯。

### B02-06 地形与素材映射（2026-12-01）

- 状态：DONE（文档契约）；固定基线 [a7a49ce](https://github.com/zhengxia19/Infinite-Valley/tree/a7a49ce456a8744d1c2ef3c103804f3bf2f6eeee)。读取D05自然地形/村庄道路/D03/D06/D09、generator.ts、asset-review-core.mjs、terrain-stitch.mjs、实际构建/归档/图集/测试、批准HTML原Git blob及母版清单；不更换素材、生成算法或设计规则。
- 交付：[D05 WORLD_MATERIALS](design/WORLD_MATERIALS.md)第五权威子契约，具体批准源ID、11陆地材质64纹理、实际V3深浅水、6逻辑Terrain/5群系/12渲染键区分、8邻接47合法mask、四格全局混合及变体、跨区halo、河岸/道路/地基、季节及缺失策略、验收/交接；不把未批准候选或历史布局当正式实现。D05总纲仅增加导航；实际52份Markdown、预计57份，5份原专项待建，D编号及46项任务不增。
- 核查：163个源ID、64个陆地PNG头（32×32、8bit RGBA）；256种原始邻域mask规范化为47种合法mask；518400组12材质四格权重组合（含水，5×5权重网格）归一且非负；49152个合成像素整图/分片一致，0失败。独立数学/PNG头检查，未解码实际纹理或复算ZIP/母版SHA。基线[CI 46607026138/job 142502285194](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46607026138/job/142502285194)已成功，步骤状态核实，未本地重跑或读取详细日志。实际Region拼接、权威材质Delta、全部季节/耕地/水动画与视觉/真机待G3及对应功能阶段；外部数据阻塞未重试。
- 验收：原21项G任务/依赖、29项T要求及状态不变，仅Markdown；文档16/46、B02 6/8，下一项B02-07。无新增正式选型或需立即确认事项，不改源码、素材、数据、配置、LICENSE。提交由本段Git历史回溯。

### B02-07 世界渲染契约（2026-12-01）

- 状态：DONE（文档契约）；固定基线 [edb6dbc](https://github.com/zhengxia19/Infinite-Valley/tree/edb6dbc44a29069a5bcf7c12137f898db1aaf8aa)。依据D03/D04/D05五子契约/D06/D09/D10/D12/D13/D17、main.ts、asset-review.ts、生成及素材构建和浏览器测试；保持原技术/视觉/权威规则。
- 交付：[WORLD_RENDERING](engineering/WORLD_RENDERING.md)（原计划专项）统一两个Phaser入口输入职责、相机重定位/拾取、图层及全局稳定排序、锚点/独立遮挡/碰撞、跨Chunk实体唯一视图、资源引用和释放/旧结果拒绝、预算核算与验收。明确现有review不消费anchor、同Y不稳定、预加载及无正式流式资源释放、120px/s诊断与128px/s正式速度区别；未修改实现。理论RGBA8：每逻辑Chunk 4MiB，9/25/49块36/100/196MiB，当前48分片+2图集20MiB（不含人物/其他资源/副本）；25整块纹理超手机64MiB预算，实际策略待G3实测。文档现存53份、预计57份、4份原专项待建。
- 核查：675组相机坐标逆变换（15×15坐标×3缩放）、225组重定位差值、30组同Y排序/重定位与加载顺序对照、9组引用与过期令牌断言，共939项，0失败。独立数学/小模型，非项目测试；固定基线[CI 46609020961/job 142509135394](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46609020961/job/142509135394)步骤success，未重跑/读详细日志。实际Region、正式权威服务端、真实纹理生命周期、真机/多人/性能及用户场景验收仍未完成；外部数据阻塞未重试。
- 验收：仅Markdown；原21项G任务/依赖、29项T要求及状态不变；17/46、B02 7/8，下一项B02-08。无新增正式选型或需立即确认事项；未改代码、素材、配置、数据、LICENSE。提交由Git历史回溯。

### B02-08 集成与验收规划及B02收口（2026-12-01）

- 状态：DONE（文档规划与本批一致性验收）；输入固定基线 [c26bd53](https://github.com/zhengxia19/Infinite-Valley/tree/c26bd531de748164bba92780234dcff986df3497)，B01-10基线[1055749](https://github.com/zhengxia19/Infinite-Valley/tree/105574916b8e626cea21d819d2f54d56a246dc22)及D05五子契约、ADR014/015、WORLD_RENDERING、D13/D12/D17。原B02八项交付路径核对存在，已完成的文档任务不等于实现。
- 交付：[WORLD_RENDERING第9节](engineering/WORLD_RENDERING.md#9-b02-08-集成与验收实施规划)以既有G3-01–07依赖安排工程、生成、权威状态、统一渲染、验收；细化五步迁移、接口责任、T/ART/PERF证据矩阵、原型与全量内容阶段区分、B03/B04交接及外部研究隔离。没有新增正式任务、技术选型、D编号或新文档；原D05总纲及五子契约不追加全文。
- 收口核查：与B01-10固定Git树76cc849c20611538c263f2b393e121afb05a5741对照，B02-08交付范围合计29份变更Markdown（含新增7份），无删除、无非Markdown变更；B02-01至07与ADR015共8个既有提交，加本次为9个提交。53份现存Markdown，4份原专项待建，预计57份。 原21项G行及29项T行保留，46项B任务仅本次B02-08转DONE，B01/B02共18/46，B02 8/8，B03 0/9。基线[CI 46612048467/job 142519522238](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46612048467/job/142519522238) npm test/build/Chromium/上传步骤success，未本地重跑或读取详细日志，未新增游戏测试结果；证据[OPEN_WORLD_01](validation/OPEN_WORLD_01.md)。历史验证保留，外部快照未获取且未重试，HE-B01/B03 BLOCKED、HE-B04 NOT_RUN、HE-B05待确认、HE-B02延后。正式G3、真机、用户验收仍未完成。
- 结论：B02文档收口通过；无新需立即确认事项，不改源码/素材/配置/数据/LICENSE，不正式替换地图。下一项B03-01全仓素材盘点，不提前生成素材或实施G3。提交由Git历史回溯。
