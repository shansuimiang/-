# 科贸口袋 · 落地页

单文件静态页，**零依赖、零外链资源**：图标和 6 张截图全部以 base64 内联在 `index.html` 里。
整站只有这一个文件，不会再出现图标 404。

## 部署（最简单）

把 `index.html` 丢到任意静态托管根目录即可：

- Cloudflare Pages：上传 `index.html`（或整个目录）→ 完成
- GitHub Pages：推到仓库根 / `docs/` → Settings → Pages 选分支
- 本地：双击 `index.html`，`file://` 直接可用

> 上一版图标显示失败，原因是页面引用了 `assets/icon-*.png`，而部署时只上传了 `index.html`。
> 现在图标与截图都已内联，单文件即完整页面。

## 目录

```
kemao-pocket/
├── index.html      单文件页面（约 320 KB，图标 + 6 张截图已内联）
├── preview.png     整页截图预览
├── README.md
└── assets/         备用素材（页面已不引用，可删）
    ├── icon-512.png / icon-192.png / icon-256.png / icon-64.png / icon-32.png
    └── shots/home.jpg timetable.jpg focus.jpg power.jpg widget.jpg loggedin.jpg
```

## 改内容

### 换版本 / 换下载地址

`index.html` 里搜 `CONFIG`：

```js
var CONFIG = {
  version: "1.3.1",
  apkUrl: "https://github.com/shansuimiang/GKZUPocket/releases/download/1.3.1/GKZU-1.3.1.apk",
  fileName: "GKZU-1.3.1.apk",
  repo: "shansuimiang/GKZUPocket"
};
```

改完再同步替换正文里的版本号（`v1.3.1`）、体积（`约 6.4 MB`）与「更新」里的日志：把当前这条 `<details open>` 往下挪成「上一版本」，上面新开一条写本次改动。

> 下载直链请始终用 `releases/download/<tag>/<文件名>` 这种永久地址；
> `release-assets.githubusercontent.com/...&se=...&sig=...` 那种是带过期签名的临时地址，几小时后就 403。

### 换图标

图标出现在 4 个位置（都指向同一个 base64）：

1. `<link rel="icon">`（标签页小图标，32px 版）
2. `<link rel="apple-touch-icon">`（192px 版）
3. 顶部导航 `.brand img`
4. 主视觉 `.app-icon`

把这 4 处的 `src` 换成新的 `data:image/png;base64,...`，或直接写回文件路径（此时要保证图片一起上传）。

### 换截图

「截 图」区是横向滚动容器，每个 `<figure class="shot">` 一张图：

```html
<figure class="shot">
  <img src="data:image/jpeg;base64,..." width="380" height="808" alt="科贸口袋 首页 截图" />
  <figcaption>首页</figcaption>
</figure>
```

- 建议宽度 380px、JPEG 质量 72（单张约 25–35 KB，6 张合计约 150 KB）
- 想增删，整段 `<figure>` 复制或删除即可，顺序即展示顺序
- 点击可放大（`.lb` 灯箱），已内置，无需额外配置

## 交互与适配

- 下载按钮点击后 2.6 秒绿色反馈
- 顶部导航滚动加分隔线，毛玻璃吸顶
- Star 数实时读 `api.github.com`，离线或限流显示 `--`
- 页脚「复制下载链接」带无 Clipboard API 的降级方案
- 深色模式跟随系统（`prefers-color-scheme`）
- 刘海屏安全区、380px 以下窄屏、微信内置浏览器均可正常打开
