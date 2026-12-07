# 科贸口袋 · 落地页

单文件静态页，**零依赖、零外链资源**：图标和 6 张截图全部以 base64 内联在 `index.html` 里。
整站只有这一个文件，不会再出现图标 404。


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


## 交互与适配

- 下载按钮点击后 2.6 秒绿色反馈
- 顶部导航滚动加分隔线，毛玻璃吸顶
- Star 数实时读 `api.github.com`，离线或限流显示 `--`
- 页脚「复制下载链接」带无 Clipboard API 的降级方案
- 深色模式跟随系统（`prefers-color-scheme`）
- 刘海屏安全区、380px 以下窄屏、微信内置浏览器均可正常打开
