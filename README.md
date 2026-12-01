# Infinite Valley · 无限山谷

面向浏览器的2D正交俯视像素田园开放世界游戏，目标是在同一个共享在线世界中，让人类和外部AI角色自由探索、采集、经营、建造与合作。唯一正式世界由管理员创建或销毁；游客可直接加入，退出销毁个人临时角色与资产，可注册保留进度或主动导出；注册玩家跨设备恢复同一世界的角色。以上是已确认的产品目标，并非当前已实现功能。

**当前状态：V2.0设计基线，客户端原型版本0.0.1，G3技术原型部分完成，尚未通过G3验收。当前不是完整可玩游戏，也未部署正式共享世界。**

[项目当前状态](docs/PROJECT_STATUS.md) · [开发路线图](docs/ROADMAP.md) · [完整文档索引](DOCUMENTATION_PLAN.md) · [文档治理任务](docs/DOCUMENTATION_UPGRADE_PLAN.md)

**项目用途：私人研究与测试（非商业运营）。** 按ADR015，完整商业/再分发许可审计不阻塞本地技术验证；当前仓库仍为公开GitHub仓库，不上传有分发限制的第三方研究样本。公开发布或商业化须另行确认。

## 1. 当前可运行内容

| 模块 | 已有实现 | 当前限制 |
|---|---|---|
| 开放世界探索 | 固定Seed、确定性基础地表、负坐标、动态区块加载、基础移动/碰撞 | 程序绘制占位图形，非正式美术；无完整连续水系、道路、聚落和正式出生点 |
| 环境素材验收预览 | 实际批准人物与环境组件、田园村庄/自然生态场景、树木四季、桥梁通行、围栏门与遮挡 | 隔离诊断布局，非正式动态世界；未完成全部素材覆盖、技术精修、真机及正式场景用户验收 |
| 工程与自动测试 | Phaser 4.2.1、TypeScript 5.9.3、Vite、Node原生测试、资产构建及Chromium回归 | 依赖尚未完全锁定；CI成功不代表游戏或设备性能验收 |
| 共享在线及AI | 已有设计契约 | 尚无正式权威服务端、账号、存档、多人同步、Agent SDK、本地MCP与Skill |

设计保持32×32px正方形地块、48×64px人物及两组已确认主视觉；不引入第二引擎、地下、战斗、死亡或服务端模型推理。Node.js + Colyseus + SQLite 为待G3实测锁定的服务端候选方案，不是已运行服务。

## 2. 本地启动

### 环境要求
- Git（用于克隆仓库）、Node.js >=22.12.0（CI使用22大版本）、npm及现代浏览器。
- 首次安装需能够访问npm依赖源，完整克隆包含已归档素材的仓库，不需要额外素材下载包。
- 当前仅本地客户端预览，不需配置账号、数据库、AI模型或正式服务器。

在终端执行：

```sh
git clone https://github.com/zhengxia19/Infinite-Valley.git
cd Infinite-Valley
npm install
npm test
npm run dev
```

已有仓库则进入仓库根目录执行后面三个npm命令。保持dev进程运行，使用浏览器打开终端实际提示的本地地址（默认 `http://127.0.0.1:5173/`）。端口占用时以终端输出为准。dev脚本监听127.0.0.1，只能由运行机器本地直接访问；此地址不是公网服务或可由他人直接访问的远程预览。

当前仓库未提交package-lock.json，按现有流程使用 `npm install`，不要将 `npm ci` 写成当前必需启动命令。Vite声明为^8.0.8，CI实际解析8.4.0；后续G3-01处理可复现锁版。

## 3. 两种实时预览入口

两种入口共用同一Phaser 4引擎，暂未统一为正式世界。以下URL以默认端口为例，实际端口以终端为准。

| 入口 | 地址 | 用途及操作 |
|---|---|---|
| 开放世界探索 | `http://127.0.0.1:5173/` | 固定测试Seed的基础地表与动态区块，使用WASD、方向键或左下触屏方向按钮移动；HUD显示坐标及缓存区块数。程序占位图形不是批准美术。 |
| 环境素材验收预览 | `http://127.0.0.1:5173/?review=1` | 实际素材组合的田园村庄/自然生态诊断场景。使用WASD、方向键、触屏方向按钮，或点击场景向目标点移动（当前为直接移动意图及碰撞处理，不是完整绕障寻路）。右上选择场景、春夏秋冬、1×/2×/3×缩放、开启/关闭围栏门、回到起点；可检查跨桥、碰撞及进出树冠遮挡。 |

