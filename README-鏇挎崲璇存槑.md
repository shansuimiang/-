# 科贸口袋落地页 · 图标替换包

源仓库：https://github.com/shansuimiang/- （单文件静态页，图标以 base64 内联在 index.html）

## 一、改了什么

`index.html` 里原本有 **4 处内联 base64 图标**，已全部换成新图（原 6 张 App 截图与其它内容一字未动）：

| # | 位置 | 代码 | 原来 | 现在 |
|---|------|------|------|------|
| 1 | 浏览器标签页图标 | `<link rel="icon">` | 32×32 | 32×32 |
| 2 | iOS 添加到主屏 | `<link rel="apple-touch-icon">` | 192×192 | 180×180 |
| 3 | 顶部导航 logo | `<img class="brand">` | 192×192 | 64×64 |
| 4 | 首屏 App 图标 | `<img class="app-icon">` | 192×192 | 216×216（108px 的 2 倍图） |

替换后仍是**零外链、零依赖**单文件，直接双击即可打开；`index.html` 反而从 327 KB 降到 288 KB。

## 二、怎么用（二选一）

**方式 A：整页替换（推荐）**
把本包里的 `index.html` 覆盖仓库根目录的同名文件即可，无需改任何代码。

**方式 B：只换图片文件**
如果你想让页面改成引用图片文件（而不是内联），把 `assets/` 里的图标上传到仓库 `assets/`，
再把 4 处 `src="data:image/png;base64,..."` / `href="data:image/png;base64,..."` 换成对应路径，例如：

```html
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png" />
<link rel="apple-touch-icon" href="assets/icon-180.png" />
<img class="brand" src="assets/icon-64.png" alt="科贸口袋" />
<img class="app-icon" src="assets/icon-216.png" alt="科贸口袋 App 图标" />
```

## 三、素材清单

```
assets/                    主方案：白底圆角卡片（忠实原图）
├── favicon-32.png         标签页用（裁切更紧，小尺寸更清楚）
├── favicon-64.png
├── icon-512 / 256 / 216 / 192 / 180 / 108 / 64 / 32 .png

assets-alt-blue/           备选方案：满版蓝色背景（填满直角区域，无白边）
├── icon-512 / 216 / 192 / 64 / 32 .png

preview.png                各尺寸与浅色/深色模式下的预览
```

想用备选方案：把 `assets-alt-blue/icon-216.png` 等按上表拷进 `assets/` 覆盖同名文件，
或直接改 `patch_html.py` 里的路径重新生成 `index.html`。

## 四、做法说明（可复现）

1. 原图是「白底 + 蓝色圆形」的方形插画，先定位圆：圆心 (664, 634)、半径 544。
2. 主方案：以圆心为中心裁正方形（四周留 5% 白边），避免圆形贴边被切。
3. 备选方案：裁到圆边后，沿每个角度取圆周的纯背景色，向外延展填满四角，接缝处 8px 羽化，
   再略微内收 28px 避开原图圆边的白色光晕（否则会出现一圈发白的环）。
4. 各尺寸用 LANCZOS 缩放，导出前量化到 256 色，体积约减半且肉眼无差。
5. `patch_html.py` 按顺序替换 index.html 中第 1–4 个 PNG base64，随后校验：4 张图标尺寸正确、
   6 张截图 MD5 未变、HTML 结构完整、外链数量不变。

脚本：`make_icon.py`（生成图标）、`finalize.py`（多尺寸导出）、`patch_html.py`（回填 HTML）。
