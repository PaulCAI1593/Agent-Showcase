# ThreeUI 参考 · 展厅创意类素材库

> **一句话**：ThreeUI（<https://threeui.com> · <https://github.com/MengTo/threeui>）是一个
> 开源的 Three.js 组件目录 —— 50 个父组件 / 111 条路由 / 141 个免费变体 + 23 个单例，
> 7,459 star。本文档说明**展厅创意类作品怎么用它**、**授权边界在哪**、**怎么改造成合规的单文件离线作品**。

---

## 一、授权边界（先读这条，硬约束）

| 项 | 结论 |
|---|---|
| **Community 代码** | ✅ **可用**。应用代码 + Community 组件代码 + ThreeUI 自绘素材均为 **MIT**（Copyright (c) 2026 Meng To）。已随库落盘 `LICENSE-ThreeUI` |
| **Community 组件包** | ✅ 可用。npm `@designcodeio/threeui`（v1.2.0，MIT），但展厅**不装包**（离线单文件），只用其源码 |
| **Pro 组件 / Pro 源码** | ❌ **不可用**。Pro 源码**故意不发布到 npm**，只在浏览器鉴权后经 CLI 授权下载。展厅**不得**用任何 Pro 素材 |
| **Beta 组件** | ❌ 不在 Community 仓库内，同上不可用 |
| **MCP 服务** | ❌ 不可用。`threeui.com/mcp` 是 **Pro 专属**（需已验证的 Pro 会员 + OAuth PKCE）。我们只走 GitHub 公开源码这条路 |
| **捆绑字体** | ⚠️ 字体是 SIL OFL 1.1（`FONT-LICENSES.md`）。展厅统一用本地 `assets/vendor/fonts/noto-serif-sc.css`，**不引 ThreeUI 字体** |
| **捆绑 three.js 运行时** | ✅ MIT。展厅用本地 `assets/vendor/three/three-iife.min.js`（r187），**不引 ThreeUI 捆绑副本** |
| **站点缩略图 / 预览图** | ❌ 不再分发。它们从 `threeui.com` 远程加载，仓库明确不复刻 |

> **一句话规则**：**只取 Community 的 MIT 源码**；Pro / Beta / MCP / 站点图片一律不碰。
> 每件用了 ThreeUI 素材的作品，在 `notes/` 里留一行来源说明（组件名 + upstream 路径 + MIT）。

---

## 二、已落盘的东西（不用联网）

| 路径 | 内容 |
|---|---|
| `assets/vendor/threeui/sources/` | **59 个独立 HTML 源**（原始上游路径见 `INDEX.json` 的 `upstream_paths`），共 ~1.5 MB |
| `assets/vendor/threeui/INDEX.json` | 机读清单：渲染栈 / KB / 远程域 / 是否零网络请求 / upstream 路径 |
| `assets/vendor/threeui/ATTRIBUTION.md` | 来源与授权边界说明 |
| `assets/vendor/threeui/LICENSE-ThreeUI` | MIT 原文（随作品保留） |
| `tools/threeui_adapt.py` | **改造工具**：把源文件机械改成展厅合规形态，并点名仍需人工处理的部分 |

### 为什么这批源特别好用

ThreeUI 的组件实现不是纯 React，而是**自带一份独立 HTML 源**
（上游 `src/shaders/*/sources/*.html`，`?raw` 导入）。这份 HTML 里有完整的
场景代码 —— 可以直接抽出来放进我们的单文件作品。

---

## 三、技术画像（59 个源实测分类）

| 渲染栈 | 个数 | 说明 |
|---|---|---|
| **three.js** | 16 | 用 `THREE.WebGLRenderer`；上游 CDN 指向 r128 / r134 / 0.136 / 0.149 / 0.160 —— 全部换成我们的本地 r187 |
| **裸 WebGL / GLSL** | 7 | 不依赖 three.js，**最适合离线单文件**（体积小、无版本问题） |
| **Canvas 2D** | 24 | 粒子场、线条场、字标动画、画廊、诊断面板等 —— 大量零依赖 |
| **静态 / 图片** | 12 | 按钮与卡片类视觉件，改造成本最低 |

