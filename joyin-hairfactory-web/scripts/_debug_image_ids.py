import re
import requests

html = requests.get("https://fairhairfactory.com/", timeout=30, headers={"User-Agent": "Mozilla/5.0"}).text

ids = [
    "3019961577",
    "3019765760",
    "3023577762",
    "2984867903",
    "flip_in_extensions",
    "what-are-halo-hair",
    "classical-clip-in-hair",
    "lace-clip-in-hair",
    "flat-clip-in-hair",
    "invisible-clio-in-hair",
    "3023577883",
    "3023612903",
    "img_3528",
    "jie-ping2024-08-10",
    "hdc8913d070bd49d58568134e4b6406d5t",
    "wechatimg10",
]

for img_id in ids:
    idx = html.find(img_id)
    if idx < 0:
        print(img_id, "NOT IN HTML")
        continue
    snip = re.sub(r"<[^>]+>", " ", html[max(0, idx - 500) : idx + 500])
    snip = re.sub(r"\s+", " ", snip)
    print("===", img_id, "===")
    print(snip[:400])
    print()
