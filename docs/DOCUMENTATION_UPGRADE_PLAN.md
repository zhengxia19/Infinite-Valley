# Infinite Valley 文档完善实施计划
2026-12-01 · 用户已批准实施方向及任务清单。初始审查基线：main @ `6900d728667d94e0cde17b789fa43c05c842888e`。本文件为文档治理专项任务台账，不替代 D17 游戏开发路线图，不代表任何游戏功能已完成。

## 1. 目标与边界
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
- 确定性世界生成、按区块加载。Hexagonal Earth 仅作为宏观地貌验证性集成方案，不视为正式地图替换批准；数据来源、许可及历史阻塞须核实。
- Node.js、Colyseus、SQLite 等候选服务端技术保持原选型状态，未实测不得宣称锁定。
- 已确认素材不得擅自替换或重生成；新素材必须用项目 Phaser 体系实际渲染为完整可操作场景供用户确认；未经用户明确确认，不得提交新素材（包括候选、测试素材）。历史批准状态保留，不扩大为技术验收。
- 文件名英文、正文中文；保留 MIT LICENSE；每批修改完整提交并回读验证；需要决策时与用户确认。
- 本轮仅文档治理及技术契约细化：不生成/修改素材，不修改游戏源码、地图算法、Manifest/Atlas/校验报告，不安装依赖，不实施服务端、不部署正式世界，不擅自调整玩法及数值。机器可执行契约随对应功能实现；不得为凑齐文档虚构结果。

## 2. 批次总览
| 批次 | 任务数量 | 前置 | 优先级 | 状态 |
|---|---:|---|---|---|
| B01 状态同步与规范治理 | 10 | 无 | P0 | TODO |
| B02 地图与世界渲染设计 | 8 | B01 | P0 | TODO |
| B03 美术需求与验收体系 | 9 | B01/B02 | P0 | TODO |
| B04 游戏功能与技术契约 | 12 | B01–B03 | P1 | TODO |
| B05 文档质量与追溯机制 | 7 | B01–B04 | P1 | TODO |
合计 46 项任务，初始审查对象为原基线的 44 份 Markdown 文档（26 份正式设计基线、1 份文档规划索引、6 份美术专项、1 份独立验证、10 份附属说明）；计划另增 7 份专项文档。本计划文件自身额外计 1 份，若范围不变，最终合计 52 份 Markdown（不含未来 G6 文档、LICENSE、JSON、源码）。既有 D01–D28 编号保持稳定。本次仅保存计划，46 项尚未开始。

## 3. B01：文档状态同步与规范治理（P0）
目标：建立唯一可信当前状态，消除失效描述，统一开发、提交及验收规则。
| ID | 状态 | 任务 | 工作及交付 |
|---|---|---|---|
| B01-01 | TODO | 重新核查基线 | 最新 commit、目录、源码、依赖、测试、素材、CI；记录证据 |
| B01-02 | TODO | 建立项目状态 | 完成、部分完成、待办、受阻、待确认；可追溯 |
| B01-03 | TODO | 重构文档索引 | 职责、权威范围、依赖、适用阶段 |
| B01-04 | TODO | 修正路线图 | 保留 G0–G6，更新真实进度、依赖和剩余项 |
| B01-05 | TODO | 修正项目入口 | README 真实状态、启动方法、两种预览入口、限制 |
| B01-06 | TODO | 清理过时内容 | 无源码、无构建、未安装依赖、未归档等失效描述 |
| B01-07 | TODO | 强化 Agent 规范 | 用户确认、素材提交、范围、测试、回读强制规则 |
| B01-08 | TODO | 同步测试状态 | 通过、部分、未执行、失败、用户待验收分别记录 |
| B01-09 | TODO | 同步许可及来源 | 实际依赖、代码、AI 素材、许可证据；缺证标记待审计 |
| B01-10 | TODO | 一致性验收 | 状态、路线图、规范与实现交叉检查 |
文档：新增 docs/PROJECT_STATUS.md；更新 README.md、DOCUMENTATION_PLAN.md、AGENTS.md、docs/ROADMAP.md、docs/engineering/DEVELOPMENT_GUIDE.md、DEPLOYMENT.md、TEST_AND_ACCEPTANCE.md、docs/validation/OPEN_WORLD_01.md、THIRD_PARTY_NOTICES.md、docs/decisions/README.md。
验收：以 commit、实际代码、测试、用户确认作为状态证据；区分历史和现行规则。CI 成功不等于正式游戏验收。不修改源码或新增功能。
建议提交：`docs: synchronize project status and repository governance`。

## 4. B02：地图与世界渲染设计完善（P0）
目标：宏观地理约束 → 确定性世界生成 → 512×512 Tile Region / 32×32 Tile Chunk → 实体及素材映射 → Phaser 4 实时渲染。消除程序化地图与美术验收场景之间的断层。
| ID | 状态 | 任务 | 工作及交付 |
|---|---|---|---|
| B02-01 | TODO | 地图决策归档 | Hexagonal Earth 已确认研究范围、实际结果及阻塞；建立 ADR |
| B02-02 | TODO | 宏观地理数据契约 | 数据来源、坐标映射、尺度、许可、缓存、失败处理 |
| B02-03 | TODO | 世界生成契约 | Seed、版本、坐标、确定性、Region/Chunk 生命周期 |
| B02-04 | TODO | 自然地形 | 山地、森林、草地、水系、岸线、跨区域衔接 |
| B02-05 | TODO | 村庄与道路 | 建筑选址、道路连接、桥梁、水车、出生点可达性 |
| B02-06 | TODO | 地形与素材映射 | 地形分类、自动拼接、纹理变体、缺失处理 |
| B02-07 | TODO | 世界渲染契约 | 相机、层、锚点、碰撞、遮挡、跨区块实体及资源生命周期 |
| B02-08 | TODO | 集成与验收规划 | 两种预览向统一渲染演进的任务、接口、测试 |
文档：新增 docs/decisions/ADR-014-HEXAGONAL_EARTH.md、docs/engineering/WORLD_RENDERING.md；更新 docs/design/WORLD_GENERATION.md、docs/engineering/ARCHITECTURE.md、PERFORMANCE.md、TEST_AND_ACCEPTANCE.md、docs/art/ENVIRONMENT_PLACEMENT.md、docs/REFERENCES.md、DESIGN.md、docs/ROADMAP.md、docs/decisions/README.md、docs/validation/OPEN_WORLD_01.md。
验收：核实宏观数据是否可用、授权及历史 DNS/源码访问阻塞，不把待验证描述为成功。保留方格、Seed 及存档兼容约束。正式地图替换必须另行实测并获用户确认。本批不修改地图算法。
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
| docs/design/WORLD_GENERATION.md | 重点完善 | 2 |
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

LICENSE 保持原样；CHANGELOG.md、docs/PLAYER_GUIDE.md 延后 G6。矩阵共51份（44既有+7计划新增）；本文件为额外的实施台账。

## 9. 权威文档关系（目标）
| 信息 | 权威文档 |
|---|---|
| 用户确认范围 | PRODUCT_VISION.md |
| 总体设计 | GAME_DESIGN.md |
| 玩法 | GAMEPLAY_SYSTEMS.md 及对应专项 |
| 世界生成 | WORLD_GENERATION.md |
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
- 下一任务：B01-01。实质性设计变更或证据不足需用户决策时单独列明。