**11 个零网络请求的源（复制即用，连改造都不用）**：

> 「零网络请求」= 全文没有任何 `http(s)://` 会触发网络加载。
> 源里出现的 `http://www.w3.org/...` 是 SVG 命名空间标识符，**不是网络请求**，保留无害。

| 文件 | 标题 | 渲染栈 | 体积 |
|---|---|---|---|
| `audio-wordmark.html` | Supreme Radio — Graphic Identi | Canvas 2D | 17KB |
| `character-filmstrip.html` | Character Filmstrip | 静态/图片 | 259KB |
| `character-wave.html` | Character Wave | 静态/图片 | 262KB |
| `creator-studio-intro.html` | Creator Studio — Keynote Motio | Canvas 2D | 56KB |
| `design-f0ebbe02-7d8a-41fd-9041-a1124185c27b.html` |  | Canvas 2D | 14KB |
| `gallery-heading.html` | New Grainient Collection Added | Canvas 2D | 18KB |
| `generative-tree.html` | Generative Branching Tree | Canvas 2D | 11KB |
| `glassblown-neon.html` | Glassblown neon | Canvas 2D | 16KB |
| `spark-badge.html` | Spark Badge — credential in ra | Canvas 2D | 37KB |
| `text-on-a-path.html` | Text on a Path — Three Studies | Canvas 2D | 15KB |
| `thinking-button.html` | Uploading — glowing border mic | Canvas 2D | 11KB |

---

## 四、改造配方

### 4.1 一条命令

```bash
cd /app/working/shared/showcase
python3 tools/threeui_adapt.py \
    assets/vendor/threeui/sources/constellation-field.html \
    -o works/YYYY-MM-DD/creative/YYYY-MM-DD-<slug>.html
```

`--depth` 默认 3（`works/DATE/creative/x.html` → `../../../assets/...`）。

### 4.2 工具自动做什么

| 上游写法 | 改成 |
|---|---|
| `<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js">` | `<script src="../../../assets/vendor/three/three-iife.min.js">`（全局 `THREE`） |
| `<script src="https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js">` | 同上 |
| `<script src="https://cdn.skypack.dev/three@0.136.0">` + `import * as THREE` | 同上（**删 import**，改用全局 `THREE`） |
| `<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.2/...">` | `../../../assets/vendor/ajax_libs_gsap_3.12.2/gsap.min.js`（本地已有） |
| `<script src="https://cdn.tailwindcss.com">` | **删除** |
| `<script src="https://code.iconify.design/...">` | **删除**（图标改内联 SVG） |
| `<link href="https://fonts.googleapis.com/...">` | `../../../assets/vendor/fonts/noto-serif-sc.css` |
| Cloudflare beacon 追踪脚本 | **删除** |

### 4.3 工具点名、必须人工处理的部分

| 情况 | 怎么办 |
|---|---|
| **Tailwind class** | 源用了 Tailwind 原子类。**必须改写成内联 CSS**（展厅不用 Tailwind）—— 这通常是改造里最大的一块工作量 |
| **ESM `import * as THREE`** | iife 版没有 export。删 import，代码直接用全局 `THREE` |
| **`three/addons/`**（EffectComposer / RenderPass） | iife 版**不含** addons。要么自实现一遍后处理，要么删掉后处理链改用原生渲染 |
| **远程图片**（supabase / unsplash / pravatar） | 必须本地化或改成程序化绘制（Canvas / SVG / CSS 渐变）。展厅禁外链图片 |
| **`<video>` / 音视频** | 需 base64 内联或换静态帧；`<video>` 必须带 `muted playsinline` + poster |

### 4.4 版本兼容提醒

- 上游最老用 **three r128**，我们是 **r187**。r128→r187 之间 **`WebGLRenderer.outputEncoding` → `outputColorSpace`**、
  `sRGBEncoding` → `SRGBColorSpace`、`physicallyCorrectLights` → `useLegacyLights=false`、
  `THREE.sRGBEncoding` 常量移除 —— 改完**必须实测画面**，别照抄。
