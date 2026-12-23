---
name: muta-millennium
name_ar: "Muta Millennium"
name_zh: 木塔千年 · AGH 展品复现
description_ar: "أنشئ أو أعد إنتاج أو خصّص إضافة AGH «Muta Millennium» (باغودا Yingxian الخشبية) — معرض معماري ثلاثي الأبعاد تفاعلي بسبعة فصول. استخدمه عندما يطلب المستخدم صراحة بناء أو إعادة إنتاج عرض Muta Millennium الرسمي؛ ولا تعمّمه على مبانٍ أخرى."
description: Generate, reproduce, or customize the "Muta Millennium" (Yingxian Wooden Pagoda) AGH plugin—a seven-chapter interactive 3D architectural exhibit. Use when the user explicitly asks to build or reproduce the official Muta Millennium showcase; do not generalize to other buildings.
description_zh: 生成、复现或个性化修改「木塔千年」AGH 插件（应县木塔、佛宫寺释迦塔的七章交互式三维结构展品）。用于用户明确要求制作木塔千年或复现此官方案例；不泛化为其他建筑或普通历史问答。
category: creative
category_name: Design & Creative
category_name_zh: 设计创意
category_name_ar: "التصميم والإبداع"
author: agnes
version: "0.1.2"
tags:
  - 3d
  - architecture
  - yingxian-wooden-pagoda
  - threejs
  - agh
  - plugin
examples:
  - "Build the Muta Millennium 3D plugin"
  - "Customize the text and color theme of the Muta Millennium plugin"
examples_zh:
  - "帮我制作一个木塔千年插件"
  - "把木塔千年插件的文案和配色微调一下"
examples_ar:
  - "ابنِ إضافة Muta Millennium ثلاثية الأبعاد"
  - "خصّص نص وسمة ألوان إضافة Muta Millennium"
---

# 木塔千年 · AGH 精品案例

目标：复现已确认的木塔千年 v1.0.0 插件，保留 v0.5 原型的完整精细三维模型、七章连续空间导览、结构拆解和真实交互。默认不重新生成 HTML、模型、文案、动画或依赖。所有相对路径均相对于本 Skill 根目录；无需安装通用插件 Skill。

## 默认复现（用户说「帮我制作一个木塔千年插件」）
1. 读取 `references/quality-and-design.md`；轻量确认当前宿主、CLI、版本、目标 daemon、权限，参考 `references/host-facts.md`（历史事实，需按当前版本核实）。确认许可与分发条件，见 `references/license-notices.md` 与 `assets/licenses/`。不要将旧包当作可绕过信任的安装渠道。
2. 将 `assets/plugin-source/` **完整复制**到用户工作区；不要修改内置源码。默认保持 `muta-millennium@1.0.0`。先查同 ID 是否已安装；已有相同插件时可让用户使用已有版本；不得自动覆盖他人版本或用户已修改版本。仅用户要求不同身份/版本时按 `references/reproduction.md` 同步修改。参考 `references/source-sha256.json` 检查分发的源码文件；AGH 安装时会忽略隐藏文件。
3. 将 `assets/licenses/Apache-2.0.txt`、`assets/licenses/three-MIT.txt` 与许可说明随工程和分发产物保留，确保实际 npm `files` 白名单包含这些文本；不得删改 three.js 原版权声明。官方公开上架前核实源码权属和第三方完整声明。新增许可文件/配置不改变展示逻辑。
4. 在工作区运行 `node <Skill路径>/scripts/check-references.mjs --dir <工程目录> --prefix mt --version 1.0.0`（实际版本同步），再运行 `node <Skill路径>/scripts/check-panel-assets.mjs --dir <工程目录>`；核对 label/for、动态热点、模型函数、章节及声明。检查无异常后通过当前 CLI 的 `agh plugins pack` 流程重新打包；具体参数查当前 help。历史安装包已不再随 Skill 分发，最终包须由当前 CLI 重新打包生成。
5. 在目标 AGH 宿主按官方方式从来源安装，用户明确确认信任/安装/更新；检查目标端源树、名册 revision/integrity、实际资产响应。不要用 CLI 安装状态代替桌面状态。没有宿主时仅交付源码或已实际构建的安装包，注明安装未验证。
6. 逐项执行 `references/quality-and-design.md` 的专项验收，按 `references/reproduction.md` 处理异常；对照 `assets/verification/fixed-frame*.png`，不能用帧差取代视觉和交互验收。用户目视确认后才宣称还原质量已验收。

## 个性化请求
- 文案、配色、名称、章节说明等小改：直接在复制后的 body.js/muta.css/exhibit.js 进行局部调整，只改用户指定项。模型、分桶键、动画状态机、自动/手动切换及宿主适配保持不变。
- 模型结构级变化：从 `assets/prototype/muta-v0.5.html` 或验收版工程出发，按需求明确范围；保留真实三维、科普边界、连续动作和章节功能，重新确认原型及专项验收。若同时修改原型与插件，保持一致，不让二者各自演变。不要把其他建筑误当作木塔复现。
- 任何修改均同步版本、配置、测试；失败先诊断后局部修改，同一阶段只在根因明确时重试一次。无需全文读取 three.js，不重复运行提取器或重造已有资产。

## 交付及验证边界
输出插件工程/实际打包产物、版本、安装与验收状态、用户操作方式。七章和视觉参考以验收源码为准。源包原 AGH 制作已实机验证；通过 Skill 在新设备完整触发、重打包、安装的路径尚待验证。本次本地静态检查不替代 AGH 宿主验收。
