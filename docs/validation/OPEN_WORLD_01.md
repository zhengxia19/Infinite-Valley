# 开放世界原型实施与验证（OPEN_WORLD_01）

## 2026-12-01 当前结果（B01-10）
最新回归 [CI 46582742016 / job 142421082110](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46582742016/job/142421082110)（92403eb）：12/12原生测试、0失败，构建/Chromium成功；栅格73ms、ready689ms、跨桥922.0156、遮挡1并清零、errors=[]、29.8701FPS/p95 50ms。原B01-08证据及T矩阵状态保留，未本地重跑，不扩大正式验收范围。

### B01-08 固定证据快照
[CI 46581285269 / job 142416195489](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46581285269/job/142416195489)，对应main @ f0d07bf：原生测试12项通过（world 4、asset-review 8），0失败；npm安装、资产构建、类型检查、Vite8.4.0构建、Chromium素材交互和报告上传成功。构建163源组件/199运行组件/18配准对象/2页图集/48诊断地形区块；跨桥x=921.3904、occluded=1、errors=[]，启动608ms、35.7995FPS、p95帧间隔33.4ms，仅约2秒headless测量，不代表真机或正式D12验收。
根路径探索仍为占位图形，/?review=1为实际批准素材与人物的隔离Phaser诊断场景，非正式共享世界；两入口未统一。无lockfile、完整跨区域水路聚落、BFS出生、服务端及客户端黄金hash、多人/AI/持久化、真机、完整用户正式样片验收。G3-02/05仍PARTIAL；本次未重新运行本地测试，详见[D13逐T01–29证据矩阵](../engineering/TEST_AND_ACCEPTANCE.md)：0完整通过、9部分、19未执行、0正式失败、1待用户正式验收且前置未齐；12个原生测试及单页Chromium脚本通过仅证明实际覆盖。B01-06历史核查见[CI 46578295814](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46578295814)，不删除既有记录。

## 第一批：地表核心（2026-11-27历史记录）
以下保留当时隔离环境的实际测试范围与阻塞；其中CI待执行/依赖未安装/Phaser未运行仅是当时状态，已被上方后续CI结果更新。
本次优先实现 G3-02 可复用纯地表核心，不改变唯一正式共享世界架构。
已实现32×32 Chunk、512×512 Region常量、负坐标、固定NFC种子哈希及多尺度Simplex高度/湿度/温度场、地表分类、资源稳定ID、1格halo及8邻域mask、25区块缓存和只读预览出生点。
验证：在V8隔离环境执行同一源码擦除类型后的实现及同一测试主体，4组通过：30种子×4位置跨区边界/逆序/资源归属、1000区块缓存上限、负坐标/Unicode、坐标边界。不是Node原生测试、浏览器测试或内存实测。CI与正式运行尚待执行。
尚未完成：区域河流/道路/村庄、正式出生点BFS、权威服务器及共享增量、正式美术、客户端/服务器黄金hash。当前地表水域仅低洼地形；生成器版本仅测试预览，不可用于正式世界。G3-02尚未验收。

## 第二批：Phaser探索预览（2026-11-27历史记录）
实现32px占位地形、3×3绘制与5×5数据缓存、坐标重定位、脚底排序、玩家移动及键盘/触屏控制、失焦清理。固定种子仅预览，不允许创建正式世界，也不保存任何数据。Phaser 4.2.1、TypeScript 5.9.3、Vite 8候选；依赖尚未安装，未生成lockfile。当前执行环境DNS不可用，尚未进行TypeScript编译、Phaser运行或真实截图。已添加GitHub Actions执行Node原生测试及联网构建；CI结果待核验。所有绘图为代码生成占位图形，不是批准的美术素材。下一步：CI核验和提交lockfile、区域连续水系和道路、正式出生区可达性、真实自然样片；之后接入权威服务端。