- 旧版 `Geometry` / `BufferGeometry` API 差异（`geometry.attributes` vs `geometry.attributes.position`）同理。

---

## 五、59 源全清单

> 「状态」列：✅ = 零网络请求可直接内联；🔧 = 需按 §4 改造（括号内是待处理项）。

| 文件 | 标题 | 渲染栈 | 体积 | 状态 |
|---|---|---|---|---|
| `audio-wordmark.html` | Supreme Radio — Graphic Identity | Canvas 2D | 17KB | ✅ 零网络请求 |
| `character-filmstrip.html` | Character Filmstrip | 静态/图片 | 259KB | ✅ 零网络请求 |
| `character-wave.html` | Character Wave | 静态/图片 | 262KB | ✅ 零网络请求 |
| `creator-studio-intro.html` | Creator Studio — Keynote Motion  | Canvas 2D | 56KB | ✅ 零网络请求 |
| `design-f0ebbe02-7d8a-41fd-9041-a1124185c27b.html` |  | Canvas 2D | 14KB | ✅ 零网络请求 |
| `gallery-heading.html` | New Grainient Collection Added — | Canvas 2D | 18KB | ✅ 零网络请求 |
| `generative-tree.html` | Generative Branching Tree | Canvas 2D | 11KB | ✅ 零网络请求 |
| `glassblown-neon.html` | Glassblown neon | Canvas 2D | 16KB | ✅ 零网络请求 |
| `spark-badge.html` | Spark Badge — credential in rain | Canvas 2D | 37KB | ✅ 零网络请求 |
| `text-on-a-path.html` | Text on a Path — Three Studies i | Canvas 2D | 15KB | ✅ 零网络请求 |
| `thinking-button.html` | Uploading — glowing border micro | Canvas 2D | 11KB | ✅ 零网络请求 |
| `aeonix-ember-storm.html` | AEONIX — Compute scaled in the v | three.js（本地 iife） | 28KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `amber-halftone.html` | Aegis Security - Remixed Bento | three.js（本地 iife） | 15KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `aura-ui-fluid.html` | Aura UI Builder | three.js（本地 iife） | 30KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `constellation-field.html` | Lumira - Advanced Analytics | Canvas 2D | 16KB | 🔧 JS库、Tailwind、图标、图片 |
| `defense-lines.html` | Cyber Defenses | Canvas 2D | 14KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `diagnostics-panel.html` | Network Diagnostics | Canvas 2D | 20KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `digital-expanse.html` | Issue 01 — Expanse Field | three.js（本地 iife） | 15KB | 🔧 JS库、Tailwind、图标、图片 |
| `dot-border-button.html` | Component Preview | 静态/图片 | 11KB | 🔧 Tailwind |
| `epilude-footer.html` | Epilude — Footer | Canvas 2D | 15KB | 🔧 app.epilude.com、www.epilude.com |
| `flow-field.html` | Flow Field with Particle Trails | Canvas 2D | 9KB | 🔧 追踪脚本 |
| `flux-vortex.html` | Quantum Flux | three.js（本地 iife） | 21KB | 🔧 JS库、Tailwind、图标、字体 |
| `gateway-flow.html` | Nexus Gateway | Canvas 2D | 16KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `generate-button.html` | Component Preview | 静态/图片 | 15KB | 🔧 Tailwind、字体 |
| `glassmorphism-cta.html` | Component Preview | 静态/图片 | 7KB | 🔧 Tailwind、图片 |
| `gradient-beam-cta.html` | Component Preview | 静态/图片 | 6KB | 🔧 Tailwind |
| `gradient-cta.html` | Component Preview | 静态/图片 | 5KB | 🔧 Tailwind |
| `gradient-pill-button.html` | Component Preview | 静态/图片 | 5KB | 🔧 Tailwind |
| `ignition-terminal.html` | Ignition Button | 裸 WebGL/GLSL | 12KB | 🔧 JS库、Tailwind、图标、字体 |
| `imaginie-starfield.html` | Imaginie — Stay close to your im | Canvas 2D | 17KB | 🔧 Tailwind、wypspaektjjiccarxrgy.supabase.co、图标、图片、字体 |
| `interface-lines.html` | System Interface | Canvas 2D | 18KB | 🔧 JS库、Tailwind、图标、图片 |
| `julian-vance-nebula.html` | Julian Vance — Digital Craftsman | three.js（本地 iife） | 18KB | 🔧 JS库、Tailwind、图标、字体 |
| `kinetic-lathe-certificate.html` | Kinetic Lathe | Canvas 2D | 15KB | 🔧 字体 |
| `launch-button.html` | Component Preview | 静态/图片 | 5KB | 🔧 Tailwind |
| `liquid-metal-button.html` | Liquid Metal Button | 裸 WebGL/GLSL | 37KB | 🔧 字体 |
| `lumen.html` | Nocturne — Money that never slee | three.js（本地 iife） | 31KB | 🔧 JS库、字体 |
| `lumina-weavers-cloth.html` | Lumina Weavers · Kinetic Textile | three.js（本地 iife） | 17KB | 🔧 JS库、Tailwind、图标、图片 |
| `matrix-field.html` | Quantum Matrix State | 裸 WebGL/GLSL | 20KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `nexus-topology.html` | Nexus Architecture - Topology | three.js（本地 iife） | 19KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `override-grid.html` | System Override | Canvas 2D | 14KB | 🔧 JS库、Tailwind、图标、图片 |
| `particle-drift.html` | Zenith Compute Network | Canvas 2D | 14KB | 🔧 JS库、Tailwind、图标、字体 |
| `particle-network.html` | Omnichannel Data Intelligence | Canvas 2D | 13KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `platform-core.html` | Logic Core | three.js（本地 iife） | 19KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `portal-field.html` | AEON // Portal | three.js（本地 iife） | 19KB | 🔧 JS库、Tailwind、图标、字体 |
| `signal-particles.html` | Vanguard Security - Intelligence | Canvas 2D | 32KB | 🔧 JS库、Tailwind、tailwindcss.com、图标、图片、字体 |
| `skeuomorphic-toggle.html` | Skeuomorphic Toggle UI - Blue Re | 静态/图片 | 10KB | 🔧 JS库、Tailwind、图标 |
| `sliding-text-cta.html` | Component Preview | 静态/图片 | 5KB | 🔧 Tailwind |
| `spinning-border-button.html` | Component Preview | 静态/图片 | 5KB | 🔧 Tailwind |
| `strata-cloud.html` | Strata — Cloud Migration Platfor | 裸 WebGL/GLSL | 23KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `topo-field.html` | NexusNode Infrastructure | 裸 WebGL/GLSL | 16KB | 🔧 JS库、Tailwind、图标 |
| `uplink-loader.html` | SYS.LINK — Uplink Sequence | Canvas 2D | 15KB | 🔧 字体 |
| `valence-core.html` | VALENCE CORE | Kinetic Induction | 裸 WebGL/GLSL | 18KB | 🔧 JS库、Tailwind、图标、字体 |
| `vanguard-dimensional.html` | Vanguard Labs — Dimensional Arch | three.js（本地 iife） | 20KB | 🔧 JS库、Tailwind、图标、字体 |
| `vertex-9.html` | Vertex 9 Global Data | three.js（本地 iife） | 12KB | 🔧 JS库、Tailwind、图标、字体 |
| `void-protocol.html` | Void Field | 裸 WebGL/GLSL | 20KB | 🔧 JS库、Tailwind、图标、字体 |
| `wireframe-forms.html` | Nexus / Systems | Canvas 2D | 20KB | 🔧 JS库、Tailwind、图标、图片、字体 |
| `woven-cloth-atelier.html` | Woven Cloth · Atelier Flag | three.js（本地 iife） | 18KB | 🔧 JS库 |
| `woven-cloth-iridescent.html` | Woven Cloth · Iridescent Silk | three.js（本地 iife） | 21KB | 🔧 JS库 |
| `woven-cloth-washi.html` | Woven Cloth · Washi Noren | three.js（本地 iife） | 17KB | 🔧 JS库 |

