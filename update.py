import re, json, urllib.request

SITEMAP = "https://topaz.dev/sitemap.xml"

def fetch_ids():
    req = urllib.request.Request(SITEMAP, headers={"User-Agent": "random-topaz-updater"})
    xml = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    ids = sorted(set(re.findall(r"<loc>https://topaz\.dev/projects/([a-z0-9]+)</loc>", xml)))
    if len(ids) < 100:
        raise SystemExit(f"Suspiciously few projects: {len(ids)}")
    return ids

TEMPLATE = """<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ランダムTopa'z</title>
<meta name="description" content="開くたびにランダムなTopa'zプロジェクトページへ移動します">
<meta property="og:title" content="ランダムTopa'z">
<meta property="og:description" content="開くたびに、知らない作品に出会える。Topa'zの全プロジェクトから、ランダムで1つ開くページ">
<meta property="og:type" content="website">
<meta property="og:url" content="https://takeruyufune.github.io/random-topaz/">
<meta property="og:image" content="https://takeruyufune.github.io/random-topaz/ogp.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="ランダムTopa'z">
<meta name="twitter:description" content="開くたびに、知らない作品に出会える。Topa'zの全プロジェクトから、ランダムで1つ開くページ">
<meta name="twitter:image" content="https://takeruyufune.github.io/random-topaz/ogp.png">
</head>
<body>
<p>ランダムなTopa'zプロジェクトへ移動中… <a id="go" href="https://topaz.dev/projects">移動しない場合はこちら</a></p>
<script>
var ids = __IDS__;
var id = ids[Math.floor(Math.random() * ids.length)];
var url = "https://topaz.dev/projects/" + id;
document.getElementById("go").href = url;
window.location.replace(url);
</script>
</body>
</html>
"""

if __name__ == "__main__":
    ids = fetch_ids()
    html = TEMPLATE.replace("__IDS__", json.dumps(ids))
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Wrote index.html with {len(ids)} projects")
