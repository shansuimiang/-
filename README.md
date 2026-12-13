# 科贸口袋 · 单文件落地页（v1.3.4）

单页静态站点，零依赖，直接部署到 GitHub Pages / Cloudflare Pages / Vercel 等即可使用。

## 产物

| 文件 | 说明 |
|------|------|
| `index.html` | 单文件落地页，图标与 6 张截图全部 base64 内联（约 400 KB） |
| `preview.png` | 整页预览截图（Edge 无头生成） |
| `assets/icon-*.png` | 多尺寸图标源文件（512/192/64/32） |
| `shots/` | 6 张手机界面模拟截图（JPG）及其 _data.json |
| _mkicon.py, _shots.py, _build.mjs | 临时生成脚本，交付前可清理 |

## 使用

1. 将 `index.html`（以及可选的 `preview.png`）部署到任意静态托管。
2. 用户访问即可查看介绍并点击下载 APK。

## 下载链接说明（重要）

`index.html` 中的 `CONFIG` 区配置了直链：

```js
var CONFIG = {
  version: "1.3.4",
  apkUrl: "https://github.com/shansuimiang/GKZUPocket/releases/download/1.3.4/GKZU-1.3.4.apk",
  fileName: "GKZU-1.3.4.apk",
  repo: "shansuimiang/GKZUPocket"
};
```

- 始终使用 `releases/download/<tag>/<文件名>` 这种 **永久地址**。
- 不要使用 `release-assets.githubusercontent.com/...&se=...&sig=...` 那种带过期签名的临时直链（几小时后即 403）。
- 若 1.3.4 release 尚未上传 APK，页面会自动探测直链；失败时“下载 APK”按钮降级为“前往 Releases 页面”，点击后跳转 GitHub Releases，等您上传资产后自动恢复直链下载。

## 发布新版本时

只需修改 `index.html` 里 `CONFIG` 的 `version`、`apkUrl`、`fileName`，并把当前 `<details open>` 更新日志往下挪为「上一版本」，上面新开一条写本次改动即可。无需改其他地方。

## 注意

科贸口袋（GKZU）是个人学习作品，与广东科贸职业学院官方无关；页面仅作落地页与下载分发，不收集任何用户信息。
