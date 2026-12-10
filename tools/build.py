#!/usr/bin/env python3
"""產生 web/data.js：影片標題、時間軸、重點、安全提醒取自 成品/*_說明欄.txt，教師內容取自 tools/teacher.yaml。"""
import json, re, pathlib, yaml

WEB = pathlib.Path(__file__).resolve().parent.parent
ROOT = WEB.parent
teacher = yaml.safe_load((WEB / "tools/teacher.yaml").read_text())

eps = []
for f in sorted((ROOT / "成品").glob("0*_說明欄.txt")):
    n = f.name[:2]
    lines = [l.rstrip() for l in f.read_text().splitlines()]
    m = re.match(r"【.*?】(.+?)｜(.+)", lines[0])
    title, sub = m.group(1), m.group(2)
    blurb, chap, keys, safety = [], [], [], ""
    for l in lines[1:]:
        if l.startswith("⏱"):
            break
        if l.strip():
            blurb.append(l.strip())
    for l in lines:
        if t := re.match(r"^(\d+):(\d\d) (.+)$", l):
            chap.append({"t": int(t.group(1)) * 60 + int(t.group(2)), "label": t.group(3)})
        elif k := re.match(r"^\d\. (.+)$", l):
            keys.append(k.group(1))
        elif l.startswith("⚠"):
            safety = l.split("：", 1)[1]
    t = teacher[f"ep{n}"]
    eps.append({"id": f"ep{n}", "n": n, "title": title, "sub": sub, "blurb": blurb[:2],
                "chapters": chap, "keys": keys, "safety": safety, **t})

out = "window.EPISODES = " + json.dumps(eps, ensure_ascii=False, indent=1) + ";\n"
(WEB / "data.js").write_text(out)
print(f"data.js：{len(eps)} 集，{len(out)} 字元")