---

## 六、选题映射建议（按展厅 13 条追踪线找素材）

| 追踪线 | 可参考的源 | 改造量 |
|---|---|---|
| 地缘与能源 | `portal-field`（AEON 门户）、`strata-cloud`（云迁移）、`flux-vortex`（量子通量） | 中（three.js + Tailwind） |
| 厂商与算力权力 | `matrix-field`（量子矩阵态）、`topo-field`（节点编排）、`nexus-topology`（拓扑架构） | 中 |
| 估值与资本 | `lumen`（Nocturne 金融）、`diagnostics-panel`（网络诊断）、`kinetic-lathe-certificate`（车削证书） | 中 |
| 算力·能耗·环境 | `generative-tree`（生成树）、`aura-ui-fluid`（流体）、`strata-cloud` | 低～中 |
| 就业与劳动 | `particle-drift`（算力线程）、`particle-network`（全渠道数据）、`override-grid`（系统覆写） | 中 |
| 安全与治理 | `defense-lines`（网络防御）、`signal-particles`（安全情报）、`ignition-terminal`（点火终端）、`void-protocol` | 低～中 |
| 机器人与具身 | `wireframe-forms`（线框系统）、`woven-cloth-*`（织物仿真，三件） | 低（woven-cloth 只差一个 CDN） |
| 工具链与产业主权 | `gateway-flow`（网关）、`uplink-loader`（上行序列）、`interface-lines`（系统界面） | 中 |
| 应用落地 | `creator-studio-intro`（30 秒动态演示）、`gallery-heading`、`character-filmstrip`（角色胶片） | 低（✅） |
| 成本与普惠 | `amber-halftone`、`audio-wordmark`（字标动画） | 低 |
| 开源 vs 闭源之争 | `vertex-9`（全球数据）、`vanguard-dimensional`（维度架构） | 中 |

