
import os, json, base64
from PIL import Image
out = r"D:\deepseek-harness\default-workspace\gkzu-pocket-1.3.4\shots"
res = {"shots": [], "total": 0}
order = ["login", "timetable", "grades", "waterelec", "express", "academic"]
labels = ["登录页", "周课表", "成绩查询", "宿舍水电", "快递 · 学习通", "教务十项全能"]
for i, key in enumerate(order):
    p = os.path.join(out, key + ".png")
    im = Image.open(p).convert("RGB")
    im = im.resize((380, int(844*380/390)), Image.LANCZOS)
    jp = os.path.join(out, key + ".jpg")
    im.save(jp, "JPEG", quality=72, optimize=True, progressive=True)
    b = open(jp, "rb").read()
    res["shots"].append({"key": key, "label": labels[i], "w": im.size[0], "h": im.size[1], "bytes": len(b), "b64": base64.b64encode(b).decode()})
    res["total"] += len(b)
    print(key, im.size, len(b))
json.dump(res, open(os.path.join(out, "_data.json"), "w"), ensure_ascii=False)
print("total", res["total"])
