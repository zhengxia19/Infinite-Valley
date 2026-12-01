# Infinite Valley 项目当前状态
更新日期：2026-12-01。状态核查基线：[main @ c26bd53](https://github.com/zhengxia19/Infinite-Valley/tree/c26bd531de748164bba92780234dcff986df3497)（B02-08实施前固定Git树；本次文档提交由Git历史追溯）。设计基线 V2.0；客户端原型 package.json 版本 0.0.1，不是 V1.0 游戏发布版本。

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
前期 [CI 46581864403](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46581864403) 为33.6550FPS/p95 33.4ms；[CI 46581285269](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46581285269) 为35.7995FPS/p95 33.4ms；[CI 46579055981](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46579055981) 为23.6838FPS/p95 50.1ms；[CI 46578295814](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46578295814) 为35.7995FPS/p95 33.4ms；[CI 46577654268](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46577654268) 为33.1568FPS/p95 33.4ms；[CI 46576740497](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46576740497) 为18.4281FPS/p95 66.7ms；[CI 46570133915](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46570133915) 为23.4099FPS/p95 50ms；更早 [CI 46567940607](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46567940607) 为23.5977FPS/p95 50.1ms；历史其他 runner 的结果有波动。D12 PC 60FPS、Android ≥30FPS 是目标，真机与容量未测；不得宣称通过。1000区块缓存上限测试并非内存增长实测。正式服务端、数据库、多人、AI、真机、全量内容、权限、负载与灾备尚未验证。B01-08已建立[D13逐T验收证据矩阵](engineering/TEST_AND_ACCEPTANCE.md)：0 PASS、9 PARTIAL、19 NOT_RUN、0 FAIL（无正式失败证据）、1 NEEDS_CONFIRMATION（T14技术前置未齐）。12项自动测试与单页浏览器脚本成功不等于正式验收；ART/PERF均未完整通过，后续B04与D17按实际实施同步。
本任务没有本地重跑测试；读的是已完成 CI 的原始日志。新文档提交触发的后续 CI 不自动覆盖本页固定证据。

## 6. 素材与美术状态
证据：[素材目录](art/ASSET_CATALOG.md)、[环境组合实施记录](art/ENVIRONMENT_PLACEMENT.md)、[人物V2](art/CHARACTER_SAMPLE_V2.md)、[母版清单](../assets/source/environment/approved_components_v1/masters_manifest.json)、[B01-01基线核查](DOCUMENTATION_UPGRADE_PLAN.md#b01-01-基线核查证据2026-12-01)。视觉批准以既有用户记录为准，不扩展确认范围。
| 类别 | 用户视觉确认/归档 | 实现与余项 |
|---|---|---|
| 五组环境母版（地表、分层建筑、桥栏、四季树、围栏道具） | 已确认重制树木版本及其余四组；五张PNG已归档 | 163裁切组件已归档；199运行组件及隔离Phaser场景实测；配准隐藏面、全部状态覆盖、正式集成及用户正式场景验收未完成 |
| V3水体、岩石及V4环境 | 历史已批准资产保留 | 水体使用原批准素材；动画、真实地图拼接及其余技术精修待完成 |
| V2男女角色 | 历史视觉确认、图集已归档 | 验收预览使用实际角色；正式集成、完整动作、真正换装及真机待完成 |
| 农事动作 | 原稿历史批准、裁切候选及校验文件存在 | 64×80扩展画布技术候选，不改48×64显示规格；独立动作层和实际引擎验收待完成 |
| NPC、作物、动物、室内家具、图标、特效、UI、音频 | 部分概念或需求已有；未形成完整正式资产集 | 按B03逐ID核查缺口；未经确认的作物候选曾被撤销，不视为批准资产 |
五组母版路径及大小已在 B01-01 逐项匹配；没有在本轮重新下载PNG验证SHA-256。ZIP源组件和批准HTML的字节一致性由最新 CI 资产构建与测试覆盖。160独立PNG为物理文件数，含预览及历史候选，不等于160正式资产；ZIP内163组件不计入该数。不得依据文件数量推定完整生产或验收通过。逐资产的需求、验收与缺口将在 B03 建立。
当前无正式场景用户验收入口已部署的证据。历史Canvas诊断确认有效，但不能当作后续 Phaser 正式门禁已通过。新素材批量生产受既定 G3/D09 门禁约束。

## 7. 当前文档状态
原有44份Markdown完整存在；实施台账、PROJECT_STATUS、ADR014新增后为47份；B02-05/06新增五份D05子契约，B02-07创建原计划WORLD_RENDERING，现存53份Markdown（272个文件，目录不变），剩4份原计划专项待创建。最终预计57份（原52+5，不含G6延期文档、LICENSE、源码和数据）。D01–D28及46项治理任务不增；B01-10原46份审查历史保留，B05全仓内容审查、追溯仍未结束。
| 文档治理批次 | 状态 | 下一步 |
|---|---|---|
| B01 | DONE，10/10 | 第一批限定范围一致性验收通过 |
| B02 | DONE，8/8 | 地图与世界渲染文档契约、集成验收规划收口；下一项B03-01 |
| B03 | TODO，0/9 | 素材逐ID需求、库存、批准及缺陷台账 |
| B04 | TODO，0/12 | 游戏、协议、内容、持久化、AI与部署技术契约 |
| B05 | TODO，0/7 | 权威来源、追溯、更新触发和最终验收 |
总进度18/46，仅文档治理任务计数，非游戏开发完成百分比；详细状态唯一台账为 [DOCUMENTATION_UPGRADE_PLAN.md](DOCUMENTATION_UPGRADE_PLAN.md)。本表为B02-08交付后快照，随相关后续提交更新。
B01-03已重构 [文档索引](../DOCUMENTATION_PLAN.md)，当时46份全部登记，现已同步ADR014和D05五份子契约和WORLD_RENDERING共53份，保留D01–D28及原阶段；4份待建专项、2份G6延期文档单列。全量内容修正仍未完成。
B01-05已重构 [README.md](../README.md)，核对本地启动、两种预览入口、操作、限制与文档导航。
B01-06已清理工程/测试/许可现况、历史地表验证、角色及素材专项与附属说明中的失效状态描述，区分已归档与仍缺失、历史环境阻塞与当前CI。B02地图契约已收口，B03逐ID素材要求及验收细化仍待完成；历史原始两组视觉参考图未完整归档，不虚构证据。

B01-07已强化 [AGENTS.md](../AGENTS.md)：先核对授权及基线，实质性决策先确认，未获确认新素材禁止提交任何分支，实际实时场景验收、证据、Git提交回读和最终自检；不改变产品设计或D17依赖。

B01-08已同步[D13](engineering/TEST_AND_ACCEPTANCE.md)及实际验证记录，保留29项原验收，正式通过数0，G3未通过。

B01-09已建立[D21许可及来源审计基线](../THIRD_PARTY_NOTICES.md)，12组上游特定版本/commit许可原文已核，实际直接依赖、传递依赖声明、工具、代码与素材批次证据已登记，6项许可缺口仍未闭合；不宣称再分发合规或G6授权通过。

B01-10已完成第一批一致性验收，原21项开发任务/依赖、29项正式验收、D01–D28编号与阶段保持；与原始基线相比只修改/新增Markdown，其他blob未变。242处相对链接目标存在，详细证据见 [治理台账](DOCUMENTATION_UPGRADE_PLAN.md)。第一批完成不代表全部文档、素材许可或正式游戏验收通过。

B02-02已建立[D05宏观地理数据契约](design/WORLD_GENERATION.md)，[验证记录](validation/OPEN_WORLD_01.md)登记8次DNS失败与10组人工合成采样断言通过；真实解码、项目采样器、独立Region及双端验证均未实施。原正式验收状态不变。

B02-03已建立[D05世界生成执行契约](design/WORLD_GENERATION.md)，同步D10/D11/D28/D13；独立复算发现32位Seed hash碰撞及候选P64/128纬度覆盖不足，正式算法/尺度待验证，不改变现有生成器及世界边界。[CI 46591076477/job 142448769870](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46591076477/job/142448769870)（0116c28）12/12通过、0失败，Chromium成功、29.8626FPS/p95 33.4ms；为B02-03核实的回归，历史B01-10详细日志快照保留。完整证据见[OPEN_WORLD_01](validation/OPEN_WORLD_01.md)。

B02-04已建立[D05自然地形执行契约](design/WORLD_GENERATION.md)，原型仍无正式Region水网/湖岸；本轮独立合成2520共边、1138有效端口水格带、1470路径0失败，仅拓扑/端口算术。[CI 46594489896/job 142460112483](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46594489896/job/142460112483)（ba67b7b）为B02-04固定核实回归：12/12、0失败，构建/Chromium通过，39.9401FPS/p95 33.4ms；B02-03及更早固定证据保留。详见[OPEN_WORLD_01](validation/OPEN_WORLD_01.md)，原正式验收不变。

B02-05完成[村庄道路子契约](design/WORLD_SETTLEMENTS.md)及[D05总纲拆分](design/WORLD_GENERATION.md)；30 Seed×5×5 合成Region，1200条共边正反复算、1371对重叠候选、152个胜出候选、30次逆序胜者集合比对，另5个固定栅格BFS（连续桥面:可达；断桥:不可达；无桥:不可达；入口阻断:不可达；桥入口阻断:不可达），0失败。独立合成诊断并非真实村庄/道路、出生或游戏验收。基线[CI 46601275295/job 142482799143](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46601275295/job/142482799143)步骤状态成功，未本地重跑；原T/ART/PERF状态不变。

B02-06完成[D05材质子契约](design/WORLD_MATERIALS.md)：实查64陆地纹理ID和实际V3深浅水来源，细化掩码、全局拼接、道路地基及缺失策略。163个源ID、64个陆地PNG头（32×32、8bit RGBA）；256种原始邻域mask规范化为47种合法mask；518400组12材质四格权重组合（含水，5×5权重网格）归一且非负；49152个合成像素整图/分片一致，0失败。仅独立核查，不代表正式区域渲染/视觉验收。基线[CI 46607026138/job 142502285194](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46607026138/job/142502285194)步骤成功；未本地重跑、未解码实际PNG，原正式验收状态不变。

B02-07完成[世界渲染契约](engineering/WORLD_RENDERING.md)，明确双入口共用渲染器、相机/锚点/排序/遮挡、跨区实体与资源生命周期；675组相机坐标逆变换（15×15坐标×3缩放）、225组重定位差值、30组同Y排序/重定位与加载顺序对照、9组引用与过期令牌断言，共939项，0失败。独立数学/引用模型非正式实现。每逻辑Chunk完整RGBA8纹理4MiB，25块100MiB超手机64MiB纹理预算（仅理论，非实测）。基线[CI 46609020961/job 142509135394](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46609020961/job/142509135394)步骤success，未本地重跑，实际统一渲染及正式验收未完成。

B02-08完成[集成与验收规划](engineering/WORLD_RENDERING.md#9-b02-08-集成与验收实施规划)，覆盖原G3-01–07依赖、统一渲染迁移、正式验收矩阵及B03/B04交接；B02八项仅文档DONE。基线[CI 46612048467/job 142519522238](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46612048467/job/142519522238)步骤success，未本地重跑；实际G3与正式验收状态不变。

## 8. 缺口、阻塞及待确认
优先级沿用既有治理任务；下表为状态跟踪，不是新增功能或变更授权。
| ID | 状态 | 事项及影响 | 后续责任任务/解除条件 |
|---|---|---|---|
| S-01 | PARTIAL | B01现况与治理基线已一致；专项契约和全仓长期一致性未完成 | B01-10完成本批验收；B02–B05继续专项、追溯及最终审查 |
| S-02 | PARTIAL | 缺lockfile、依赖漂移、Actions运行时警告 | B01-09已登记依赖与许可缺口，B04细化工程要求；实际锁定由G3-01实施并实测 |
| S-03 | PARTIAL | 生成世界与真实素材预览未统一 | B02契约，G3-02/05实际集成与测试 |
| S-04 | PARTIAL；实际集成BLOCKED | ADR014研究归档完成，官网及来源JSON可读，源码/LICENSE及仓库API 404；容器DNS失败，实际栅格未取；商业/再分发审计按ADR015延后 | ADR014 HE-B01–05；B02-02数据契约已完成，8次HTTP请求仍DNS失败，真实栅格未取；G3实际下载/解码/适配；正式替换另需用户确认 |
| S-05 | PARTIAL | 隐藏面配准、桥栏/冬季无叶枝条、资产覆盖与地形接缝待精修 | B03逐项盘点；G3-05实际场景验证 |
| S-06 | NEEDS_CONFIRMATION（前置未齐） | D09/ART01–05/G3-05两场景正式用户验收未完成，阻止未获批准素材的批量生产及相关门禁通过 | 真实Phaser完整场景、可操作入口、实测/真机证据就绪后请用户确认；现在不请求确认 |
| S-07 | TODO | 真实PC/手机性能、长途内存及20/50在线容量未知 | G3-07/G6，D12多轮实测；CI FPS不是正式指标 |
| S-08 | TODO | 正式权威服务端、身份、持久化、AI及多人未实现 | B04细化契约，G3-01至07按D17依赖实施 |
| S-09 | DEFERRED（完整许可审计） | D21许可基线完成，六项原缺口保留；按ADR015不阻塞私人研究。依赖锁定、来源与实际数据完整性等技术工作继续 | D21 LIC-01–06；公开分发/商业化前复核，G6门禁保留 |
| S-10 | DEFERRED / NEEDS_CONFIRMATION（按阶段） | 当前私人研究；正式域名、公开运营/商业化、创建正式世界及部署尚待相应确认 | G6及实际发布前单独确认；不阻塞本地文档工作 |
B02-01至08文档归档及研究契约完成；B02-02的8次真实数据请求DNS失败（B02-03/04/05/06/07/08未重试），上游仓库历史404，实际外部数据集成仍受阻，不能宣称数据集成通过；许可缺口不再列为当前私人研究阻塞。具体见ADR014，当前不请求正式采用确认。B01-02及其他历史环境限制保留，不能推定其他网络或环境均失败。

## 9. 下一步与维护
下一项 B03-01，全仓库素材盘点：核对PNG、图集、Manifest、母版、派生组件、ZIP及运行资产；以D03/D09、D05五子契约、WORLD_RENDERING、实际Git与构建引用为依据，区分批准、归档、集成、缺失与历史候选。按[实施台账](DOCUMENTATION_UPGRADE_PLAN.md)执行，不提前开始生产或G3，不改地图方案或扩大确认范围。
维护规则：相关功能/素材/决策/测试变化提交时同步本页与权威专项文档，标注证据对应 commit、CI 及测试范围；保持状态汇总简洁，完整历史保留于Git、验证记录与专项台账。若没有新的验证，不更新为通过；历史批准与正式验收分别记录。不得仅以本文件或文档完成作为游戏功能验收凭据。

宏观数据获取复查（2026-12-01）：用户确认优先上游加工数据、仅在实际缺失或不满足技术需求时逐层核实替代来源。新增独立获取探测及研究CI；本地5项合成检查通过，实际7个GET与先前8个Range请求均DNS失败，远端[研究CI](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46678804132)三个JSON成功、四个PNG地址404，已核对原始日志；独立工作流失败（真实数据未取），第二轮真实H六分片及overview均404；R清单根路径拼接缺陷已修正，三个原始数据入口均206/魔数正确，后续完整ZIP与局部DEM样本检查；详见验证记录。见[验证记录](validation/OPEN_WORLD_01.md)。S-04仍PARTIAL/实际集成BLOCKED，B02完成状态及下一项B03-01保持；未改生成器、资产、正式世界或正式验收。
