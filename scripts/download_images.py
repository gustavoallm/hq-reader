import json, os, subprocess, sys, time, urllib.parse, urllib.request
UA = {"User-Agent": "hq-reader/1.0"}
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'img')
os.makedirs(out, exist_ok=True)
files = {
 "homem-de-ferro": "Iron Man (circa 2018).png",
 "capitao-america": "Captain America.png",
 "thor": "Thor (Marvel Comics).png",
 "hulk": "Hulk (circa 2019).png",
 "viuva-negra": "Natasha Romanova incarnations.jpg",
 "gaviao-arqueiro": "Hawkeye (circa 2022).webp",
 "loki": "Various incarnations of Loki (2014).webp",
 "thanos": "Thanos (Infobox image).png",
 "sam-wilson": "All-New Captain America Vol 1 1.jpg",
 "falcao": "Falcon (Samuel Thomas \"Sam\" Wilson).png",
 "homem-aranha": "Web of Spider-Man Vol 1 129-1.png",
 "yelena": "Comic Still of Yelena Belova as the Super-Adaptoid.png",
 "bucky": "BuckyBarnes.jpeg",
 "senhor-fantastico": "Mister Fantastic.png",
 "mulher-invisivel": "Invisible Woman.png",
 "tocha-humana": "Human Torch (Johnny Storm).png",
 "coisa": "Thing (Marvel Comics).png",
 "professor-x": "Professor X.png",
 "magneto": "Magneto (Marvel Comics character).jpg",
 "ciclope": "Cyclops (Scott Summers circa 2019).png",
 "doutor-destino": "Doctor Doom (circa 2019).png",
 "manopla": "Infinity Gauntlet 1.jpg",
 "joias": "Thanos and Infinity Gems.jpg",
 "escudo": "CapShield01.jpg",
}
def get(url):
    for i in range(5):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()
        except Exception as e:
            time.sleep(3 * (i + 1)); err = e
    raise err
for name, f in files.items():
    api = "https://en.wikipedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url&format=json&titles=" + urllib.parse.quote("File:" + f)
    try:
        d = json.loads(get(api))
        url = next(iter(d["query"]["pages"].values()))["imageinfo"][0]["url"]
        ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
        data = get(url)
        if ext == ".jpeg":
            ext = ".jpg"
        dest = os.path.join(out, name + ext)
        open(dest, "wb").write(data)
        if ext == ".webp":
            subprocess.run(["sips", "-s", "format", "png", dest, "--out", os.path.join(out, name + ".png")], check=True, capture_output=True)
            os.remove(dest)
        print("ok", name, ext, len(data))
    except Exception as e:
        print("FAIL", name, e)
    time.sleep(1.5)
