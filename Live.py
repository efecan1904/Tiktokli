# Kurulum: pip install TikTokLive aiohttp
import asyncio, json, os
from aiohttp import web
from TikTokLive import TikTokLiveClient
from TikTokLive.events import GiftEvent, FollowEvent, ShareEvent

KULLANICI = "realsanalorj"
PORT = int(os.environ.get("PORT") or os.environ.get("SERVER_PORT") or 3000)

SAYFA = r"""<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
body{margin:0;overflow:hidden;background:#123;font-family:sans-serif}
#yazi{position:fixed;top:9%;width:100%;text-align:center;color:#ffe45c;font-size:8vmin;font-weight:bold;text-shadow:3px 3px 0 #7a0f3a}
button{position:fixed;bottom:8px;left:8px}
#liste{position:fixed;right:6px;top:28%;width:38vw;max-width:220px;color:#fff;font-size:3.4vmin;font-weight:bold;pointer-events:none}
#liste div{background:#000a;border-radius:10px;padding:6px 8px;margin-bottom:6px}
</style></head><body>
<div id="liste">
<div>🌹 Gül at: adın okunur</div>
<div>🎁 Hediye at: böcekler coşar</div>
<div>💎 100+ jeton: devleşme ve konfeti</div>
<div>➕ Takip et: hoş geldin</div>
<div>🔁 Paylaş: adın okunur</div>
</div>
<div id="yazi">Hediye at, adını okuyayım 🎁</div><button id="ses">Sesi aç</button>
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<script>
const sahne = new THREE.Scene();
sahne.background = new THREE.Color(0x16343c);
sahne.fog = new THREE.Fog(0x16343c, 18, 40);
const kamera = new THREE.PerspectiveCamera(55, 1, 0.1, 100);
const cizer = new THREE.WebGLRenderer({ antialias: true });
cizer.shadowMap.enabled = true;
document.body.appendChild(cizer.domElement);
function boyut() {
  cizer.setSize(innerWidth, innerHeight);
  kamera.aspect = innerWidth / innerHeight;
  kamera.updateProjectionMatrix();
}
onresize = boyut; boyut();
sahne.add(new THREE.HemisphereLight(0xfff2dd, 0x223344, 0.8));
const isik = new THREE.DirectionalLight(0xffffff, 0.8);
isik.position.set(4, 10, 6); isik.castShadow = true;
Object.assign(isik.shadow.camera, { left: -10, right: 10, top: 10, bottom: -10 });
sahne.add(isik);

const mat = (renk) => new THREE.MeshStandardMaterial({ color: renk, roughness: 0.4 });
for (let x = -10; x <= 10; x++) for (let z = -10; z <= 10; z++) { // fayans
  const f = new THREE.Mesh(new THREE.BoxGeometry(1.45, 0.1, 1.45), mat((x + z) % 2 ? 0xd9e6e4 : 0x3f8c93));
  f.position.set(x * 1.5, -0.05, z * 1.5); f.receiveShadow = true; sahne.add(f);
}
function parca(grup, geo, renk, x, y, z, sx = 1, sy = 1, sz = 1) {
  const m = new THREE.Mesh(geo, mat(renk));
  m.position.set(x, y, z); m.scale.set(sx, sy, sz); m.castShadow = true;
  grup.add(m); return m;
}
const top_ = new THREE.SphereGeometry(1, 20, 16);
const cubuk = new THREE.CylinderGeometry(0.06, 0.06, 1, 8);
cubuk.translate(0, -0.5, 0);
function uzuv(g, renk, x, y, aci) {
  const u = parca(g, cubuk, renk, x, y, 0); u.rotation.z = aci; u.userData.aci = aci; return u;
}
const figurler = [];
function figur(tur, x, z, renk) {
  const g = new THREE.Group(), uz = [];
  if (tur === 'bocek') {
    parca(g, top_, 0x6b2f14, 0, 1.05, 0, 0.45, 0.75, 0.3);
    parca(g, top_, 0x3d1a0a, 0, 1.9, 0.05, 0.32, 0.28, 0.28);
    for (const s of [-1, 1]) {
      parca(g, top_, 0xffffff, s * 0.13, 1.98, 0.3, 0.09, 0.09, 0.09);
      parca(g, top_, 0x000000, s * 0.13, 1.98, 0.38, 0.045, 0.045, 0.045);
      uzuv(g, 0x2a1208, s * 0.18, 2.1, s * 2.6);
      for (const y of [1.45, 1.1]) uz.push(uzuv(g, 0x2a1208, s * 0.38, y, s * 1.7));
      uz.push(uzuv(g, 0x2a1208, s * 0.2, 0.6, s * 0.35));
    }
  } else { // insan, uzayli, robot, kurbaga
    parca(g, top_, renk, 0, 1.15, 0, 0.35, 0.55, 0.25);
    parca(g, top_, tur === 'insan' ? [0xf1c9a5, 0xc68642, 0x6b4226][Math.abs(Math.round(x)) % 3] : renk, 0, 1.95, 0, 0.33, 0.33, 0.33);
    for (const s of [-1, 1]) {
      parca(g, top_, 0x000000, s * 0.12, 2, 0.3, 0.06, 0.06, 0.06);
      uz.push(uzuv(g, renk, s * 0.3, 1.5, s * 2.2), uzuv(g, renk, s * 0.17, 0.7, s * 0.2));
    }
  }
  g.position.set(x, 0, z); sahne.add(g);
  figurler.push({ g, uz, x, z, i: figurler.length });
}
[-2.4, -0.8, 0.8, 2.4].forEach((x) => figur('bocek', x, 1.5));
[-1.6, 0, 1.6].forEach((x) => figur('bocek', x, -0.5));
figur('uzayli', -3, -2.5, 0x8fd14f); figur('insan', -1.2, -2.8, 0xe0245e);
figur('robot', 0.6, -2.8, 0x9aa7b5); figur('insan', 2.2, -2.6, 0x2a7de1);
figur('kurbaga', 3.6, -2.4, 0x3ca63c);

const konfetiler = [];
function konfeti() {
  for (let i = 0; i < 120; i++) {
    const k = parca(sahne, new THREE.BoxGeometry(0.12, 0.02, 0.12), Math.random() * 0xffffff, Math.random() * 10 - 5, 5 + Math.random() * 4, Math.random() * 6 - 3);
    konfetiler.push(k);
  }
}

let hareket = '', mesgul = false;
const kuyruk = [], yazi = document.getElementById('yazi'), bekleme = yazi.textContent;
document.getElementById('ses').onclick = (e) => {
  speechSynthesis.speak(new SpeechSynthesisUtterance('Ses açıldı'));
  e.target.remove();
};
function sirada() {
  if (mesgul || !kuyruk.length) return;
  mesgul = true;
  const v = kuyruk.shift();
  let metin = `${v.isim}, teşekkürler!`;
  if (v.tur === 'takip') metin = `${v.isim} takip etti, hoş geldin!`;
  if (v.tur === 'paylasim') metin = `${v.isim} yayını paylaştı, sağ ol!`;
  const kod = [...(v.hediye || v.tur)].reduce((t, c) => t + c.charCodeAt(0), 0);
  hareket = v.deger >= 100 ? 'dev' : ['takla', 'ucus', 'firil', 'dagil'][kod % 4];
  if (v.deger >= 100) konfeti();
  yazi.textContent = metin;
  const s = new SpeechSynthesisUtterance(metin);
  s.lang = 'tr-TR'; speechSynthesis.speak(s);
  setTimeout(() => { hareket = ''; yazi.textContent = bekleme; mesgul = false; sirada(); }, 4500);
}
function olay(v) { if (kuyruk.length < 20) kuyruk.push(v); sirada(); }
new EventSource('/olay').onmessage = (e) => olay(JSON.parse(e.data));
if (location.search.includes('test'))
  cizer.domElement.onclick = () => olay({ tur: 'hediye', isim: 'Ayşe', hediye: 'Rose', deger: Math.random() < 0.3 ? 500 : 1 });

function ciz(ms) {
  const t = ms / 1000, dans = Math.floor(t / 4) % 4;
  for (const { g, uz, x, z, i } of figurler) {
    const r = t * (hareket ? 12 : 7);
    g.position.set(x, Math.abs(Math.sin(r / 2)) * (dans === 1 ? 0.8 : 0.25), z);
    g.rotation.set(0, dans === 2 ? t * 4 : Math.sin(r / 3) * 0.5, dans === 3 ? Math.sin(r / 2) * 0.35 : 0);
    g.scale.setScalar(hareket === 'dev' ? 1.5 : 1);
    if (dans === 0) g.position.x += Math.sin(r / 2) * 0.35;
    if (hareket === 'takla') { g.rotation.x = t * 8; g.position.y += 1; }
    if (hareket === 'ucus') g.position.y += 2 + Math.sin(t * 3 + i);
    if (hareket === 'firil') g.rotation.y = t * 14;
    if (hareket === 'dagil') { g.position.x += Math.sin(t * 3 + i * 2); g.position.z += Math.cos(t * 3 + i * 2); }
    uz.forEach((u, n) => { u.rotation.z = u.userData.aci + Math.sin(r + n * 1.7 + i) * 0.6; });
  }
  for (const k of konfetiler) { k.position.y -= 0.04; k.rotation.x += 0.1; k.rotation.z += 0.07; }
  while (konfetiler.length && konfetiler[0].position.y < -3) sahne.remove(konfetiler.shift());
  // elde tutulan kamera: yavas donus + titreme
  const uzak = kamera.aspect < 0.8 ? 11 : 8, a = Math.sin(t * 0.25) * 0.45;
  kamera.position.set(Math.sin(a) * uzak + Math.sin(t * 7) * 0.02, 3.6 + Math.sin(t * 1.3) * 0.25 + Math.sin(t * 9) * 0.015, Math.cos(a) * uzak);
  kamera.lookAt(Math.sin(t * 0.9) * 0.2, 1.3, 0);
  cizer.render(sahne, kamera);
  requestAnimationFrame(ciz);
}
requestAnimationFrame(ciz);
</script></body></html>
"""