`npm run dev` 和 `npm run build` 通过predev/prebuild自动执行资产构建。实际素材预览从已确认HTML和组件ZIP逐项核验PNG字节、构建图集和地形资源，并加载实际人物。运行产物位于 `public/asset-review/`，由脚本生成而不重复提交。若提示素材清单缺失，先检查仓库是否完整、前置构建是否成功，再执行 `npm run assets:review` 并重新启动预览；不能用占位图替代缺失资产后声称验收通过。

历史批准素材保持原确认范围；新素材须以实际完整、可操作的实时场景交用户明确确认后方可提交（包括候选及测试素材）。截图、原稿、图集、GIF、录屏不是验收入口。当前本地预览不代表已取得正式G3-05/ART01–05用户验收。

## 4. 工程命令与实际验证

| 命令 | 当前作用 |
|---|---|
| `npm test` | Node原生自动测试：地表及素材逻辑 |
| `npm run typecheck` | TypeScript类型检查（tsc --noEmit） |
| `npm run assets:review` | 从已归档批准组件生成实际运行资产 |
| `npm run dev` | 自动构建资产，启动本地Vite开发预览 |
| `npm run build` | 自动构建资产、类型检查、Vite生产构建，输出dist/ |

正式多人服务端、测试数据库、完整e2e/负载脚本尚未建立。当前CI另行安装Playwright 1.56.1及Chromium并执行实际浏览器素材预览测试，详见 [工作流](.github/workflows/world-prototype.yml)。dist/是客户端原型构建，不是完整共享在线游戏部署。

B01-05核实的CI快照（2026-12-01 UTC，[46577654268 / job 142404073989](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46577654268/job/142404073989)，对应 [673a3e2](https://github.com/zhengxia19/Infinite-Valley/commit/673a3e2191eba2b529abe7ee91a06c8c82ae254a)）：12项原生测试全部通过，0失败；依赖安装、资产构建、类型检查、Vite生产构建、Chromium交互及报告上传成功。浏览器测试为隔离素材预览，不能据此声称根路径探索的全部交互已端到端覆盖。33.1568 FPS、p95帧间隔33.4ms仅是短时headless runner测量；真实PC/手机、正式多人、持久化、AI及容量仍未验收。最新现况与完整证据见 [PROJECT_STATUS.md](docs/PROJECT_STATUS.md)。

## 5. 文档导航

| 目的 | 文档 |
|---|---|
| 理解产品、设计与边界 | [产品愿景 C01–C26](docs/design/PRODUCT_VISION.md)、[游戏总体设计](docs/design/GAME_DESIGN.md)、[视觉规范](DESIGN.md)、[有效决策](docs/decisions/README.md) |
| 了解世界与AI | [世界生成](docs/design/WORLD_GENERATION.md)、[多人世界](docs/design/MULTIPLAYER_WORLD.md)、[身份](docs/design/PLAYER_IDENTITY.md)、[AI玩法](docs/design/AGENT_GAMEPLAY.md) |
| 工程实现 | [技术架构](docs/engineering/ARCHITECTURE.md)、[开发指南](docs/engineering/DEVELOPMENT_GUIDE.md)、[数据与存档](docs/engineering/DATA_AND_SAVE.md)、[Agent API](docs/engineering/AGENT_API.md)、[世界管理](docs/engineering/WORLD_ADMINISTRATION.md) |
| 美术素材 | [素材生产规则](docs/art/ASSET_PIPELINE.md)、[素材目录](docs/art/ASSET_CATALOG.md)、[环境组合与验证](docs/art/ENVIRONMENT_PLACEMENT.md) |
| 实际验证及发布条件 | [地表实施记录](docs/validation/OPEN_WORLD_01.md)、[测试与验收](docs/engineering/TEST_AND_ACCEPTANCE.md)、[性能预算](docs/engineering/PERFORMANCE.md)、[部署方案](docs/engineering/DEPLOYMENT.md) |
| 接续开发 | [AGENTS.md](AGENTS.md)、[文档索引](DOCUMENTATION_PLAN.md)、[当前状态](docs/PROJECT_STATUS.md)、[路线图](docs/ROADMAP.md)、[文档治理台账](docs/DOCUMENTATION_UPGRADE_PLAN.md) |

Agent接手前先读AGENTS.md及上述接续开发入口，按既定依赖实施，用户确认事项优先，不自行更改核心设计，不提交未确认素材；实际修改均须提交并回读验证。历史状态描述已在B01-06清理，仍须按治理台账完善专项契约、测试与许可，不能把计划、历史候选和旧环境阻塞当作当前实现状态。

## 6. 许可与来源

项目现有MIT [LICENSE](LICENSE) 原样保留；第三方依赖、外部参考、生成素材及其许可/来源须独立登记于 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)，完整分发许可审计按ADR015延后至实际公开分发或商业化前。MIT不自动覆盖所有第三方素材或工具，不将参考链接等同为使用许可。
