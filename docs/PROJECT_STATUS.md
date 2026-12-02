# Infinite Valley 项目当前状态
更新日期：2026-12-02。核查基线：[main @ ed5e8fc](https://github.com/zhengxia19/Infinite-Valley/tree/ed5e8fc936a13e0e1da90cb472ca33c6a5d9ff56)；本次提交由Git历史追溯。设计 V2.0；客户端原型 0.0.1，非正式发布。历史完整状态及实验记录见[固定版本](https://github.com/zhengxia19/Infinite-Valley/blob/747ea902702a8ea1238b1f89a8b17047f92cf615/docs/PROJECT_STATUS.md)。

## 1. 当前结论与使用方法
**当前处于 G3 技术原型实施阶段，尚未通过 G3 门禁；正式共享世界尚未实现或部署。** 已有确定性地表原型、可运行 Phaser 探索预览、隔离的真实素材验收预览与成功 CI；不是完整可玩游戏。当前优先开展文档治理 B01–B05，保留原 G0–G6 任务依赖与产品范围。

本文件是当前项目状态的汇总入口，不替代用户确认的设计、路线图、专项契约或原始测试证据。先阅读 [AGENTS.md](../AGENTS.md)、[文档规划](../DOCUMENTATION_PLAN.md)、本文件、[路线图](ROADMAP.md)、[文档治理台账](DOCUMENTATION_UPGRADE_PLAN.md)，再按任务阅读专项规范。旧文档中的历史描述与现况冲突时，依据固定提交的代码、实际证据和用户已确认规则核实；不得以状态汇总覆盖设计决策。状态不明则标为待核实，不猜测。

状态含义：DONE=本项限定范围已完成、有证据；PARTIAL=部分实现/验证但未达完整验收；TODO=尚待实施；IN_PROGRESS=实施中；BLOCKED=有明确阻塞；NEEDS_CONFIRMATION=需要用户明确决策/验收；DEFERRED=按计划延后；SUPERSEDED=已有有效替代。设计成稿、视觉确认、技术实现、自动测试和正式验收必须分别判断。

**项目用途（ADR015）**：用户确认私人研究及测试，商业/再分发许可完整审计延后，不阻塞技术研究；仓库API显示当前为public，受限研究数据本地隔离。技术、素材确认与Git提交回读门禁保持。

## 2. 已确认设计边界
以 [D01/C01–C26](design/PRODUCT_VISION.md)、[ADR 索引](decisions/README.md)、[视觉规范](../DESIGN.md)、[D09](art/ASSET_PIPELINE.md) 和 AGENTS 为依据：
- 唯一正式共享在线世界，由管理员创建/销毁；游客退出销毁个人临时资产，注册保留进度、跨设备恢复；人类与 AI 同权限、同规则，服务器权威、无模型推理。
- Phaser 4 + TypeScript + Vite；32×32px 正方形地块、48×64px 人物，维持两组主视觉与 C26 建筑要求；不引入第二引擎、地下、战斗、死亡。
- 保留确定性生成与区块加载；Node.js + Colyseus + SQLite 等服务端候选技术需 G3 验证锁定；地图外部数据研究不等同正式替换批准。Hexagonal Earth宏观数据研究方向已确认，[ADR-014](decisions/ADR-014-HEXAGONAL_EARTH.md)已归档；实际集成受阻，正式采用未批准。
- 已批准素材保持原确认范围；新素材须以实际 Phaser 完整可操作场景交付，经用户明确确认方可提交，包括候选素材，不以静态截图替代。未通过技术验收不自动撤销历史视觉批准。
- 文件名英文、正文中文；每次修改提交并回读；核心设计变更需用户确认。正式游戏 G3–G6 门禁不因文档治理完成而放宽。

## 3. 实际开发阶段
| 阶段/任务 | 状态 | 已有结果与未完成条件 |
|---|---|---|
| G0–G2 | 设计成稿；验证待完成 | 26份正式设计基线已存在；一致性、细化契约和状态更新进行中 |
| G3-01 | PARTIAL | 浏览器工程、CI、类型检查、构建成功；无 lockfile、正式服务端、WSS、SQLite 验证 |
| G3-02 | PARTIAL | 基础地表确定性生成、区块缓存；无唯一世界CLI、完整跨区域水系道路、出生点 BFS、客户端/服务端黄金hash |
| G3-03 | TODO | 无权威多人同步、AOI、并发资源争用、网络重连 |
| G3-04 | TODO | 无游客/注册、控制权、持久事务、ACL、备份恢复 |
| G3-05 | PARTIAL | 隔离村庄/自然场景真实素材渲染与交互回归；无正式地图统一、完整资产覆盖、真机与两场景正式用户验收 |
| G3-06 | TODO | 无正式 Agent SDK、本地 MCP、Skill 与授权接管实现 |
| G3-07 | TODO | 无20在线负载、长途内存、多人同步及重启恢复验收 |
| G4 | TODO | 未形成探索→采集→制作→住所→种植→收获→注册重连的共享世界可玩闭环 |
| G5 | TODO | 未实现完整 C19 内容及 T01–T29 全量验收 |
| G6 | DEFERRED | 发布、容量、真机、授权及灾备验收依赖前置；CHANGELOG 与 PLAYER_GUIDE 延后 |
此表是证据摘要。B01-04已重构 [D17路线图](ROADMAP.md)，完整保留21项原任务、前置依赖及原交付/验收，并登记逐项剩余工作与G3–G6门禁。G0–G2仅设计成稿DONE；G3三项PARTIAL、四项TODO，G4/G5待办，G6延期。不改变G3现行依赖或增加正式世界。

## 4. 当前源码与工程
| 模块 | 状态 | 证据与范围 |
|---|---|---|
| 确定性地表生成 | PARTIAL | [generator.ts](../src/world/generator.ts)：prototype-0.1、32×32 Tile Chunk、512×512 Tile Region 常量、负坐标、NFC Seed、多尺度噪声、资源稳定 ID、邻域mask及25区块缓存 |
| 探索预览 | PARTIAL | [main.ts](../src/client/main.ts)：占位图形、3×3绘制/5×5缓存、坐标重定位、基础移动/碰撞、键盘触屏输入；非正式世界 |
| 素材验收预览 | PARTIAL | [asset-review.ts](../src/client/asset-review.ts)：实际图集与人物、村庄/自然场景、季节、缩放、门、遮挡；隔离测试布局 |
| 地形与组合 | PARTIAL | [asset-review-core.mjs](../src/world/asset-review-core.mjs)、[terrain-stitch.mjs](../src/world/terrain-stitch.mjs)：实际纹理拼接、分层及局部几何测试；未与正式生成器统一 |
| 工程构建 | DONE（原型CI范围） | [package.json](../package.json)、[CI工作流](../.github/workflows/world-prototype.yml)：npm test、typecheck、Vite构建、资产预处理、浏览器测试 |
| 依赖复现 | PARTIAL | Node >=22.12.0、Phaser 4.2.1、TS 5.9.3、Vite ^8.0.8（CI解析8.4.0）、临时安装Playwright 1.56.1；无 lockfile，npm install 而非 npm ci，Actions v4旧运行时警告 |
| 正式服务端及玩法 | TODO | 仓库无 src/server、src/simulation、src/protocol、src/content、src/agent、skills/infinite-valley 实现；未实现权威存档、多人、身份、完整玩法或管理CLI |
| 正式部署 | TODO | 无正式部署已完成证据；当前本地预览，不宣称公网可用 |

本地原型（具备 Node/npm 联网环境）：在仓库根执行 `npm install`、`npm test`、`npm run dev`；终端显示本地地址（默认 127.0.0.1:5173）。根路径为占位探索，`/?review=1` 为实际素材验收预览；两种入口共用Phaser，127.0.0.1仅本机直接访问，详细操作见 [README.md](../README.md)；predev/prebuild 自动构建资产。WASD/方向键/触屏方向按钮等操作按场景提供。构建命令 `npm run build`。本状态文档不提供已部署公网预览，也不请求用户以截图验收。

## 5. 实际测试与性能
B01-10固定回归快照：[46582742016](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46582742016)，[job 142421082110 原始日志](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46582742016/job/142421082110)，对应 92403eb，2026-12-01 UTC。已读取步骤及日志，以下为实测而非预期：
| 检查 | 结果 | 限制 |
|---|---|---|
| Node原生自动测试 | 12通过/0失败（world 4、asset-review 8） | 基础生成及隔离素材逻辑，不是全部T01–29 |
| 依赖安装、类型检查、Vite构建 | 通过；Vite 8.4.0 | 依赖未完全锁定 |
| 资产构建 | 163源组件、199运行组件、18配准对象、2页图集、48地形区块、清理20孤立像素 | 隔离预览范围 |
| Chromium交互 | 跨桥 x=922.0156、树冠遮挡数1、离开清零断言成功、errors=[] | headless、非真机；未验证所有资产状态 |
| 浏览器性能 | 29.8701 FPS；p95帧间隔50ms | 约2秒采样，不可用于正式容量或设备验收 |
| 报告归档 | CI上传成功 | 未下载本轮截图，不作视觉批准 |
历次CI和性能原始记录见[历史状态](https://github.com/zhengxia19/Infinite-Valley/blob/747ea902702a8ea1238b1f89a8b17047f92cf615/docs/PROJECT_STATUS.md#5-实际测试与性能)、[OPEN_WORLD_01](validation/OPEN_WORLD_01.md)及[D13验收矩阵](engineering/TEST_AND_ACCEPTANCE.md)。正式T01–29：0 PASS、9 PARTIAL、19 NOT_RUN、0 FAIL（无正式失败证据）、1 NEEDS_CONFIRMATION（T14前置未齐）。ART/PERF未完整通过；短时headless FPS及1000区块缓存条目上限不等于真机、长途内存或容量实测。
上述为既有固定CI证据，本次文档收口未重跑测试；不自动改变验收状态。

## 6. 素材与美术状态
证据：[素材目录](art/ASSET_CATALOG.md)、[环境组合实施记录](art/ENVIRONMENT_PLACEMENT.md)、[人物V2](art/CHARACTER_SAMPLE_V2.md)、[母版清单](../assets/source/environment/approved_components_v1/masters_manifest.json)、[B01-01基线核查](DOCUMENTATION_UPGRADE_PLAN.md#b01-01-基线核查证据2026-12-01)。视觉批准以既有用户记录为准，不扩展确认范围。
| 类别 | 用户视觉确认/归档 | 实现与余项 |
|---|---|---|
| 五组环境母版（地表、分层建筑、桥栏、四季树、围栏道具） | 已确认重制树木版本及其余四组；五张PNG已归档 | 163裁切组件已归档；199运行组件及隔离Phaser场景实测；配准隐藏面、全部状态覆盖、正式集成及用户正式场景验收未完成 |
| V3水体、岩石及V4环境 | 历史已批准资产保留 | 水体使用原批准素材；动画、真实地图拼接及其余技术精修待完成 |
| V2男女角色 | 历史视觉确认、图集已归档 | 验收预览使用实际角色；正式集成、完整动作、真正换装及真机待完成 |
| 农事动作 | 原稿历史批准、裁切候选及校验文件存在 | 64×80扩展画布技术候选，不改48×64显示规格；独立动作层和实际引擎验收待完成 |
| NPC、作物、动物、室内家具、图标、特效、UI、音频 | 部分概念或需求已有；未形成完整正式资产集 | 按B03逐ID核查缺口；未经确认的作物候选曾被撤销，不视为批准资产 |
B03-01已完成[全仓素材盘点](art/ASSET_CATALOG.md#b03-01-全仓素材盘点2026-12-02)：160独立PNG（含候选/诊断），163唯一源组件ZIP与批准HTML逐字节及CRC一致，135次清单核对、四atlas帧引用均无异常；运行引用与历史批准分开。未重新构建、未逐张独立PNG像素/大母版SHA-256复验。[B03-02需求清单](art/ASSET_REQUIREMENTS.md)已建立，[B03-03技术规格](art/ASSET_PIPELINE.md#技术规格统一b03-03)已统一；实际生产批次、批准及正式验收仍待B03-04至09。
当前无正式场景用户验收入口已部署的证据。历史Canvas诊断确认有效，但不能当作后续 Phaser 正式门禁已通过。新素材批量生产受既定 G3/D09 门禁约束。

## 7. 当前文档状态
54份Markdown、275个Git文件（本次不新增文档），26份正式D编号文档；3份专项待建，D22/D23按G6延期。权威索引见[DOCUMENTATION_PLAN](../DOCUMENTATION_PLAN.md)。文档治理21/46：B01 10/10、B02 8/8、B03 3/9、B04 0/12、B05 0/7；唯一任务状态见[治理台账](DOCUMENTATION_UPGRADE_PLAN.md)。B01/B02仅限定文档交付完成，实际G3未通过。历次B01/B02证据见[固定历史台账](https://github.com/zhengxia19/Infinite-Valley/blob/747ea902702a8ea1238b1f89a8b17047f92cf615/docs/DOCUMENTATION_UPGRADE_PLAN.md#12-执行记录)及[验证记录](validation/OPEN_WORLD_01.md)；不在现行状态重复实验数据。

## 8. 缺口、阻塞及待确认
优先级沿用既有治理任务；下表为状态跟踪，不是新增功能或变更授权。
| ID | 状态 | 事项及影响 | 后续责任任务/解除条件 |
|---|---|---|---|
| S-01 | PARTIAL | B01现况与治理基线已一致；专项契约和全仓长期一致性未完成 | B01-10完成本批验收；B02–B05继续专项、追溯及最终审查 |
| S-02 | PARTIAL | 缺lockfile、依赖漂移、Actions运行时警告 | B01-09已登记依赖与许可缺口，B04细化工程要求；实际锁定由G3-01实施并实测 |
| S-03 | PARTIAL | 生成世界与真实素材预览未统一 | B02契约，G3-02/05实际集成与测试 |
| S-04 | PARTIAL；原加工栅格BLOCKED，原始数据研究样本已获取 | ADR014：GitHub联网3个JSON成功；高度7、河流24及生态PNG均404；Holdridge/亚洲HydroRIVERS完整ZIP CRC通过，ETOPO局部3721点数值检查通过；容器仍DNS失败 | 研究样本尚未固化或适配；G3逐层规范化、统一地理覆盖、快照/生成及视觉验证，正式替换另需用户确认 |
| S-05 | PARTIAL | 隐藏面配准、桥栏/冬季无叶枝条、资产覆盖与地形接缝待精修 | B03逐项盘点；G3-05实际场景验证 |
| S-06 | NEEDS_CONFIRMATION（前置未齐） | D09/ART01–05/G3-05两场景正式用户验收未完成，阻止未获批准素材的批量生产及相关门禁通过 | 真实Phaser完整场景、可操作入口、实测/真机证据就绪后请用户确认；现在不请求确认 |
| S-07 | TODO | 真实PC/手机性能、长途内存及20/50在线容量未知 | G3-07/G6，D12多轮实测；CI FPS不是正式指标 |
| S-08 | TODO | 正式权威服务端、身份、持久化、AI及多人未实现 | B04细化契约，G3-01至07按D17依赖实施 |
| S-09 | DEFERRED（完整许可审计） | D21许可基线完成，六项原缺口保留；按ADR015不阻塞私人研究。依赖锁定、来源与实际数据完整性等技术工作继续 | D21 LIC-01–06；公开分发/商业化前复核，G6门禁保留 |
| S-10 | DEFERRED / NEEDS_CONFIRMATION（按阶段） | 当前私人研究；正式域名、公开运营/商业化、创建正式世界及部署尚待相应确认 | G6及实际发布前单独确认；不阻塞本地文档工作 |
B02文档完成不代表外部数据适配或正式地图采用；最新数据状态以S-04及ADR014为准。

## 9. 下一步与维护
下一项 B03-04，生产清单：依据ASSET_REQUIREMENTS、D09、B03-01库存和D17阶段依赖，划分复用/技术修复/补充生产及待核批次、优先级；不提前生成或扩大历史批准范围。
维护规则：相关功能/素材/决策/测试变化提交时同步本页与权威专项文档，标注证据对应 commit、CI 及测试范围；只维护当前状态及指向权威证据的链接；禁止复制历次实验、完整设计及任务日志；完整历史保留于固定Git版本和验证记录。若没有新的验证，不更新为通过；历史批准与正式验收分别记录。不得仅以本文件或文档完成作为游戏功能验收凭据。

数据获取最新证据：[研究CI](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46679565717/job/142756832571)、[ADR014](decisions/ADR-014-HEXAGONAL_EARTH.md)、[验证记录](validation/OPEN_WORLD_01.md)；31个加工PNG均404，原始研究样本已获取并检查，尚无持久快照或适配。