ekranlar = set()


def gonder(veri):
    for kuyruk in ekranlar:
        kuyruk.put_nowait(veri)


client = TikTokLiveClient(unique_id="@" + KULLANICI)


@client.on(GiftEvent)
async def hediye(e):
    if e.gift.streakable and e.streaking:  # seri bitince bir kez say
        return
    adet = e.repeat_count or 1
    gonder({"tur": "hediye", "isim": e.user.nickname, "hediye": e.gift.name,
            "adet": adet, "deger": (e.gift.diamond_count or 1) * adet})


@client.on(FollowEvent)
async def takip(e):
    gonder({"tur": "takip", "isim": e.user.nickname})


@client.on(ShareEvent)
async def paylasim(e):
    gonder({"tur": "paylasim", "isim": e.user.nickname})


async def ana_sayfa(request):
    return web.Response(text=SAYFA, content_type="text/html")


async def olaylar(request):
    cevap = web.StreamResponse(headers={"Content-Type": "text/event-stream", "Cache-Control": "no-cache"})
    await cevap.prepare(request)
    kuyruk = asyncio.Queue()
    ekranlar.add(kuyruk)
    try:
        while True:
            veri = await kuyruk.get()
            await cevap.write(f"data: {json.dumps(veri)}\n\n".encode())
    finally:
        ekranlar.discard(kuyruk)


async def main():
    app = web.Application()
    app.router.add_get("/", ana_sayfa)
    app.router.add_get("/olay", olaylar)
    runner = web.AppRunner(app)
    await runner.setup()
    await web.TCPSite(runner, "0.0.0.0", PORT).start()
    print("Ekran portu:", PORT)
    while True:
        try:
            await client.connect()
        except Exception as hata:
            print("Baglanamadi (yayin acik mi?):", hata)
        await asyncio.sleep(10)


asyncio.run(main())