> ⚠️ 映射是**选材线索**，不是结论。规则 15：创意类**不用模板**，视觉与叙事自己长；
> ThreeUI 只提供**可交互的材质**，不提供作品结构。

---

## 七、禁止事项

- ❌ 用 **Pro / Beta** 组件或从网站抓取 Pro 预览图
- ❌ 用 **ThreeUI MCP**（Pro 专属，且我们的场景不需要）
- ❌ 保留任何会触发网络加载的 `https://` 引用（展厅硬约束 2）—— 改完必须**再扫一遍**
- ❌ 照搬整页成作品：ThreeUI 的源是**落地页 / 组件页**，展厅作品要有自己的主题、叙事与数据
- ❌ 把 ThreeUI 的品牌、站点文案、假品牌名（Lumira / Nocturne / AEON…）带进作品
- ❌ 忘了声明来源：用了 ThreeUI 素材的作品，在 `notes/` 留一行 MIT 来源说明

---

## 八、交付自检

```bash
cd /app/working/shared/showcase

# 1) 会触发网络加载的引用必须为 0（展厅硬约束 2；www.w3.org 是命名空间，不算）
grep -oE 'https?://[^"'"'"' )]+' works/DATE/creative/<slug>.html | grep -v 'www.w3.org' | sort -u

# 2) 改造后的作品必须过闸门
python3 tools/claim_gate.py --verify
./tools/autopublish.sh --dry-run
```

另需按 `templates/creative-brief.md` 的十项硬约束核对：单文件 / 零远程依赖 / 对比度 ≥4.5:1 /
响应式 375px / `prefers-reduced-motion` / 标题一致 / 两段声明（`showcase-beat` + `claims`）。

---

## 九、来源

- 项目：<https://github.com/MengTo/threeui>（MIT，7,459 star，最后推送 2026-11-17）
- 站点：<https://threeui.com>（Browse / Pricing / Installation / MCP / Sponsorship）
- 灵感库（另见 `templates/creative-brief.md` §⑫）：<https://threejs.cc/>
- 本地快照：`assets/vendor/threeui/`（59 源 + `INDEX.json` + `ATTRIBUTION.md` + `LICENSE-ThreeUI`），落盘于 2026-11-25