## B02-02 宏观数据契约实查（2026-12-01）
基线[5b6fafd](https://github.com/zhengxia19/Infinite-Valley/tree/5b6fafd0422589a2ad266618901fa74c3e222c04)，隔离Linux容器Python标准库和网页读取；无项目源码/依赖/配置变化。契约见[D05](../design/WORLD_GENERATION.md)。

### 数据访问
网页实际读官网及 https://hexagonal.earth/maps/sources.json（203行）；height/manifest.json、hydrorivers/v2/manifest.json、ecology-data-v2.png、hydrorivers/v2/mobile/level-12.png工具不可访问，未取HTTP状态。HydroRIVERS原始全球/亚洲ZIP点击返回工具不支持application/zip（工具400，不证明上游HTTP400）；NASA原两资料地址重定向合并页。容器Python urllib.request.Request(url, headers={'Range':'bytes=0-31','User-Agent':'Infinite-Valley research check'})，urlopen(timeout=6)，并发8；sources.json、ecology-data-v2.png、height/manifest.json、hydrorivers/v2/manifest.json、hydrorivers/v2/mobile/level-12.png、Holdridge_Life_Zones.zip、sst.ltm.1991-2020.nc、ne_10m_bathymetry_all.zip（完整URL见D05），8/8 URLError [Errno -3] Temporary failure in name resolution，0成功、0真实数据字节。未测试用户环境，未取HTTP响应码/PNG头/hash。真实栅格下载/解码/规范化/集成BLOCKED或NOT_RUN；HE-B01/B03保留。

### 合成坐标验证（独立数学实验，不是项目测试）
实际运行Python fractions.Fraction，北朝上4×2人工栅格两行[0,10,20,30]、[40,50,60,70]。u=((lon+180)%360)*4/360−1/2，v=(90−lat)*2/180−1/2；v钳制[0,1]，经度索引mod4；双线性有理数权重、分类floor(index+1/2)。10组断言全通过：
| 检查 | 预期及实际 |
|---|---|
| 像元中心 | (-135,45)→0 |
| 经度接缝 | (-180,45)与(180,45)均15 |
| 双线性 | (-90,0)→25 |
| 分类平局 | (-90,0)最近邻→50 |
| 极点 | (-135,90)→0；(-135,-90)→40 |
| 负Chunk | -1→chunk=-1, local=31 |
| 负Region | -513→region=-2, local=511 |
| 非法纬度 | 91°拒绝 |
| 逆序 | x=-513..513的1027点，正/逆序采样字典一致 |
| 全局坐标等式 | r=-1,0,1时r*512与(r+1)*512−512同坐标采样一致；仅等式检查，非独立Region生成 |
1027点测试行：y=0；lon=-135+(2*x+1)/2048，lat=45-(2*y+1)/2048；双线性非负值按floor(value+1/2)量化单字节，按x从-513到513拼接。SHA-256：241f676dc4eb5ac797b8012cbd9f2a429534c6add0118ce38289bb075afb4c24；仅合成测试，不是外部数据hash。尺寸算术：H 233280000B/222.473MiB；E 3110400B/2.966MiB；R desktop单通道9331200B/8.899MiB、mobile 1036800B/0.989MiB。未测缓存内存、吞吐或首屏。未重跑CI/Node/Chromium，不改变D13、WORLD01–06验收状态。B02-03继续契约，G3实际数据适配仍需真实证据。


## B02-03 世界生成契约核查（2026-12-01）
基线[0116c28](https://github.com/zhengxia19/Infinite-Valley/tree/0116c285d9d8c14d113e0ab5adf4eb510a88adb6)。核对实际generator.ts、world.test.ts、client/main.ts及D05/D10/D11/D12/D25/D28。最新[CI 46591076477 / job 142448769870](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46591076477/job/142448769870)原始日志：Node22.23.5/npm10.9.9，12/12原生测试、0失败，163源/199运行/18配准/2图集/48诊断区块，Vite8.4.0、Chromium及报告上传成功；栅格77ms、ready673ms、跨桥921.1716、occluded=1、errors=[]、29.8626FPS/p95 33.4ms，短时headless。未本地重跑CI/Node/Chromium。
独立JavaScript计算（从实际seedHash函数复制同算法，不调用项目模块，不修改源码）：
- n取[-1000001,-1000000,-513,-512,-511,-33,-32,-1,0,31,32,511,512,513,1000000,1000001]，按floor除32/512及余量逆算，16/16满足n=32c+l=512r+m、0≤l<32、0≤m<512及floor(c/16)=r。两域外整数仅算术验证，不是合法地图坐标。正边缘Chunk有效1列/行、负边缘32；需实际权威边界验证。
- seedHash复算以2166136261初值，对NFC后encodeURIComponent还原UTF-8字节，Math.imul(h^byte,16777619)，最后>>>0；hello=0x4f9f2cab，e+组合重音与é均513665217。确定性探测研究字符串：state初值0x12345678，每轮依次state^=state<<13、state^=state>>>17、state^=state<<5，拼接research-与无符号8位十六进制；第120451次查得research-72520c1d、research-ae64d46d同hash 0x42446389=1111778185。该样例证明32位Seed hash不能当唯一世界身份，不证明正式功能失败；不更换现有hash或扩大正式Seed规格。
- 计算2,000,001/(60P)，P=64/128/256覆盖宽度分别520.83359375°、260.416796875°、130.2083984375°，P64/128不能覆盖完整纬度范围；P256需参考纬度及halo验证，未正式选择。四个基础数组2+1+1+1B×1024=5120B/Chunk，25条=128000B，仅理论数组体积非内存实测。
[D05](../design/WORLD_GENERATION.md)新增执行契约，原规则保留。以上非真实地图样本、独立Region、跨端golden、并发或权威生命周期测试，不改变正式T状态。B02-02外部数据获取受阻仍保留，本轮未重新请求。下一步B02-04自然地形契约。


## B02-04 自然地形契约核查（2026-12-01）
基线[ba67b7b](https://github.com/zhengxia19/Infinite-Valley/tree/ba67b7bc5a4c09843e5c07f5eae08dace6550f38)，实际generator.ts、terrain-stitch.mjs、asset-review-core.mjs、world.test.ts、asset-review.test.mjs、历史terrain_test.mjs与D05/D03/D06/D08/D25核查。最新[CI 46594489896/job 142460112483](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46594489896/job/142460112483)原始日志12/12测试、0失败，163源/199运行/18配准/2图集/48诊断区块，Vite8.4.0，Chromium及报告上传成功；栅格72ms、ready577ms、跨桥920.1188、occluded=1、errors=[]、39.9401FPS/p95 33.4ms（短时headless，不是正式性能）。未本地重跑。

独立JavaScript合成有限拓扑诊断（非项目代码/正式算法）：30个整数Seed 0..29，每个7×7 Region，坐标x/y均-3..3；四邻接，试验mix(s,x,y,k): h=s^Math.imul(x,0x9e3779b1)^Math.imul(y,0x85ebca77)^k; h=Math.imul(h^(h>>>16),0x7feb352d); return (h^(h>>>15))>>>0。秩(mix(s,x,y,17)%8,x,y)，数值字典序；每点选择域内严格更小秩的最小邻居，否则无出边。各共边排序(a,b)，轴x或y；若任一端next指向另一端才启用端口，h=mix(s,a.x,a.y,轴x?101:103)，center=16+h%480，w=3+2*((h>>>12)%3)；端口记录有序key、轴、center/w、from/to、正法向。分别port(s,a,b)与port(s,b,a)独立计算JSON比较；两侧各自遍历k=0..511，abs(k-center)<=(w-1)/2生成直线跨边带索引，核对匹配、宽度与范围。每个点追踪next，检查不重复、秩严格下降；同高破平统计仅首边，终点统计仅起点无出边。
| 合成核查 | 实际结果 |
|---|---:|
| 30 Seed×84条共边 | 2520 |
| 有效端口及两侧水格带匹配 | 1138/1138 |
| 30 Seed×49起点路径 | 1470 |
| 起始同高破平 | 96 |
| 无出边起点（合成终点） | 332 |
| 最长路径步数 | 6 |
| 失败 | 0 |
此仅有限域候选秩/端口/直带算术，未实现真正Region内部水路、湖泊、曲线平滑、距离场、双端golden或真实自然地图，不证明无内陆断头河/可达性/画面效果。合成参数不锁定。实际原型A03仍是两诊断布局整图/分片98304像素一致，历史V3报告非本轮重跑。真实外部数据下载阻塞沿用B02-02记录，本轮未重试。不改变正式T/ART/PERF验收状态。下一项B02-05。

## B02-05 村庄道路契约核查（2026-12-01）

固定基线 [8b210cf](https://github.com/zhengxia19/Infinite-Valley/tree/8b210cff004261423e10b6912b2195aff92ccfd6)；读取D05及D06/D07/D08/D25、generator.ts、asset-review-core.mjs。原型固定四桥、五建筑、水车和局部碰撞不是程序化Region。独立JS运行于工具隔离V8环境（非仓库项目测试）：合成Region坐标[-2,2]两轴，Seed 1–30；h(a,b,s)=(imul(a,73856093)^imul(b,19349663)^imul(s,83492791)) xor 自身无符号右移16位，取uint32。相邻边按数值坐标排序，h输入为两端坐标和；候选存在h%3=0，偏移2+h%12（仅合成值）。候选锚点为x*8+h(x,y,s)%4、y*8+h(y,x,s)%4，优先级h(x,y,s)，固定坐标破平；两锚点两轴差均<10为重叠，直接更高优先级候选存在则淘汰（不递归）。检查顺序/逆序一致与胜者互不重叠。BFS合成12×7格，x=5,6为水列，出生(1,3)、目标(10,3)，四邻，桥覆盖(5,3)/(6,3)；断桥、无桥、目标阻挡、入口(4,3)阻挡为负例。结果：30 Seed×5×5 合成Region，1200条共边正反复算、1371对重叠候选、152个胜出候选、30次逆序胜者集合比对，另5个固定栅格BFS（连续桥面:可达；断桥:不可达；无桥:不可达；入口阻断:不可达；桥入口阻断:不可达），0失败。

限制：候选矩形/偏移/hash只是算术示例；未测试实际模板、正式halo/双端、Region内部寻路、水车、跨区碰撞、原出生100/256资源交易、视觉或负载。未证明任意Seed可生成完整合法世界。基线[CI 46601275295/job 142482799143](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46601275295/job/142482799143)状态success，npm test/build/Chromium和上传步骤成功；本轮未读原始详细日志或本地重跑，不推断新增测试数量或FPS。真实外部数据阻塞未重试；原正式验收不变。[D05总纲](../design/WORLD_GENERATION.md)及[村庄道路契约](../design/WORLD_SETTLEMENTS.md)。下一项B02-06。

## B02-06 地形素材契约核查（2026-12-01）

固定基线 [a7a49ce](https://github.com/zhengxia19/Infinite-Valley/tree/a7a49ce456a8744d1c2ef3c103804f3bf2f6eeee)；读取原Git blob cf9b25f7fb7a5766c9d245cbdd2f6f5b7ccd3a0f批准HTML的sources JSON，按build.mjs的陆地名+单数字后缀正则统计，核查PNG签名/IHDR头前33字节，64个32×32、bit depth 8、color type 6，未解码全像素、未下载ZIP或复算SHA。实际water/shallow读取V3路径（源码核实）。独立工具V8算术：遍历0–255，保留N/E/S/W和两邻边成立的角，验证幂等及低4bit不变，合法47种；12材质（含water）四格有序12^4=20736种，每种u/v取0,.25,.5,.75,1，合并同材质权重、检查[0,1]及总和误差<=1e-12。全局合成像素函数按32/12px轴混合、96/32px宏观网格、源码hash/正模镜像思想；材质=h(tx,ty,s)%12，颜色=(material*17+h(gx,gy,s)%6*5+mirror(x+((h>>>8)&63),32)+mirror(y+((h>>>16)&63),32))%256，按两级四格权重相乘求和取整；Seed 1/2/2701，在(-1056,-1056),(-32,-32),(992,992),(16352,16352)各64²整图与4个32²分片逐像素对照。结果：163个源ID、64个陆地PNG头（32×32、8bit RGBA）；256种原始邻域mask规范化为47种合法mask；518400组12材质四格权重组合（含水，5×5权重网格）归一且非负；49152个合成像素整图/分片一致，0失败。

限制：合成函数独立按全局坐标求值，未调用项目renderTerrain、未模拟真实halo缓存/独立Region或真实水域距离场，不代表实际像素接缝/视觉效果。现有项目A03历史98304实际纹理像素对比仍有效原范围；本轮未本地运行项目测试。固定基线[CI 46607026138/job 142502285194](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46607026138/job/142502285194)已完成success，npm test/build/Chromium/报告上传步骤success；未读取原始详细日志，不新增FPS/测试数量断言。外部快照未取、未重试。原正式验收不变；[材质契约](../design/WORLD_MATERIALS.md)。下一项B02-07。

## B02-07 世界渲染契约核查（2026-12-01）

固定基线 [edb6dbc](https://github.com/zhengxia19/Infinite-Valley/tree/edb6dbc44a29069a5bcf7c12137f898db1aaf8aa)；直接读取main.ts/asset-review.ts/asset-review-core.mjs/图集构建/browser-test及D03/D04/D05/D10/D12。独立工具V8数学模型：两轴坐标各取[-1000000,-999999,-513,-512,-33,-32,-1,0,1,31,32,511,512,999999,1000000]，角色中心+.5Tile，原点floor(coord/32)*32，局部px=(global-O)*32；zoom 1/2/3，960×640中心相机，逆变换误差<1e-9 Tile。重定位同时移动原点(+32,-32)Tile检查1024px差值。排序样本6部件（tree:a主体/前景、tree:b、player:1同Y=0，bridge后/前栏Y=-1/1），按Y-origin、固定字符串序ID、part排序，5原点×6循环移位逆序输入对照。小引用模型一个跨区building被A/B引用，重复B不增、移A不释放、移B释放一次、重复移不重复释放；令牌{epoch:2,request:7,revision:9,asset:3}完整匹配接受，各字段单独过期拒绝。结果：675组相机坐标逆变换（15×15坐标×3缩放）、225组重定位差值、30组同Y排序/重定位与加载顺序对照、9组引用与过期令牌断言，共939项，0失败。

理论预算：RGBA8无mipmap/单份，1024²×4=4MiB；9/25/49块36/100/196MiB；256²×4=0.25MiB，48张=12MiB，2×1024²图集=8MiB，共20MiB未计人物/其他纹理/CPU副本/驱动；2048²=16MiB。现有review速度0.12px/ms=120px/s，D06 4×32=128px/s，现状不当正式值。以上不是实际GPU内存、Phaser相机矩阵、真实设备、跨区碰撞、网络或缓存测试。固定基线[CI 46609020961/job 142509135394](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46609020961/job/142509135394)已完成success，npm test/build/Chromium/上传步骤成功，未读取详细日志/本地重跑，不新增FPS或测试数。真实外部数据阻塞未重试。原正式验收不变；[世界渲染契约](../engineering/WORLD_RENDERING.md)。下一项B02-08。

## B02-08 集成规划与B02文档收口核查（2026-12-01）

固定基线 [c26bd53](https://github.com/zhengxia19/Infinite-Valley/tree/c26bd531de748164bba92780234dcff986df3497)；通过GitHub main历史及递归Git树对照B01-10 1055749（树76cc849c20611538c263f2b393e121afb05a5741），逐路径/blob检查变更范围及七份新增文档、D05五子契约与WORLD_RENDERING入口、D17原G3依赖和D13现有验收状态。与B01-10固定Git树76cc849c20611538c263f2b393e121afb05a5741对照，B02-08交付范围合计29份变更Markdown（含新增7份），无删除、无非Markdown变更；B02-01至07与ADR015共8个既有提交，加本次为9个提交。53份现存Markdown，4份原专项待建，预计57份。 B02-08仅规划，不执行新算法/实际游戏测试。基线[CI 46612048467/job 142519522238](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46612048467/job/142519522238)状态success，npm test/build/Chromium/报告上传步骤成功；未读取详细日志或本地重跑，不新增测试数/FPS断言。真实外部地理数据未获取、本轮未重试，保留ADR014/015研究及正式采用门禁。原正式验收状态不变。[实施规划](../engineering/WORLD_RENDERING.md#9-b02-08-集成与验收实施规划)、[治理台账](../DOCUMENTATION_UPGRADE_PLAN.md)。下一项B03-01。

## 宏观数据获取独立复查（2026-12-01）
基线 d5074401bfd8988930399df37d7946575bab26c7。用户确认优先复用上游加工数据。网页复读官网及sources.json成功，两manifest仍不可读。隔离容器8次Range访问全因DNS Errno -3失败；未取得HTTP状态，不证明数据缺失。新增 `tools/geography/probe_hexagonal.py`，Python标准库，执行 `python3 tools/geography/probe_hexagonal.py --self-test` 通过5项合成检查（JSON对象、PNG头、三种拒绝案例）；直接执行7个完整GET探测均DNS Errno -3失败、退出1。脚本限3并发、单响应最多64MiB/JSON 1MiB、20秒socket超时，仅输出元数据与哈希，不存储或发布原始载荷；HEADER_OK仅指PNG签名/IHDR尺寸检查，不代表完整解码。独立 `.github/workflows/geography-research.yml` 仅在研究路径变更或手动触发时运行，不修改游戏CI；其远端实测尚待读取。高度分片文件名/范围仍需manifest确认，未下载真实高度数据。没有替换数据、生成器、素材或正式世界；HE-B01/B03保持BLOCKED，HE-B04未运行，HE-B05正式采用待确认。B02文档完成状态和G3正式门禁不变。

远端实际结果：[CI 46678804132/job 142754066810](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46678804132/job/142754066810)（4893338），5项合成检查成功；sources、height manifest、river manifest均HTTP 200、JSON对象解析成功，长度11205/625/6982字节，SHA-256分别为16f444463463773aecb0039af8c91306a6d411a5d30d51f6c1b76aaeaf94dd32、c9b6cf62e0cbd7d139ac304fcaa3363a9951d47b5cfc2bc603301a13580e038f、13add5180dcf7c1b48685bf8cae1239f5911765b56a770ceea97b37f16793494；生态、mobile/desktop level12、continents四个PNG地址HTTP 404。研究CI失败（退出1），证明GitHub联网可用但旧地址缺失，不证明所有实际清单内文件缺失。新增--discover从实际manifest提取同站PNG URL并进行最多32项64字节探测，另探测Holdridge原ZIP、HydroRIVERS亚洲ZIP、NOAA ETOPO 2022 60秒GeoTIFF（候选米制高程，非H等价快照）；独立本地合成URL过滤检查通过，未取得远端本轮探测结果。仅签名及头部检查，不宣称下载/解码或快照完成；不选择或导入替代数据。
第二轮[CI 46679208963/job 142755547193](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46679208963/job/142755547193)（3d2269f）重复首轮3 JSON成功及4 PNG 404；H实际清单确认overview 5400×2700、tile 7200×5400、gutter 1，六分片及overview均404。R清单声明R=距离/名义半径×64（255外部）、G=名义像素宽×64、B保留；脚本把站点根相对`maps/...`误拼到manifest目录，24项河流结果无效，不能据此否决。已修正根路径解析并增加合成测试。三原始入口均HTTP 206且首64字节魔数正确，Content-Range总长分别Holdridge ZIP 2371188、HydroRIVERS亚洲ZIP 90510995、ETOPO GeoTIFF 465969062字节；不是完整下载。新增--originals在临时研究runner内校验完整两ZIP的CRC及Shapefile头、获取并解析NOAA ERDDAP 44–45°N/8–9°E局部米制高程CSV，只记录hash/元数据及范围，不保存或上传原始/派生文件；本地新增3项合成检查通过，未取得第三轮CI结果。H候选不是原灰度等价快照，R/E原始数据也须建立独立规范化/版本，不改正式地图。
第三轮[CI 46679565717/job 142756832571](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46679565717/job/142756832571)（513f13f）原始日志：8项合成检查成功；修正根相对URL后H 7项、R 24项全部404，E/continents亦404，三JSON继续200；整体研究workflow失败是加工数据GET退出1，后续--discover及--originals步骤成功。实际完整样本：

| 来源 | 实际字节/结果 | SHA-256 |
|---|---|---|
| Holdridge ZIP | 2371188；11文件，解压总4411161B，CRC全通过；holdridge.shp类型5、含TIFF | cfe22ba3476fee4dd785ba9430691dd22d2b4d9a645b78316ea8494169fc2bf1 |
| HydroRIVERS 亚洲ZIP | 90510995；7文件，解压总378833273B，CRC全通过；HydroRIVERS_v10_as.shp类型3 | 29780b0a75f90024f22e7e2029e5e3045f7325cda0528db65c5cc4c864b98525 |
| ETOPO 60角秒局部CSV | 164898；61×61=3721点，无非有限值、缺失标记或重复点；纬44.008333333333326–45.008333333333326°，经8.008333333333326–9.008333333333326°，高程−1943.5至1360.4873m | be914ff66a70c31f3b93e2e2422999fd5c3bfd3612c25dcdfea60a8bf2e69f0b |

局限：原始样本仅runner临时内存，未持久化或上传；ZIP验证不等于解析全部矢量、CRS、流量及分类；ETOPO仅区域样本，亚洲河网与该欧洲DEM不同域，不构成完整联合样本；原始数据入口成功不能替代规范化、生成器/Phaser集成与正式验收。当前阶段研究源获取PARTIAL、原加工栅格BLOCKED、正式采用仍待验证及确认。无游戏算法或素材变更，未重跑本地游戏测试；本轮游戏CI状态未完成，不宣称通过。
