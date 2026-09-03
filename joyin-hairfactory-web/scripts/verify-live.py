import urllib.request

for url in ("https://joyinhairfactory.com/", "http://203.160.55.52/"):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=15) as response:
            html = response.read().decode("utf-8", errors="ignore")
            print("URL:", url, "status:", response.status)
            title = next((line.strip() for line in html.split("\n") if "<title" in line), "")
            print("title:", title)
            print("has home-CDfQcoMH.js:", "home-CDfQcoMH.js" in html)
            print("has nano-tip:", "nano-tip" in html)
    except Exception as exc:
        print("URL:", url, "error:", exc)
