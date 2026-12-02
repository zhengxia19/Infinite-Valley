# Infinite Valley 文档规划与权威索引 v2.0
2026-12-01 · B01-03 重构。核查基线 [main @ 79b6cab](https://github.com/zhengxia19/Infinite-Valley/tree/79b6cab04a406ca34a45c7582e72c52ef7a0fe0b)。V2.0 产品设计不变；第三轮用户确认的单一共享在线世界替代 v1.1 单机与静态托管约束。原 D01–D28 编号及原计划编写阶段完整保留。本次仅整理索引、职责与阅读依赖，不改变开发任务依赖、设计选型或门禁。

## 1. 使用入口与项目基线
- [AGENTS.md](AGENTS.md)：先读强制开发与确认规则。
- [PROJECT_STATUS.md](docs/PROJECT_STATUS.md)：当前实际状态、证据、缺口及待决策。
- [ROADMAP.md](docs/ROADMAP.md)：游戏开发任务和 G0–G6 阶段门禁。
- [DOCUMENTATION_UPGRADE_PLAN.md](docs/DOCUMENTATION_UPGRADE_PLAN.md)：文档治理5批46项任务、执行与验收；不替代D17。
- 本索引定位相关专项文档；[README.md](README.md) 为项目对外入口。

基线仍以 D01/C01–C26 和 D19 有效用户确认决策为准：唯一正式世界、管理员独占创建/销毁；游客临时角色、可注册原地升级或导出；注册用户名+密码、无需邮箱手机号，跨设备恢复同一世界。人类与AI同规则，Agent API+本地MCP+游戏Skill、自主或授权接管且人类可夺回。Phaser4+TS+Vite、32px方格、48×64人物（ADR013）、两组主视觉、无地下/战斗/死亡；服务器权威、客户端渲染预测寻路、服务器无GPU/模型推理。服务端候选选型待G3验证，旧单机基线废止。

## 2. 文档权威及使用原则

ADR015（2026-12-01用户确认）限定当前为私人研究与测试，完整商业/公开再分发许可审计不作技术前置；D18/D21保留来源及许可事实。当前公开仓库不上传受限第三方研究数据，正式发布前另行核查许可；其余权威、编号、技术及用户验收门禁保持。
文档各自负责一个信息域，不按文件更新时间决定规则优先级。
| 信息域 | 权威来源 | 不得混淆 |
|---|---|---|
| 用户确认、设计范围 | D01及D19已确认的有效决策 | 候选研究、初值、历史失效条款不构成批准 |
| Agent操作规则 | D15，结合D03/D09 | 提交/验收不能覆盖用户明确指示 |
| 游戏总体与专项规则 | D02、D04–08、D24–26按各自职责 | 概览引用专项；客户端交互不重定义权威规则 |
| 美术规格与生产 | D03、D09 | 历史样本与库存不改变现行规格 |
| 现有素材库存 | ASSET_CATALOG.md，结合实际PNG/Manifest | 不把文件存在等同用户批准或运行验收 |
| 技术架构及契约 | D10–12/D14/D16/D27/D28及后续专项 | 设计初值、选型、实现和实测区分 |
| 验收要求 | D13、D03/ART及D09 | 测试证据只证明实际覆盖范围 |
| 当前实现与测试结果 | 固定提交源码/配置、实际测试/CI、用户确认；PROJECT_STATUS.md汇总 | 状态汇总不覆盖原始证据，不把计划当实现 |
| 游戏开发任务 | D17 | 不能与文档治理任务混计 |
| 文档治理任务 | DOCUMENTATION_UPGRADE_PLAN.md | 本索引只定位职责、依赖、阶段 |
| 来源及许可 | D18研究、D21授权、LICENSE | 外部参考不自动授权引入/分发 |
| 版本及用户说明 | D22/D23（G6延后） | 不提前编造发布或实际可玩功能 |

若规则冲突，先核对用户明确确认及有效ADR的替代关系；同一信息域以对应权威专项为准，概览与历史记录需同步或标记过时。已确认核心设计不得自行变更；证据不足标待核实，实质设计冲突须请用户确认。实际代码与批准设计不一致时应登记实现缺陷，不能用现有代码反向修改用户需求。数值/配额/时钟/领地等设计初值需实测，调整按既定决策流程；D07明确正式内容数据为实现后数值真源。后续尚未建立的专项文档只有规划职责，不能当作已生效技术实现。

## 3. 正式设计基线 D01–D28
“原编写阶段”为既有规划；“适用”表示何时需查阅维护，不是改变D17任务顺序。“依据/关联”是阅读依赖或接口关联，双向引用不构成实施门禁；明确保留D24/25/26依赖D01/02、D27依赖D24–26/D10、D28依赖D10/11/24/25。除D22–23外下表文件均存在，但成稿不等于功能/门禁通过。
| ID | 文件 | 原编写阶段 | 适用 | 依据/关联 | 职责与权威边界 | 存续 |
|---|---|---|---|---|---|---|
| D01 | [docs/design/PRODUCT_VISION.md](docs/design/PRODUCT_VISION.md) | G0 | 全阶段 | — | C01–C26、产品定位、范围及非目标；用户已确认需求的权威入口 | 已存在 |
| D02 | [docs/design/GAME_DESIGN.md](docs/design/GAME_DESIGN.md) | G1 | G1–G5 | D01/D03 | 总体体验、核心循环、首收切片与内容阶段；具体规则委托D05–08/D24–26 | 已存在 |
| D03 | [DESIGN.md](DESIGN.md) | G1 | G1–G6 | D01/D19 | 视觉锚点、像素/人物规格、层与遮挡、ART01–05视觉要求；不登记实际批准结果 | 已存在 |
| D04 | [docs/design/UX_AND_CONTROLS.md](docs/design/UX_AND_CONTROLS.md) | G1 | G1–G6 | D02/D03/D24–26 | 入口、HUD、操作、输入与反馈；身份/权限规则引用D24–26 | 已存在 |
| D05 | [docs/design/WORLD_GENERATION.md](docs/design/WORLD_GENERATION.md) | G1 | G1–G6 | D02/D03/D25 | 世界生成总纲及五份权威子契约入口；种子、坐标、区域区块、地貌/村庄、出生与确定性；不定义客户端渲染实现 | 已存在 |
| D06 | [docs/design/GAMEPLAY_SYSTEMS.md](docs/design/GAMEPLAY_SYSTEMS.md) | G1 | G1–G6 | D02/D05/D24/D25；参照D07/D08/D27 | 体力、背包、采集、农业、建造、制作、经济状态转换；具体数值由D07负责 | 已存在 |
| D07 | [docs/design/CONTENT_AND_BALANCE.md](docs/design/CONTENT_AND_BALANCE.md) | G1 | G1–G6 | D06 | 内容数量、ID目录、价格/成本/时间等设计初值与平衡原则；实现后数值真源为受控内容数据 | 已存在 |
| D08 | [docs/design/NPC_AND_ECOLOGY.md](docs/design/NPC_AND_ECOLOGY.md) | G1 | G1–G6 | D05–07 | 商人、动物、野生生态、钓鱼、离屏与归属；遵循D25多人规则 | 已存在 |
| D09 | [docs/art/ASSET_PIPELINE.md](docs/art/ASSET_PIPELINE.md) | G1 | G1–G6 | D03/D04/D15/D21 | 素材生产、B03-03统一技术规格、实时交付、确认门禁与归档；视觉规格D03、实际记录见素材目录及验收 | B03-03 DONE |
| D10 | [docs/engineering/ARCHITECTURE.md](docs/engineering/ARCHITECTURE.md) | G2 | G2–G6 | D05/D24–26 | 候选技术、模块职责、权威调度、AOI及同步架构；不替代协议/数据库细节 | 已存在 |
| D11 | [docs/engineering/DATA_AND_SAVE.md](docs/engineering/DATA_AND_SAVE.md) | G2 | G2–G6 | D10/D24/D25/D28 | 持久化数据模型、事务、迁移、游客清理、导出、备份恢复 | 已存在 |
| D12 | [docs/engineering/PERFORMANCE.md](docs/engineering/PERFORMANCE.md) | G2 | G2–G6 | D05/D10/D25/D27 | 客户端和服务端性能预算、容量目标及测量口径；实际数据见验证记录 | 已存在 |
| D13 | [docs/engineering/TEST_AND_ACCEPTANCE.md](docs/engineering/TEST_AND_ACCEPTANCE.md) | G2 | G2–G6 | D01–12/D24–28 | T01–T29验收要求、测试边界与发布门禁；运行结果另存证据 | 已存在 |
| D14 | [docs/engineering/DEPLOYMENT.md](docs/engineering/DEPLOYMENT.md) | G2 | G2–G6 | D10/D11/D12/D13/D28 | 部署拓扑、配置、运行安全、恢复与发布操作；不代表已部署 | 已存在 |
| D15 | [AGENTS.md](AGENTS.md) | G2 | 全阶段 | D01/D19/D03/D09 | Agent强制开发、用户确认、提交及安全边界；先读本文件 | 已存在 |
| D16 | [docs/engineering/DEVELOPMENT_GUIDE.md](docs/engineering/DEVELOPMENT_GUIDE.md) | G2 | G2–G6 | D10/D13/D14/D27 | 开发环境、模块布局、脚本、质量与可复现性；实际命令以package.json/CI为准 | 已存在 |
| D17 | [docs/ROADMAP.md](docs/ROADMAP.md) | G0/G2 | 全阶段 | D01/D02/D13；参照状态 | 游戏开发任务、阶段依赖、交付与门禁；文档治理专项任务归独立台账 | 已存在 |
| D18 | [docs/REFERENCES.md](docs/REFERENCES.md) | G0 | 全阶段 | D01/D21 | 外部研究、技术/视觉参考及来源；参考不等同许可或引入批准 | 已存在 |
| D19 | [docs/decisions/README.md](docs/decisions/README.md) | G0 | 全阶段 | D01及用户确认记录 | ADR索引、有效状态、替代关系及历史决策定位；候选决策不等同已确认 | 已存在 |
| D20 | [README.md](README.md) | G0 | 全阶段 | D01/D16/项目状态 | 对外项目说明、快速启动与文档导航；不重复定义设计或任务状态 | 已存在 |
| D21 | [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) | G2 | 全阶段 | LICENSE/D18/实际依赖与资产来源 | 第三方来源、授权、义务及审计状态；MIT仅按实际适用范围 | 已存在 |
| D22 | `CHANGELOG.md` | G6 | G6及发布后 | 实际发布提交/D13/D17 | 发布版本变更与已知限制；仅根据真实发布记录编写 | G6延后/未建 |
| D23 | `docs/PLAYER_GUIDE.md` | G6 | G6及发布后 | D04/D24–26及实际可用功能 | 实际玩家操作及使用说明；不提前编造未实现功能 | G6延后/未建 |
| D24 | [docs/design/PLAYER_IDENTITY.md](docs/design/PLAYER_IDENTITY.md) | G1 | G1–G6 | D01/D02 | 账号、游客、注册升级、恢复、会话、身份及认证生命周期 | 已存在 |
| D25 | [docs/design/MULTIPLAYER_WORLD.md](docs/design/MULTIPLAYER_WORLD.md) | G1 | G1–G6 | D01/D02/D24 | 唯一世界、共享时钟、领地、所有权、协作与公平；多人玩法权威规则 | 已存在 |
| D26 | [docs/design/AGENT_GAMEPLAY.md](docs/design/AGENT_GAMEPLAY.md) | G1 | G1–G6 | D01/D02/D24/D25；参照D27 | 外部AI自主/接管模式、权限、控制权与可玩性要求；协议细节归D27 | 已存在 |
| D27 | [docs/engineering/AGENT_API.md](docs/engineering/AGENT_API.md) | G2 | G2–G6 | D24–26/D10 | 同一权威命令接口、Agent SDK、MCP、Skill及配对授权；公共消息契约后续由协议专项维护 | 已存在 |
| D28 | [docs/engineering/WORLD_ADMINISTRATION.md](docs/engineering/WORLD_ADMINISTRATION.md) | G2 | G2–G6 | D10/D11/D24/D25 | 管理员专属世界生命周期、CLI计划、epoch、管理操作及审计 | 已存在 |
D01–21、D24–28合计26份正式设计基线，D22–23不计入本轮治理预计57份；仍按真实发布实现编写。

## 4. 治理、专项与验证文档（现存18份）
| 文件 | 适用阶段/批次 | 依据/关联 | 职责与权威边界 | 类型/状态 |
|---|---|---|---|---|
| `DOCUMENTATION_PLAN.md`（本文件） | 治理/全阶段 | D01/D15/D19/D17 | 文档职责、权威、依赖、适用阶段、存续状态的唯一索引 | 现行索引 |
| [docs/PROJECT_STATUS.md](docs/PROJECT_STATUS.md) | B01/全阶段 | 固定Git/CI证据、D17、治理台账 | 当前开发状态及缺口的证据汇总；不改需求或阶段依赖 | 现行汇总 |
| [docs/DOCUMENTATION_UPGRADE_PLAN.md](docs/DOCUMENTATION_UPGRADE_PLAN.md) | B01–B05 | D15/D17/项目状态 | 46项文档治理任务、范围、验收及执行记录的唯一台账 | 现行台账 |
| [docs/art/ASSET_CATALOG.md](docs/art/ASSET_CATALOG.md) | G1–G6/B03 | D03/D09/资产文件与清单 | 实际资产库存、版本、位置、来源；B03-01已盘点，历史批准记录保留，后续独立验收台账承接 | B03-01 DONE |
| [docs/art/ASSET_REQUIREMENTS.md](docs/art/ASSET_REQUIREMENTS.md) | B03/G1–G5 | D03/D05–08/D09/D04、C19 | A01–A14逐对象/方向/动作/季节/状态需求、库存映射；生产批次后续完善 | B03-02 DONE |
| [docs/art/ASSET_SELECTION.md](docs/art/ASSET_SELECTION.md) | G1–G3/B03 | D03/D09/D18/D21 | 历史素材选型、候选来源及筛选理由；不覆盖自主生成路线及当前规格 | 历史研究/待修 |
| [docs/art/ASSET_TOOLCHAIN.md](docs/art/ASSET_TOOLCHAIN.md) | G1–G5/B03 | D03/D09/D15 | 工具链、成本约束、试产与环境可用性证据；不得推定历史工具能力仍有效 | 现存待同步 |
| [docs/art/CHARACTER_SAMPLE_V2.md](docs/art/CHARACTER_SAMPLE_V2.md) | G3/B03 | D03/D09/ADR013 | V2男女样本技术规格、校验、用户确认及剩余引擎工作 | 样本证据 |
| [docs/art/CHARACTER_SAMPLE_VALIDATION.md](docs/art/CHARACTER_SAMPLE_VALIDATION.md) | G3/B03 | D03/D09 | 早期A06-S01男角色样本试验与限制；不覆盖V2批准及当前尺寸 | 历史证据 |
| [docs/art/ENVIRONMENT_PLACEMENT.md](docs/art/ENVIRONMENT_PLACEMENT.md) | G3–G5/B02/B03 | D03/D05/D09、资产清单 | 环境组合、入口/桥梁/拼接/遮挡的技术约束与分批验证证据；历史段与现况分离 | 现存待同步 |
| [docs/validation/OPEN_WORLD_01.md](docs/validation/OPEN_WORLD_01.md) | G3/B01/B02 | D05/D10/D13/实际源码CI | 地表与探索原型实际验证记录；不替代D13正式验收标准 | 历史验证/待同步 |
| [docs/decisions/ADR-014-HEXAGONAL_EARTH.md](docs/decisions/ADR-014-HEXAGONAL_EARTH.md) | B02-01/G2–G3 | D05/D18/D19/D21、已确认研究范围 | 地图宏观数据研究决策、实际访问与许可核查、适配及待确认项 | 研究已确认；B02-02数据契约已建立，原加工栅格受阻、原始研究样本已获取，正式适配/采用未完成，分发许可审计延后 |
| [docs/design/WORLD_GEOGRAPHY.md](docs/design/WORLD_GEOGRAPHY.md) | B02-02/G3 | D05 | 宏观数据来源、坐标、快照与缓存 | D05权威子契约；设计完成，实测待G3 |
| [docs/design/WORLD_GENERATION_CORE.md](docs/design/WORLD_GENERATION_CORE.md) | B02-03/G3 | D05 | 生成身份、确定性、区块生命周期与恢复 | D05权威子契约；设计完成，实测待G3 |
| [docs/design/WORLD_TERRAIN.md](docs/design/WORLD_TERRAIN.md) | B02-04/G3 | D05 | 自然地形、区域水系、湖岸及连续衔接 | D05权威子契约；设计完成，实测待G3 |
| [docs/design/WORLD_SETTLEMENTS.md](docs/design/WORLD_SETTLEMENTS.md) | B02-05/G3 | D05/D06/D07/D08/D25 | 村庄、道路端口、建筑、桥水车、出生与公共通行 | D05权威子契约；设计完成，实测待G3 |
| [docs/design/WORLD_MATERIALS.md](docs/design/WORLD_MATERIALS.md) | B02-06/G3 | D05/D03/D09、实际批准源 | 地形语义、批准纹理映射、自动拼接、道路地基与缺失处理 | D05权威子契约；设计完成，正式集成待G3 |
| [docs/engineering/WORLD_RENDERING.md](docs/engineering/WORLD_RENDERING.md) | B02-07/G2–G5 | D03/D05/D10/D09/D12、环境组合 | 统一渲染管线、相机/层/锚点/遮挡、跨区实体、资源生命周期及集成验收规划 | 权威工程专项；设计完成，正式实现待G3 |

既有素材目录内的批准历史与技术记录继续有效，B03将在不丢失原证据的情况下分离需求、库存和验收职责。B01-06已完成过时状态清理，B03-08仍需专项历史文档修正，不能据此宣称这些文档均已最新。

## 5. 素材/工具附属说明（现存10份）
以下属于局部复现、归档或历史证据，主要适用于G3–G5及B03核查（地图组合亦用于B02），不定义全局规格、用户权限或正式验收门禁。各文件对应真实目录/批次；依赖相关上位规范及实际文件，更新时保留历史事实。
| 文件 | 依据/关联 | 职责 |
|---|---|---|
| [assets/candidates/character_v2/README.md](assets/candidates/character_v2/README.md) | D03/D09、人物V2 | 候选迁移、批准范围与来源位置 |
| [assets/candidates/environment_v1/README.md](assets/candidates/environment_v1/README.md) | D03/D09、素材目录 | V1候选裁切与离线合成、缺陷 |
| [assets/derived/environment_layers_v1/README.md](assets/derived/environment_layers_v1/README.md) | D03/D09、环境组合 | 派生遮挡图层、可见像素重组及隐藏面限制 |
| [assets/source/characters/farming_actions_v1/README.md](assets/source/characters/farming_actions_v1/README.md) | D03/D09、人物V2 | 农事动作批准原稿、裁切和后续事项 |
| [assets/source/environment/README.md](assets/source/environment/README.md) | D09、素材目录 | V3水体岩石确认与环境来源说明 |
| [assets/source/environment/environment_v4/README.md](assets/source/environment/environment_v4/README.md) | D09、环境组合 | V4素材批准、草地裁切及组合缺陷 |
| [assets/source/environment/masters_v1/README.md](assets/source/environment/masters_v1/README.md) | D03/D09、素材目录 | 早期母版批准范围、生成ID及归档 |
| [tools/art/placement_v1/README.md](tools/art/placement_v1/README.md) | D05/D09、环境组合 | V1离线组合复现、几何检查与限制 |
| [tools/art/placement_v2/README.md](tools/art/placement_v2/README.md) | D05/D09、环境组合 | V2区域离线组合、桥路与地形诊断 |
| [tools/art/placement_v3/README.md](tools/art/placement_v3/README.md) | D05/D09、环境组合 | V3独立遮挡、自动拼接及复现 |

## 6. 尚待新增专项文档（3份）
以下均未创建，路径用代码形式展示而非失效链接。PROJECT_STATUS.md、ADR-014、WORLD_RENDERING.md、ASSET_REQUIREMENTS.md已分别于B01-02、B02-01、B02-07、B03-02创建，计入第4节；与下列3份合计为既定7份计划新增专项。保持原D编号，不另行分配未经必要的D编号。
| 计划路径 | 创建任务/适用阶段 | 依据/关联 | 预定职责（待实现） |
|---|---|---|---|
| `docs/art/ASSET_ACCEPTANCE.md` | B03/G3–G6 | D03/D09/D13、素材目录、实际用户/测试证据 | 逐资产版本、确认范围、归档、集成、技术验收及缺陷记录 |
| `docs/engineering/PROTOCOL_SPEC.md` | B04/G2–G6 | D10/D24–28/D11 | 公共网络消息、版本、错误、幂等、快照/增量与重连契约；D27保留AI包装及授权职责 |
| `docs/engineering/CONTENT_SCHEMA.md` | B04/G2–G6 | D06–08/D11、C19 | 内容数据结构、引用约束、校验及版本；数值设计归D07，实际数值归正式数据 |
B02地图ADR只能记录已核实的研究范围、结果及决策状态，不能把Hexagonal Earth正式替换视为获批。公共协议与内容Schema细化后，D27/D07仍分别保留AI接入和内容设计职责。尚未生成的机器可执行契约随相关功能实现，不提前宣称通过。

## 7. 按任务选读与维护关系
| 工作 | 至少阅读 | 同步更新（按真实变化） |
|---|---|---|
| 任何任务 | D15、本索引、项目状态、D17、治理台账 | 实际对应专项、状态/任务与证据 |
| 需求、玩法、内容 | D01/D02、D04–08、D24–26 | 权威设计、相应D13验收、D17；核心变更先用户确认与ADR |
| 地图与渲染 | D03/D05/D09/D10/D12/D13、环境组合；[地图ADR014](docs/decisions/ADR-014-HEXAGONAL_EARTH.md)及[世界渲染契约](docs/engineering/WORLD_RENDERING.md) | D05总纲及按需读取的五份子契约、渲染契约、验证记录、状态及任务 |
| 美术生产 | D03/D09/D15/D21、素材目录、相关样本/工具；后续需求及验收台账 | 确认前仅本地；批准后归档实际素材、证据、验收及来源，状态/任务同步 |
| 服务端、多人、持久化 | D10/D11/D12/D13/D14/D16/D24/D25/D28；后续协议/内容Schema | 相关契约、测试与验证、状态/任务 |
| AI接入 | D24–27/D10/D13；后续公共协议 | D27与公共协议、测试/权限证据、状态及任务 |
| 部署/发布 | D13/D14/D16/D21/D28/D17；实际发布时D22/D23 | 测试及许可证据、部署与用户说明、状态 |
| 文档治理 | D15、本索引、项目状态、治理台账及本批专项 | 同一提交更新治理台账及相关状态；按批回读 |
G3仍需先验证唯一世界、多人/AI同步、游客转换、并发冲突、权限、控制权、持久化与真实两场景；不得先堆全量内容。D03/D09正式样片用户验收、G3技术门禁及G6真机/负载/恢复/授权均未完成。性能/容量目标不是实测结果。

## 8. 存续统计及质量规则
现行信息单一权威：设计规则归对应D/子契约、实施任务归D17、文档任务归治理台账、实际证据归验证记录及固定Git/CI、库存归素材目录和实际清单、状态仅摘要及链接。变更时更新权威原文及必要状态链接；不把完整实验或历史日志重复追加至现行文档。历史以固定commit链接保留，不新增治理批次；B05仍负责最终追溯及自动检查。
截至2026-12-02核查基线：54份现存Markdown（26份正式设计基线、18份治理/专项/验证含D05五份子契约及世界渲染、10份附属），3份尚待新增专项，治理完成预计57份。D22/D23两份G6延期文档不计入。原计划52份，B02-05/06按用户处理D05膨胀指示增五份子契约；B02-07为原计划专项，不增加D编号、治理任务或游戏范围。历史初始44份，加治理台账1份、PROJECT_STATUS.md、ADR014、WORLD_RENDERING.md、ASSET_REQUIREMENTS.md各1份、D05子契约5份。LICENSE、JSON、Manifest、PNG、ZIP、HTML、脚本及实际测试报告不计入Markdown文档数。
用户确认优先；文件名英文、正文中文；稳定任务/测试/需求/决策编号，实际运行证据为完成依据。禁止复制未经授权参考图片，原始两组主参考图未完整归档，建筑不得使用此前独立参考。已批准素材不可擅自替换，未确认素材不可提交（含候选）；新素材实际Phaser完整交互场景验收。截图只可作为内部证据。每次修改提交并回读。后续新增/迁移/删除文档须同步本索引、任务台账和状态；B05进一步完成全仓追溯与最终一致性验收。B01-10及B02-08已完成前两批文档一致性收口；B03–B05继续素材、技术契约及全仓最终审查。
