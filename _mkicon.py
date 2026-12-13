
import os
from PIL import Image

src = r"D:\Desktop\新建文件夹\GKZU-1.3.4\app\src\main\res\drawable-nodpi\ic_launcher_foreground.png"
out = r"D:\deepseek-harness\default-workspace\gkzu-pocket-1.3.4\assets"
os.makedirs(out, exist_ok=True)

fg = Image.open(src).convert("RGBA")
bg = Image.new("RGBA", fg.size, (0x80, 0xC0, 0xE0, 255))  # ic_launcher_background
compo = Image.alpha_composite(bg, fg).convert("RGB")

for size in (512, 192, 64, 32):
    compo.resize((size, size), Image.LANCZOS).save(os.path.join(out, f"icon-{size}.png"), "PNG", optimize=True)
    print("icon", size, os.path.getsize(os.path.join(out, f"icon-{size}.png")))

# monochrome variant for dark contexts (white glyph on transparent)
mono = Image.open(r"D:\Desktop\新建文件夹\GKZU-1.3.4\app\src\main\res\drawable-nodpi\ic_launcher_monochrome.png").convert("L")
print("mono", mono.size)
