# 美术资产目录与验收状态

## 当前状态（2026-12-01，B01-06）
历史状态全文见[固定原目录](https://github.com/zhengxia19/Infinite-Valley/blob/747ea902702a8ea1238b1f89a8b17047f92cf615/docs/art/ASSET_CATALOG.md#当前状态2026-12-01b01-06)；以下B03-01为当前库存快照，原确认及历史章节保留，不扩大批准范围。

## B03-01 全仓素材盘点（2026-12-02）

**基线与口径**：[main @ aeb6ac0](https://github.com/zhengxia19/Infinite-Valley/tree/aeb6ac0f85debdab5e46b1adebc99fc074cd3ed1)，完整Git树未截断，274文件、176个assets/文件、160独立PNG（assets内157，工具预览3）、3 JPG、4 SVG、1组件ZIP、1含源组件的批准HTML；index.html是程序入口而非美术资产。原始数据研究样本、运行生成目录和历史会话交付包不计为已归档美术资产。文件数、逻辑ID、动画帧、组合变体、派生组件及运行纹理分别计数，不相加得出正式资产数或覆盖率。

### 物理库存与批准边界

| 固定基线目录/文件 | 实存 | 视觉/归档状态 | 运行引用和剩余事项 |
|---|---:|---|---|
| [environment_v1](../../assets/candidates/environment_v1/) | 34组件PNG+2预览PNG；1清单、1脚本 | 历史裁切候选，不是本次批准 | 正式运行不得静默采用；历史terrain-stitch引用需与正式来源分离 |
| [environment_layers_v1](../../assets/derived/environment_layers_v1/) | 13对象、30层PNG及1清单 | 可见像素派生候选 | 历史V3组合验证；不能恢复隐藏面，不当正式新资产 |
| [masters_v1](../../assets/source/environment/masters_v1/) | 5母版PNG | 历史原稿确认、已归档 | 首张主风格场景原PNG未完整归档；母版不等于运行组件 |
| [water_v3](../../assets/source/environment/water_v3/) | 14 PNG | 历史视觉批准、已归档 | 实际build只读取water_deep、water_shallow；其余岸线/泡沫/波纹/水生物等不等于已集成 |
| [rocks_v3](../../assets/source/environment/rocks_v3/) | 12 PNG | 历史视觉批准、已归档 | 不见当前build直接读取；矿石/石块等正式游戏状态未验收 |
| [environment_v4](../../assets/source/environment/environment_v4/) | 23 PNG；6草地纹理可拆54子块 | 历史视觉批准；组合未通过 | 6草、6菌、4大型岩、7建筑桥梁；54子块为清单派生帧，不是额外PNG；不见当前build直接读取 |
| [五组重制母版](../../assets/source/environment/approved_components_v1/masters/) | 5 PNG、1母版清单 | 树木为用户确认重制版，其余四组确认；原图归档 | 5项文件长度与清单一致；本次未重算大母版SHA-256 |
| [components.zip](../../assets/source/environment/approved_components_v1/components.zip) / [批准HTML](../../tools/art/approved_components_v1/approved_review.html) | 163唯一源ID，两种容器保存相同字节 | 用户历史实时Canvas确认；已归档 | 本次逐条ZIP/HTML字节、CRC及PNG头检查通过；不扩大至正式Phaser样片 |
| [V2女](../../assets/source/characters/character_v2/female/) / [V2男](../../assets/source/characters/character_v2/male/) | 各14PNG+1atlas，共28PNG、96逻辑帧 | 视觉确认、归档；6类同轮廓换色及帽子 | build只拷贝男default.png；女、换装层未接入此入口；原始生成/处理完整包仍缺证 |
| [农事动作](../../assets/source/characters/farming_actions_v1/) | 2原稿+2动作图集PNG；2atlas、1validation、1脚本 | 原稿历史批准，裁切为运行候选 | 共96帧（男女各48）、24动画；64×80扩展画布非新人物显示规格；工具烘焙、未独立分层/正式集成 |
| [placement_v1预览](../../tools/art/placement_v1/previews/) / [v2预览](../../tools/art/placement_v2/previews/) / [v3预览](../../tools/art/placement_v3/previews/) | 3 JPG、4 SVG、3 PNG | 历史组合诊断证据 | 不是新素材或正式实时验收，不计入可用资产覆盖 |

资产目录内其他19文件为7 README、9 JSON、2 Python、1 ZIP（157 PNG之外）；所有文件的实际路径、Git blob SHA与长度由[固定树](https://github.com/zhengxia19/Infinite-Valley/tree/aeb6ac0f85debdab5e46b1adebc99fc074cd3ed1/assets)核查，不另抄整份机器清单。V2候选根目录仅有历史迁移README；当前不存在独立作物候选目录。既有A01–A14大类表见下文；具体需求见[ASSET_REQUIREMENTS](ASSET_REQUIREMENTS.md)；逐ID实际批准状态及生产批次留B03-03至09，不把候选或历史母版当成需求已覆盖。

### 批准组件源ID（以实际HTML sources与ZIP为准）

| 组 | ID范围/组成 | 数量 |
|---|---|---:|
| 陆地/地基 | grass、dirt、wet_dirt、wetland、sand、forest、hill、stone、brick、yard 各0–5；foundation0–3 | 64 |
| 建筑及附件 | cottage/shop/mill/market/tower 各整图、_base、_roof；wheel、door、window、step、crate | 20 |
| 模块化桥 | wood/rope/stone/garden 各_example、_deck、_rail、_pier | 16 |
| 围栏及道具 | fence、fence2、wall、wall2、gate_closed、gate_open、gate_stone、wood_steps、stone_steps、sign、notice、lamp、barrel、flowers、box、flowerbed、bench | 17 |
| 四季树 | oak/pine/birch/willow × spring/summer/autumn/winter，各整图、_trunk；13个_canopy（oak/birch/willow winter无独立canopy） | 45 |
| 水纹 | water（源组件存在；运行水纹使用V3） | 1 |
| 合计 | 163唯一ID；全部PNG头为8bit RGBA，64陆地与water为32×32 | 163 |

### 运行资产与实际覆盖

[build.mjs](../../tools/art/approved_components_v1/build.mjs) 使用 [archive.mjs](../../tools/art/approved_components_v1/archive.mjs) 从批准ZIP读取163个PNG、清理透明边，5建筑+13有树冠季节对象配准，增加36上下层；合计199运行sprite记录（不是199新批准源资产）。生成2张1024px图集及其JSON、两固定布局48张256px地形分片、男角色actor.png、运行manifest.json；运行目录public/asset-review/与dist/由构建产生、不入Git。现行素材预览 [asset-review.ts](../../src/client/asset-review.ts) 加载两页图集、地形分片、男角色及场景manifest，季节切换针对树木；[main.ts](../../src/client/main.ts) 根路径仍为占位探索。既有[CI](https://github.com/zhengxia19/Infinite-Valley/actions/runs/46582742016/job/142421082110)记录163源/199运行/18配准/2页/48分片与浏览器局部交互成功，本次仅复核源码和归档，不重新构建或运行浏览器，不把图集加载当全部状态实际展示或用户正式验收。

### 本轮直接核验与证据边界

- 135次清单路径/元数据核对（122唯一文件，0异常）：5母版路径及长度；34候选文件；13派生对象源文件及30层的Git blob SHA；23 V4的Git blob SHA；四atlas的实际图片及V2分层/帽子路径。候选/母版SHA-256为原清单记录，本次未逐张解码或重算；Git blob SHA与SHA-256不可混用。
- 四atlas均48帧，V2各8动画、农事各12动画；合计192帧引用、40动画，缺引用0，按各自meta.size核对越界0；仅元数据检查，不等于每张PNG像素与姿势/动画合格。
- 实际读取批准HTML blob cf9b25f7fb7a5766c9d245cbdd2f6f5b7ccd3a0f及组件ZIP blob 810da7bfb3482b8050d2f703fc1b0d90bb28d6f3（1,415,543字节），独立解析ZIP末尾/中央目录及本地头，163条stored记录、163唯一ID、与HTML内嵌PNG逐字节一致且每条CRC32一致，0异常；另检查全部163 PNG签名及IHDR。未重跑archive.mjs或完整PNG像素解码。
- 现有缺证/待实施：两组主视觉历史原始参考未完整归档、V2原始制作包、早期V3/V4完整母版、隐藏面配准/冬季无叶枝条及桥栏、全状态地形/道路/水体/人物动作等；A07–A14尚无完整正式资产集，逐需求缺口映射见[ASSET_REQUIREMENTS](ASSET_REQUIREMENTS.md)。不得将历史候选、新素材、图集加载或原稿确认等同正式视觉/技术/集成验收。

**B03-01结论：DONE（库存与来源/运行引用核查）**。本项不生产或修改资产，不替代B03-02需求分解、B03-05逐资产确认台账或B03-09完整性验收；不改变D09、ART01–05及G3门禁。历史批准原范围保留，下列原有大类与历史记录仅作上下文。

2026-11-27。区分原稿视觉确认、裁切候选、实际引擎验收；不把原稿或自动技术检查认作生产完成。按用户批准的自主生成路线，LPC仅供流程研究，不引入其图片。32px地表、48×64px人物及原有两组视觉方向不变。

| 编号 | 类别 | 原稿/候选 | 仓库位置 | 下一步 |
|---|---|---|---|---|
| A01 | 地表 | 原稿已确认；8基础纹理候选 | masters_v1/a01_terrain.png；environment_v1/sprites | 各材质交界和角落、变体间接缝 |
| A02 | 水体河岸 | 原稿已确认；4水纹候选 | masters_v1/a02_water.png；environment_v1/sprites | 岸线自动拼接、水流及瀑布动画 |
| A03 | 树木 | 原稿已确认；5精灵候选 | masters_v1/a03_trees.png；environment_v1/sprites | 四季、树冠树干遮挡、资源状态 |
| A04 | 自然装饰 | 原稿已确认；9精灵候选 | masters_v1/a04_props.png；environment_v1/sprites | 更多变体、足迹、资源状态 |
| A05 | 建筑道路 | 原稿已确认；7精灵及1道路纹理候选 | masters_v1/a05_buildings.png；environment_v1/sprites | 屋顶遮挡、桥向、路口及碰撞 |
| A06 | 玩家/AI人物 | 男女基础V2已视觉验收，农事三动作原稿已确认 | assets/source/characters/character_v2、farming_actions_v1 | 裁切农事动作再验收；更多动作、真正换装、引擎集成 |
| A07 | NPC | 概念风格已确认 | 未入库 | 职业及独立动作 |
| A08 | 农作物 | 待制作 | — | 16种及生长阶段 |
| A09 | 动物 | 待制作 | — | 动作、方向 |
| A10 | 家具室内 | 待制作 | — | 层级、足迹 |
| A11 | 物品工具 | 待制作 | — | 图标与工具动作层 |
| A12 | 环境特效 | 待制作 | — | 水、天气、昼夜 |
| A13 | 游戏UI | 待制作 | — | 双端与双语 |
| A14 | 音频 | 待制作 | — | 生成与授权登记 |

masters_v1 = assets/source/environment/masters_v1；environment_v1 = assets/candidates/environment_v1。候选34张PNG（13底纹+21精灵），另2张实际离线预览、提取脚本、manifest。单图块重复时对边相等不保证任意变体混合或跨材质无缝。锚点和比例初值未验收；场景为人工布置的素材诊断，不是程序化生成或引擎截图。五组母版原字节归档；首张风格场景原PNG未能通过传输，保留在交付ZIP。后续所有素材需用户视觉确认再转正式运行资产。不得宣称G3视觉门禁完成。


## V3视觉确认与V4改进（2026-11-27）
- A02 水体：用户明确确认V3，14张裁切PNG逐字节归档至 `assets/source/environment/water_v3/`；后续保持原样。正式32px自动拼接、动画、碰撞和引擎验证仍待完成。
- A04 岩石：用户确认V3并要求进一步精美化、增加更大岩石；12张已有PNG归档至 `assets/source/environment/rocks_v3/`，不废弃。V4新增巨石、岩群、阶梯岩壁、尖峰岩体待验收。
- A01 草地、A04 蘑菇、A05 建筑和桥梁：用户指出单调，重做。V4六种草地96px组合纹理（3×3的32px组件）、六种菌群、四种大型岩体已离线组合；建筑桥梁候选取自独立展示小样，原始分辨率不足，不能当作正式资产。新增素材尚未批准、不在正式目录。
- 交付规范：每批以实际独立PNG拼合景观、局部放大和实际素材清单验收，不用AI生成整幅图代替；除非用户明确要求，不提供下载包。批准素材再入正式仓库，保留原稿及处理记录；当前离线景观不等同引擎验收。


## V4验收更新（2026-11-27）
用户确认本轮草地、菌群、大型岩体、建筑及桥梁素材视觉通过；指出建筑与桥梁组合不正确。23张实际PNG入库至 `assets/source/environment/environment_v4/`，6个草地96px纹理可按manifest无损拆分54个32px子块（已实际逐像素核对），不重复保存。已有水体与岩石维持V3。原先V4待验收描述为历史记录；场景组合、自动拼接、碰撞及高精度建筑桥梁重制尚未通过，不计入G3引擎门禁。参见 [ENVIRONMENT_PLACEMENT.md](ENVIRONMENT_PLACEMENT.md)。


## 环境组件新批次视觉确认（2026-11-27）
用户确认本轮五组母版中的地形纹理及建筑地面、高精度独立分层建筑、模块化桥梁及护栏、围栏/围栏门/台阶/道路附属组件；树木因精细度不足未获批准，另行重制。确认的是母版视觉，不是正式运行素材或实际场景验收。不得覆盖已批准的V3/V4资产。原图在生成会话中，尚未将PNG二进制上传至仓库；下列SHA-256为实际文件字节计算值，拟归档名仅为计划。

| 拟归档名 | 生成ID | 原图尺寸 | SHA-256 | 状态 |
|---|---|---|---|---|
| terrain_ground.png | cea09422-4799-4322-826c-591d1501b20f | 1448×1086 | c9521d2b8ea7ce0b884403d16fce6a6de1f75a89715c93b4b398b9b495370622 | 母版视觉已确认 |
| building_components.png | 17dbe840-3a4d-429f-b739-ad490120a520 | 1448×1086 | c0f237dc220d761c467966b2ed2338e6b4e3b221b5f3da83ecaa08fd4a90ddcc | 母版视觉已确认 |
| bridge_modules.png | 6be6ecc0-6c28-4f33-bd50-61be6ca4ac04 | 1448×1086 | 246ae11612f9aa55150bb014fc011762b5d15f96590466173c4966464143af97 | 母版视觉已确认 |
| fences_and_props.png | 375eae05-6a9e-4085-84f8-d9b842e93847 | 1448×1086 | ff3e2433bb8f8c6c0028e2d74e1fa9a1d1d98fb0fcd67a1209ef8964fd64adfc | 母版视觉已确认 |
| trees_initial.png | 069bb721-d19d-48cf-8706-285e62fb0cb8 | 1448×1086 | f4c51e5dd620116e5ec598d30f6084bb1bd33b34c2cb39fe9181fa8109799378 | 精细度未通过，不作为正式资产 |

后续：原图归档，逐个组件裁切及透明边缘清理，校准32px地块和48×64人物比例；建筑屋顶与主体、桥面与栏杆、树干与树冠必须验证实际重组而非仅原稿展示。建筑图集中尚无柴房专用独立母版；不得标为完成。树木新版待用户确认，尤其独立完整枝干与树冠的像素配准、四季一致锚点及遮挡效果。验证后以实际PNG组合输出村庄/自然景观；不得把AI整图当作引擎验收。

## 实时验收口径更新（2026-11-27）
用户明确要求后续所有生成素材必须拼接成完整的实时交互渲染场景再交付确认，禁止用图片、图集或静态合成图验收。本目录过去的原稿/视觉确认是历史记录，不代表实时场景验收。当前四组已确认母版保留、无需重新生成；树木重制尚待实时确认。五组均需裁切、配准、入库候选资产、实际 Phaser 场景组合及交互测试，再由用户操作确认。详见 [D09](ASSET_PIPELINE.md)。本次仅更新规则，不新增PNG或声称实时预览已完成。

## 五组环境组件用户确认（2026-11-27）
用户在收到 `Infinite_Valley_Live_Asset_Review.html`（SHA-256 `9d41d52e73985f3fbfcef68c8a02f8c17cabcb0c4e7432e09ed1c877e73c10df`）两场景、163组件的实时Canvas诊断预览后，明确确认本轮素材。地形纹理及建筑地面、高精度分层建筑、模块化桥梁及护栏、四季树木及独立树冠树干、围栏/围栏门/台阶/道路附属组件均记为用户视觉确认通过，保留该版，不再重复生成。树木确认版为生成ID b0e623c8-694c-4c35-8452-cf13626505dd 的母版（实际文件SHA-256 c680272241bfa2bb5e1f2de3ab8cc67a8115adcce74ecca75179896ab3db3ff0），替代未确认的初版树木用于本批后续实施。其余树木生成变体未纳入本次确认。
此确认不等同 D09 正式引擎门禁通过；尚须归档实际原稿及组件、完善配准/透明边缘/地形接缝、接入Phaser、完成真实角色通行碰撞和遮挡及性能测试。未覆盖的组件不推定已测试。PNG与HTML仍未上传仓库；本次仅提交用户确认记录，既有正式资产未修改。详见 [ENVIRONMENT_PLACEMENT.md](ENVIRONMENT_PLACEMENT.md)。

## 五组环境素材技术集成更新（2026-11-27）
- 163个用户已确认的裁切PNG原字节正式归档于 `assets/source/environment/approved_components_v1/components.zip`，文件为仓库内部源资产，不是用户交付下载包。保留已提交的 `tools/art/approved_components_v1/approved_review.html` 作为不可变确认证据；构建逐文件比较两个来源的实际PNG字节，任何差异失败。未重新生成、修改已确认的原始PNG或替换V3水体。
- 运行素材自动构建199个组件，含18种对象的36张上下遮挡层、2张1024×1024图集（2px扩边）、48个256px地形区块及已批准人物。生成产物不重复提交，运行预览路径 `/?review=1`；Phaser浏览器测试已通过，详见环境实施记录。
- 五张完整生成母版在当前会话中逐字节重新校验，精确字节数、SHA-256、生成ID、计划文件名记录于 `assets/source/environment/approved_components_v1/masters_manifest.json`。本次未能从隔离的本地容器向GitHub传输这五张大PNG原文件，不能把163张裁切PNG归档等同母版归档。初版未确认树木不纳入正式资产。
- 原视觉确认有效；自动配准隐藏面仍近似、尚未覆盖全部原稿元素及每一资产ID的实际场景状态；真实硬件性能、所有图层视觉精修和共享世界正式集成未完成。禁止标记D09/G3最终门禁通过。

## 五组母版原图归档（2026-11-27）
五张用户视觉确认的完整母版PNG已按原字节无损归档至 `assets/source/environment/approved_components_v1/masters/`：`terrain_ground.png`、`building_components.png`、`bridge_modules.png`、`trees_refined.png`、`fences_and_props.png`。逐文件SHA-256与字节数同交付包SHA256SUMS.txt及 `masters_manifest.json` 既有记录逐一核验一致，树木使用已确认重制版（生成ID b0e623c8-694c-4c35-8452-cf13626505dd），未纳入未确认初版树木。未重新生成、裁切、压缩或重新编码，未使用Git LFS；163个裁切组件（components.zip）归档保持不变。母版归档完成不等同D09/G3正式引擎门禁通过：配准与透明边缘精修、地形接缝、实际Phaser场景验收、真实角色通行碰撞遮挡及真机性能仍未完成。

## B02-06 地表映射核对（2026-12-01）

实际批准HTML原Git blob内163源ID，64个陆地32×32、8bit RGBA PNG头已核，10组各6变体、foundation4；现行build使用原V3 water_deep/water_shallow，ZIP内water不是现行水面来源。逐材质ID、语义、覆盖及缺失见[D05材质契约](../design/WORLD_MATERIALS.md)；B03负责完整逐资产库存、确认/集成/验收台账。此次未解码源图全像素、未复算ZIP/母版SHA，未生成/替换素材，不扩大用户确认范围。
