# ThreeUI 素材来源说明

本目录下的 `sources/*.html` 全部来自开源项目 **ThreeUI Community**：

- 项目：<https://github.com/MengTo/threeui>
- 站点：<https://threeui.com>
- 许可：**MIT License**（Copyright (c) 2026 Meng To）—— 原文见 `LICENSE-ThreeUI`
- 上游原始路径：见 `INDEX.json` 的 `upstream_paths` 字段
- 快照时间：2026-11-25（上游 last push 2026-11-17）

## 授权边界（已核对上游 README / LICENSE / ASSET-LICENSES.md）

| 范围 | 状态 |
|---|---|
| Community 应用代码 + 组件代码 + ThreeUI 自绘素材 | MIT ✅ 已取用 |
| Pro / Beta 组件与源码 | 未发布到 npm，**未取用** |
| ThreeUI MCP（Pro 专属） | **未使用** |
| 站点缩略图 / 预览图（远程加载，上游不复刻） | **未取用** |
| 捆绑字体（SIL OFL 1.1） | **未取用** —— 展厅统一用 `assets/vendor/fonts/noto-serif-sc.css` |
| 捆绑 three.js 运行时（MIT） | **未取用** —— 展厅统一用 `assets/vendor/three/three-iife.min.js`（r187） |

## 使用要求

1. 用了本目录素材的作品，在该日 `notes/` 留一行来源说明（组件名 + upstream 路径 + MIT）。
2. 改造必须用 `tools/threeui_adapt.py`，或等价手工改造成**零远程依赖**单文件。
3. MIT 要求保留版权声明 —— 作品 `notes/` 里的来源说明即承担此义务。
