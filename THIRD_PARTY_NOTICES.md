# 第三方资源与许可证 D21
v2.0 · 2026-12-01 · B01-09 许可与来源审计基线。审查对象：[main @ b59241a](https://github.com/zhengxia19/Infinite-Valley/tree/b59241a3d38e86ea63eb34a1d1f495deb24b4eaa)；Git树 f3f62cdf26fa361937912b4e107a523dd1bf10b8（未截断）。本次完成实际引入项与素材来源登记、可取得的上游许可原文核查及缺证台账；**不是完整再分发授权审计通过，不解除G6发布门禁**。

**现行审计时点（ADR015，2026-12-01）**：2026-12-01用户确认（ADR015）：本项目定位为私人、非商业研究与测试。当前以技术可用性、效果、确定性、可复现性及测试结果为优先；不把商业授权、公开再分发许可的完整审计作为本地研究/内部测试的前置门禁，不因缺少商业许可而停止方案调研、样本验证或原型开发。保留已有来源与许可事实，未核实不标为已授权。GitHub仓库本次API核查仍为public；不得将存在再分发限制或权利不明的第三方原始/派生数据、代码或素材公开上传，研究样本在允许的使用范围内本地隔离，提交可公开的研究代码、文档与配置，不绕过访问限制。项目用途不等同仓库已私有化；不擅自改变仓库可见性。将来如公开分发新增受限内容、开放服务或商业化，须另获用户确认并完成相应许可审计，原G6发布门禁保留。用户视觉确认、未经确认素材禁止提交、实际验证及Git回读规则不变。
下文B01-09与B02-01许可核查保留历史事实；PENDING_AUDIT表示证据未闭合，不再表示私人研究必须停止。软件版本锁定、实际数据来源及完整性仍属技术要求。

## 1. 项目许可、证据等级及边界
项目现有 [LICENSE](LICENSE) 为MIT（Copyright (c) 2026 zhengxia19），保持原字节，覆盖项目有权按MIT许可的自身软件及相关文档；不得把它自动扩展到第三方代码、工具、模型、原始参考图片、生成素材或其衍生作品。用户视觉批准、Git blob、文件哈希、生成ID与技术测试均不能替代权利来源证明。既有公开仓库文件并不当然意味着授权已完整。
- VERIFIED_TEXT：已取得特定版本/commit上游许可证原文并核对主许可与记录；不等于实际安装包每个内置文件、完整依赖树或分发物已审。
- RECORDED：实际引用、版本、来源路径或历史生成/归档记录已核实；权利证据仍可能不足。
- PENDING_AUDIT：缺少上游许可、来源链、精确版本、实际分发文件或其他必要证据，不得标记许可通过。
- REFERENCE_ONLY / NOT_INTRODUCED：仅研究/候选或尚未引入，不得据此声称已经获得许可。新的第三方资源可在允许的私人研究范围内本地验证，来源及已知条款记录；公开提交或分发须满足适用授权/署名/分发条件，未明确允许公开分发的第三方原始或派生资源不提交公开仓库。
本页登记ID是许可审计索引，不改变D01–D28、A01–A14、T01–T29或游戏任务编号。证据核查日期均为2026-12-01，历史记录另标。没有确认新资产、改许可证或修改任何实际素材。

## 2. 实际软件依赖、开发/CI工具（12组上游文本已核）
实际依据：[package.json](package.json)、[CI工作流](.github/workflows/world-prototype.yml)、[CI 46581864403 / job 142418140749](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46581864403/job/142418140749)，head b59241a。最新日志Node v22.23.5、npm10.9.9、Vite8.4.0，npm install新增18包，CI临时安装Playwright再新增4包（安装计数不是完整依赖树或许可证数量）；12原生测试通过、0失败，构建/Chromium成功。仓库未提交lockfile，无实际安装树或最终bundle许可清单。核对特定上游版本/实际Actions SHA的LICENSE文件原文及Git blob SHA如下；链接为上游原文，不代表本仓已包含第三方完整许可副本。所有条目在分发范围/实际包完整审计之前保持相应剩余义务。
| ID | 软件/版本 | 实际用途/证据 | 主许可 | 上游原文（VERIFIED_TEXT）及blob | 权利人/通知 | 分发与待办 |
|---|---|---|---|---|---|---|
| L01 | Phaser 4.2.1 | 运行时；package.json精确版本，两个客户端import phaser | MIT | [LICENSE.md](https://github.com/phaserjs/phaser/blob/v4.2.1/LICENSE.md)；`33aa21b2adf01a08ca6acb55ddaf8fd2dc4b3368` | 2026 Richard Davey, Phaser Studio Inc. | 浏览器bundle含引擎，须保留完整版权及MIT文本；分发文件实检待完成 |
| L02 | TypeScript 5.9.3 | 开发/类型检查；精确版本 | Apache-2.0 | [LICENSE.txt](https://github.com/microsoft/TypeScript/blob/v5.9.3/LICENSE.txt)；`8746124b277914d0f0fd9cf4aef2ed3b587143d9` | Microsoft及贡献者；第三方权利人见通知 | 若分发编译器或其代码，保留许可证及适用通知、修改说明；不把生成JS自动认定为Apache许可 |
| L03 | Vite 8.4.0 | 开发/构建；声明^8.0.8，CI实际解析8.4.0 | MIT | [packages/vite/LICENSE.md](https://github.com/vitejs/vite/blob/v8.4.0/packages/vite/LICENSE.md)；`81ee43184d767c7f76c7c288aa60a3a501ca2ef0` | 2019-present VoidZero Inc. and Vite contributors；内置组件各自权利人 | 已读包含捆绑组件通知的包级许可；实际bundle和传递依赖待核 |
| L04 | Playwright 1.56.1 / playwright-core 1.56.1 | CI临时安装；非package.json正式依赖；core为上游精确依赖 | Apache-2.0 | [LICENSE](https://github.com/microsoft/playwright/blob/v1.56.1/LICENSE)；`df112373eb2e23e459bf93ec412be1764dc5a38b` | Microsoft Corporation；NOTICE包含Puppeteer衍生代码 | 仅测试使用；若分发工具/代码须保留LICENSE及适用NOTICE，浏览器自身许可另审 |
| L05 | Node.js v22.23.5 | CI实际版本；项目要求>=22.12.0 | MIT（Node自身部分）+各内置第三方许可 | [LICENSE](https://github.com/nodejs/node/blob/v22.23.5/LICENSE)；`a640a1f4708257449c53645022c8762488d7261f` | Node.js contributors及内置组件权利人 | 目前开发/CI，不分发Node运行时的证据；正式服务器部署另核实际二进制许可 |
| L06 | npm 10.9.9 | CI实际安装工具 | Artistic-2.0（npm自身）+各依赖许可 | [LICENSE](https://github.com/npm/cli/blob/v10.9.9/LICENSE)；`0b6c2287459632e4aaf63bd7d53eb9ba054b57ea` | npm, Inc. and Contributors及依赖权利人 | 不把npm工具许可错误扩展至npm安装的包或项目输出 |
| L07 | actions/checkout@v4 | CI实际SHA见上游链接 | MIT | [LICENSE](https://github.com/actions/checkout/blob/11d5960a326750d5838078e36cf38b85af677262/LICENSE)；`a67dca8b4f65d6bd351f6b1e333ce2cd84d843a5` | 2018 GitHub, Inc. and contributors | 仅CI；捆绑依赖与正式分发区分 |
| L08 | actions/setup-node@v4 | CI实际SHA见上游链接 | MIT | [LICENSE](https://github.com/actions/setup-node/blob/49933ea5288caeca8642d1e84afbd3f7d6820020/LICENSE)；`a426ef259d6c5d705e9c1405075c3b318093c65e` | 2018 GitHub, Inc. and contributors | 同上 |
| L09 | actions/upload-artifact@v4 | CI实际SHA见上游链接 | MIT | [LICENSE](https://github.com/actions/upload-artifact/blob/ea165f8d65b6e75b540449e92b4886f43607fa02/LICENSE)；`a67dca8b4f65d6bd351f6b1e333ce2cd84d843a5` | 2018 GitHub, Inc. and contributors | 同上 |
| L10 | Pillow 12.3.0 | 历史2026-11-27美术环境；仓库Python脚本直接import PIL | MIT-CMU（按上游文本） | [LICENSE](https://github.com/python-pillow/Pillow/blob/12.3.0/LICENSE)；`c011511a4ab6bd2bc901608e6b4c0fad95fc410f` | Secret Labs AB、Fredrik Lundh及贡献者、Jeffrey 'Alex' Clark及贡献者 | 开发工具，未复测本环境；若分发wheel/二进制须核内置库 |
| L11 | NumPy 2.3.5 | 历史美术环境；Python脚本直接import numpy | BSD-3-Clause（核心） | [LICENSE.txt](https://github.com/numpy/numpy/blob/v2.3.5/LICENSE.txt)；`f37a12cc4cccf83af4517809791777e71c1df2a9` | 2005-2025 NumPy Developers | 开发工具；保留版权、条款及免责声明；分发wheel另核实际捆绑库 |
| L12 | SciPy 1.17.0 | 历史美术环境；Python脚本import scipy.ndimage | BSD-3-Clause（核心） | [LICENSE.txt](https://github.com/scipy/scipy/blob/v1.17.0/LICENSE.txt)；`1032aece8a8109d67f238de6865d8b08e750a8c0` | Enthought, Inc.及SciPy Developers | 开发工具；同上，不宣称全部wheel组件已审 |
上游补充通知已读取：
- TypeScript v5.9.3 [ThirdPartyNoticeText.txt](https://github.com/microsoft/TypeScript/blob/v5.9.3/ThirdPartyNoticeText.txt)，blob a857fb3ce77c3b43c145f94aa8d910c7791394a5，包含第三方代码/类型定义通知，不能只保留Apache主许可。
- Vite v8.4.0 [根LICENSE](https://github.com/vitejs/vite/blob/v8.4.0/LICENSE)，blob b7e97ecb6aa4dd70b3e3a637afa2ae16feb7cd12；包级LICENSE.md已列捆绑组件各自通知。
- Playwright v1.56.1 [NOTICE](https://github.com/microsoft/playwright/blob/v1.56.1/NOTICE)，blob 814ec1696f7ad36c1b524fb6adeef14b4b367fec；[playwright-core package.json](https://github.com/microsoft/playwright/blob/v1.56.1/packages/playwright-core/package.json)，blob 84840cbf1c034da3eb296dc95dc009c5b11a4987，声明Apache-2.0。core实际安装包自身许可/第三方通知仍待对照。
- MIT通常须在复制或实质部分保留版权及许可文本；Apache-2.0按第4节再分发义务保留许可证、相关通知和修改说明（适用时）；BSD类保留原版权/条件/免责声明，不用于未经批准的背书。按每个实际包的原文处理，不仅靠SPDX名称。上述上游文本核实不替代实际发布物中履行这些义务。

## 3. 传递依赖、外部执行环境及构建物审计
| ID | 发现及来源 | 状态及剩余工作 |
|---|---|---|
| L13 | Phaser v4.2.1 [package.json](https://github.com/phaserjs/phaser/blob/v4.2.1/package.json)（blob 2fed4e05a0afbcdfc23e349a34115bbda069003b）声明eventemitter3 ^5.0.4 | PENDING_AUDIT：实际解析版本及是否捆绑进输出未核，不能把范围当固定安装版本 |
| L14 | Vite v8.4.0 [package.json](https://github.com/vitejs/vite/blob/v8.4.0/packages/vite/package.json)（blob 6597897d240e723d7a1c5de6d5c3ad7c1c3be03b）声明lightningcss ^1.33.0、picomatch ^4.0.7、postcss ^8.5.33、rolldown ~1.3.2、tinyglobby ^0.2.17，optional fsevents ~2.3.3及napi-windows-process-start-time ^0.1.0 | PENDING_AUDIT：上游声明不等于实际解析树；含平台可选二进制及打包内置依赖，须按实际安装和输出核对 |
| L15 | Playwright v1.56.1 [package.json](https://github.com/microsoft/playwright/blob/v1.56.1/packages/playwright/package.json)（blob b8e96d721f14052476589b51e939dc9cfe9f3ed6）声明playwright-core 1.56.1、optional fsevents 2.3.2 | PENDING_AUDIT：CI安装树、Chromium及OS依赖许可证未完整获取；无将浏览器打包游戏的证据 |
| L16 | Chromium、Ubuntu24.04 runner及安装的系统依赖；CI实际执行Playwright安装 | RECORDED/PENDING_AUDIT：浏览器具体build、实际二进制许可/NOTICE、系统包清单未全部核实；仅CI测试环境，不是游戏运行依赖清单 |
| L17 | 历史工具链：[ASSET_TOOLCHAIN.md](docs/art/ASSET_TOOLCHAIN.md) 中OpenCV4.13.0、scikit-image、imageio、pytest、ImageMagick7.1.2、FFmpeg7.1.5、Python、Chromium144等 | RECORDED/PENDING_AUDIT：历史可用性不等于每项用于本仓实际制作；本轮未复测精确版本/编译选项/二进制及许可。当前代码直接Python第三方import仅PIL/NumPy/SciPy；无将其运行时打包游戏证据。FFmpeg许可随实际构建选项变化，禁止统一认定LGPL或GPL |
| L18 | 当前无package-lock.json；CI使用npm install、Vite范围、Actions v4标签未固定；Node20运行时弃用警告（CI实际强制Node24运行Action，项目Node22.23.5是另一运行时） | PENDING_AUDIT：G3-01锁版与依赖可复现；实际npm依赖树、platform/optional及捆绑项、license/NOTICE、锁文件integrity、源码来源与最终分发产物对照；本次不改配置 |
| L19 | [build.mjs](tools/art/approved_components_v1/build.mjs) 从已批准组件ZIP/HTML构建图集、从water_v3两PNG生成地形、拷贝V2男性default.png；Vite输出dist/（不入Git） | PENDING_AUDIT：实际发布bundle、静态素材、内嵌/生成的第三方代码或像素、字体/音频及第三方notice覆盖未实检。不能只根据package.json、构建成功或Git树认定分发许可合规 |
本次取得的是上游特定版本文本及声明，不是实际npm tarball/node_modules、wheel或dist字节，不虚构完整SBOM、传递依赖数量或逐文件许可结果。

## 4. 仓库内代码来源核查
固定树内核查31份TS/MTS/MJS/PY/HTML源码或预览文件（含approved_review.html），检查import、外部脚本及显式来源/许可注释；对核心算法及图片编解码器阅读实际实现。发现客户端仅非本地运行时import phaser；CI脚本import playwright，其他JS/TS使用本地模块或Node内置模块；Python脚本实际import PIL、numpy、scipy。未发现声明引入其他第三方代码库的import。该扫描不等于代码相似性/原创性证明，也不覆盖Git所有历史或每个压缩文件内部。
| ID | 文件/来源线索 | 状态及处理 |
|---|---|---|
| C-L01 | [generator.ts](src/world/generator.ts)：内置FNV式seedHash、整数混合hash、2D Simplex梯度/斜切常量及多尺度噪声；没有导入噪声包，无上游版本/作者/许可证注释 | PENDING_AUDIT：算法通用思想不等于具体实现代码许可；恢复生成/编写记录，核查具体代码是否改编及需要的上游通知；不得假称已确认原创或直接判为侵权 |
| C-L02 | [terrain-stitch.mjs](src/world/terrain-stitch.mjs)、[asset-review-core.mjs](src/world/asset-review-core.mjs) 内置栅格/碰撞/配准/哈希逻辑；前者含历史V1候选纹理路径，现行build.mjs使用另一批准源路径 | RECORDED/PENDING_AUDIT：核对算法生成/借鉴出处；历史候选引用不能视为正式批准，B02/B03核查正式渲染路径。无直接复用外部库的已知证据不等于逐行来源清楚 |
| C-L03 | [png.mjs](tools/art/placement_v3/png.mjs) 自含Base64、PNG、CRC、Adler、DEFLATE/Huffman/LZ77；无外部import及具体代码出处 | PENDING_AUDIT：标准算法/常数不能据此认定某开源实现被复制或完全原创；补编写记录/改编来源与许可。实际构建还使用Node zlib |
| C-L04 | [archive.mjs](tools/art/approved_components_v1/archive.mjs)、[atlas.mjs](tools/art/approved_components_v1/atlas.mjs)、其他本地测试/美术工具及[已确认HTML](tools/art/approved_components_v1/approved_review.html) | RECORDED/PENDING_AUDIT：当前import/脚本引用及原有归档证据已核；未发现另一个声明引入的外部库，仍需补生成/作者记录及代码复用证据；HTML内嵌PNG来源见第5节 |
| C-L05 | [参考研究D18](docs/REFERENCES.md)、[素材选型历史](docs/art/ASSET_SELECTION.md) | REFERENCE_ONLY：Red Blob、Mapgen4、Luanti、Farmhand、LPC等参考不构成复制授权；没有实际引入这些库/图片的明确证据，不标已许可；若后续复用先锁上游commit与逐文件许可 |
无噪声npm包、其他引擎、服务端/AI SDK的实际引入证据。Vitest、Colyseus、SQLite驱动、Argon2id库、MCP SDK、Hexagonal Earth为尚未引入或研究候选（B02-01研究核查见[ADR014](docs/decisions/ADR-014-HEXAGONAL_EARTH.md)）；B02/G3/B04落实具体版本后审计，不提前选型或许可承诺。

## 5. AI生成素材及衍生资源来源台账
实际树160个独立PNG（含候选/预览/正式来源）+1个组件ZIP+批准HTML；另3个JPG及4个SVG诊断预览，不等于正式资产数量。未见独立字体/音频文件（不据此保证不存在内嵌内容或默认系统字体授权问题）。以下批次路径、清单及用户确认来源已核；本轮未逐PNG下载重算SHA、未重新生成或修改素材。逐资产ID与技术验收由B03完成。
| ID | 批次及仓库证据 | 生成/处理/批准来源 | 权利证据状态 |
|---|---|---|---|
| A-L01 | [masters_v1](assets/source/environment/masters_v1/README.md)，5原始环境母版；[V1候选](assets/candidates/environment_v1/manifest.json)，36 PNG（34组件+2预览） | README记录5生成ID；候选Manifest记录源母版、裁切、尺寸、SHA；早期原稿批准不等同候选批准 | RECORDED/PENDING_AUDIT：原始参考输入权利、完整生成记录、适用条款与分发许可待核；首张风格场景原稿缺失 |
| A-L02 | [V3水体/岩石](assets/source/environment/README.md)，14+12 PNG | 水体生成ID63a839c9-4d71-4045-8670-59bdf2b96818、岩石1365752a-ebea-4cdb-9fd7-6c930cde6445；用户确认、裁切归档 | RECORDED/PENDING_AUDIT：原始新版母版、完整V3脚本未归档；输入与条款待核 |
| A-L03 | [V4环境](assets/source/environment/environment_v4/README.md)、[manifest](assets/source/environment/environment_v4/manifest.json)，23 PNG | 逐项sourceGenerationId、crop、gitBlobSha；用户视觉批准，建筑桥梁组合未通过 | RECORDED/PENDING_AUDIT：V4完整原稿/脚本未归档；输入与条款待核 |
| A-L04 | [独立派生层](assets/derived/environment_layers_v1/manifest.json)，30 PNG/13实体 | 从V1/V4源可见像素拆分，清单记录sourceSHA及各层SHA；候选不自动批准 | RECORDED/PENDING_AUDIT：继承源素材权利及确认限制；不将派生物自动另授权 |
| A-L05 | [V2人物记录](docs/art/CHARACTER_SAMPLE_V2.md)，28 PNG+男女2 atlas | 生成ID男8640b6db-bbef-4472-8142-c8fa52b27d2c、女3815586e-537e-42bf-91d6-b84438bd6c9a；图层裁切、换色、补帧、历史批准及blob清单；已迁正式来源 | RECORDED/PENDING_AUDIT：完整生成/原始处理包尚未入库证据，模型具体版本、参考输入、条款及分发权待核 |
| A-L06 | [农事动作](assets/source/characters/farming_actions_v1/README.md)，4 PNG（原稿/图集）、atlas及[验证](assets/source/characters/farming_actions_v1/validation.json) | 男7926c634-f076-411b-8349-956f26ebee09、女514482a8-aed4-4dbc-a02c-626026013954；原稿批准、96帧技术候选 | RECORDED/PENDING_AUDIT：输入权利与条款待核，裁切候选不能当作正式动作验收通过 |
| A-L07 | [approved_components_v1五母版清单](assets/source/environment/approved_components_v1/masters_manifest.json)，5 PNG及[组件ZIP](assets/source/environment/approved_components_v1/components.zip)、[原批准HTML](tools/art/approved_components_v1/approved_review.html) | 5生成ID、原图字节数及SHA-256在清单；163裁切组件与HTML字节一致经CI测试；重制树木已确认，初版不纳入。运行图集/地形由原资产生成 | RECORDED/PENDING_AUDIT：生成工具来源有历史记录，具体模型/当时适用条款、输入权利链与公开再分发授权仍待核；不把用户批准、SHA或199运行组件视为权利证明 |
| A-L08 | [Placement V1](tools/art/placement_v1/README.md)、[V2](tools/art/placement_v2/README.md)、[V3](tools/art/placement_v3/README.md)；3 JPG、4 SVG、3 PNG诊断输出 | 既有素材组合、实际脚本与报告；V3派生层另计A-L04，SVG可能内嵌源图 | RECORDED/PENDING_AUDIT：预览继承源资产权利；不是独立授权或最终用户验收 |
| A-L09 | 两组原始视觉参考图、废弃独立建筑参考、前期参考游戏及LPC等 | 原参考原文件未完整归档；按已批准自主生成路线，LPC仅研究，不引入其图片；独立建筑参考废弃 | REFERENCE_ONLY/PENDING_AUDIT：输入图来源与使用权证据不足，核实是否曾直接作为生成输入；无明确授权不得直接复制、打包或声称已许可 |
| A-L10 | B03后续NPC/作物/动物/家具/物品/UI/音频/字体等 | 未形成完整正式资产集；未确认作物提交曾撤销，不能当正式来源 | NOT_INTRODUCED（未形成正式引入证据）/PENDING_AUDIT：按逐ID实际资产/历史记录核实；生产前遵循D03/D09，第三方音频/字体逐文件查分发、修改、署名权 |
独立PNG口径：5+36+26+23+30+28+4+5+3=160，163 ZIP内组件不重复计入。早期缺失原稿不能因后续新母版归档一并标为完成。以上历史生成ID及声明来自仓库已有记录，并非直接访问完整原始生成会话或签署的权利文件。

### 生成服务条款（已查询公开文本，适用性待核）
根据[工具链记录](docs/art/ASSET_TOOLCHAIN.md)，项目使用ChatGPT原生图像生成及Python等工具处理素材。2026-12-01查询OpenAI官方[个人使用条款](https://openai.com/policies/terms-of-use/) Content节：在适用法律允许范围及双方关系中，用户保留输入权利、取得输出权益；用户须具有输入所需权利，输出可能不唯一，第三方输出不在转让范围。另有[其他地区个人条款](https://openai.com/policies/row-terms-of-use/)、[商业服务协议](https://openai.com/policies/services-agreement/)与[服务条款](https://openai.com/policies/service-terms/)需按实际服务和生成日期核对。公开条款核实不证明每批账号适用协议、历史条款版本、输入权利、作者身份、第三方版权无风险或MIT再许可。具体模型版本未知，不补写。生成来源和权利证明由B03逐批补证，用户视觉批准仍有效，无需为本次审计重复批准视觉。

## 6. 未闭合问题及责任
| ID | 缺口 | 状态/影响 | 解除条件/责任 |
|---|---|---|---|
| LIC-01 | 未锁定直接/传递依赖、平台包及CI工具 | PENDING_AUDIT；构建可复现性及实际许可范围未知 | G3-01固定版本/完整lockfile并实测；实际安装树和包内许可/NOTICE清单，版本、integrity、路径与上游逐一对应 |
| LIC-02 | Phaser等运行时代码可能随bundle分发，尚无最终分发物完整许可报告 | PENDING_AUDIT；必须在发布前闭合，不能假称MIT主许可即满足 | G3-01/G6-01：从实际构建及发布文件清点所有第三方内容、内嵌代码、资源、许可证和必要NOTICE/署名；将必要原文纳入实际交付（本次仅文档审计不改构建） |
| LIC-03 | 内置Simplex/hash/PNG等实现具体出处不完整 | PENDING_AUDIT；不能证明独立实现或确认第三方授权 | G3-01/02/05及B04：恢复历史编写/生成记录，核实是否改编；若发现未授权复制，按用户确认处理并重新验证 |
| LIC-04 | AI输入来源/适用条款/模型/原稿及人工处理记录不齐 | PENDING_AUDIT；当前素材分发许可尚未完整核实 | B03-01/05/08及G6：按生成ID及资产路径/版本追溯来源、授权、生成日期、适用条款版本、处理记录及权利主体；缺证保留待审，不自行重制或删除批准资产 |
| LIC-05 | 原参考图片、历史候选和派生资源的授权/批准边界 | PENDING_AUDIT；不得扩大使用 | B03/B02：核实实际输入和运行引用；若权利无法恢复，提出可授权替换/隔离方案请用户确认；不在此任务改素材或Git历史 |
| LIC-06 | 后续服务端、地图数据、音乐、字体、工具及SDK未确定 | NOT_INTRODUCED/待审计 | B02/B03/B04及G3/G6：研究时核实实际版本/数据来源及技术可用性；完整再分发/修改/署名审计在公开分发或商业化前闭合，需用户决定的方案先确认 |
本任务未发现已证实的许可冲突，亦未完成能排除冲突的全量审计；不能由此得出所有资产可自由商用、开源再分发或正式发布。G6许可门禁保持未通过。当前文档治理任务可完成，实际许可闭环仍PARTIAL。若后续发现明确侵权/不兼容、缺少必要许可或禁止分发，按AGENTS.md报告具体证据及影响并阻断相关发布，不未经用户批准更改正式许可、重制资产或重写历史。

## 7. 后续登记及发布检查
每个真实引入项持续登记资源ID、实际文件路径、上游URL、版本/commit及hash、作者/权利人、SPDX或自定义条款、实际原始许可及NOTICE路径、修改说明、用途/运行或开发范围、再分发/署名义务、核查日期、证据链接、未解决事项及责任任务。AI资产附生成工具、生成ID/日期、适用服务条款、输入来源及权利、原稿/组件hash与处理记录、用户确认范围。新未确认素材不得提交任何分支（见[AGENTS.md](AGENTS.md)、[D09](docs/art/ASSET_PIPELINE.md)）。
发布前依据[D13](docs/engineering/TEST_AND_ACCEPTANCE.md)、[D17](docs/ROADMAP.md)实际生成许可报告并对照实际发布包，检查直接/传递/捆绑/平台依赖、源代码与生成内容、所有素材、字体/音频及服务器部署分发边界，保留必要许可原文与署名、处理不兼容及缺证。G6最终复核不以本页完成代替。B01-09仅修改审计文档及相关状态/任务记录；LICENSE、源码、素材、配置、依赖、Manifest和Atlas不变。


## B02-01 地图来源许可补记（2026-12-01）
[ADR014](docs/decisions/ADR-014-HEXAGONAL_EARTH.md)提供真实来源、公开条款和阻塞证据，归入LIC-06（不新建缺口编号）。官网原创CC BY 4.0声明不覆盖第三方数据，实际源码/许可证文件404；UNEP-WCMC Holdridge限制商业及再分发（未见额外授权），HydroRIVERS v1允许商业使用但限制独立再分发且衍生产品须满足保护性许可和署名要求；Natural Earth公有领域，NOAA及NASA/GEBCO需按具体文件核对。当前未导入任何外部代码/栅格，不声称地图数据许可通过；B02-02优先核实可获取性及技术契约；LIC-06的商业/再分发审计按ADR015延后，保留PENDING_AUDIT证据状态，不作为私人研究阻塞。实质性选型变化须用户确认。

ADR014复查：研究runner临时取得Holdridge及HydroRIVERS亚洲ZIP（来源/哈希见验证记录），并通过NOAA NCEI [ETOPO 2022 ERDDAP 数据入口](https://oceanwatch.pifsc.noaa.gov/erddap/griddap/ETOPO_2022_v1_60s.html)取得60角秒局部米制高程样本。ERDDAP元数据声明数据可免费使用及再分发，保留其来源、免责声明；未将第三方数据或衍生地图提交仓库或上传artifact。仍按ADR015及LIC-06处理后续分发，非正式采用或发布审计通过。
