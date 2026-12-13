
from PIL import Image
import os
p = r"D:\Desktop\新建文件夹\GKZU-1.3.4\app\src\main\res\drawable-nodpi\ic_launcher_foreground.png"
im = Image.open(p).convert("RGBA")
print("foreground", im.size, im.mode)
# find bbox of non-transparent content
alpha = im.getchannel("A")
bbox = alpha.getbbox()
print("content bbox", bbox)
w2 = Image.open(r"D:\Desktop\新建文件夹\GKZU-1.3.4\app\src\main\res\drawable\widget_preview_next_class.png")
w3 = Image.open(r"D:\Desktop\新建文件夹\GKZU-1.3.4\app\src\main\res\drawable\widget_preview_today_classes.png")
print("widget prev1", w2.size, "prev2", w3.size)
