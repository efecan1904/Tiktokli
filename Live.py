# Kurulum: pip install TikTokLive aiohttp
import asyncio, json, os
from aiohttp import web
from TikTokLive import TikTokLiveClient
from TikTokLive.events import GiftEvent, FollowEvent, ShareEvent

KULLANICI = "realsanalorj"
PORT = int(os.environ.get("PORT") or os.environ.get("SERVER_PORT") or 3000)

SAYFA = r"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hamam Böceği Diskosu</title>
<style>
  body{margin:0;height:100vh;overflow:hidden;font-family:"Trebuchet MS",sans-serif;
    background:#0e5a66 linear-gradient(#ffffff22 2px,transparent 2px),linear-gradient(90deg,#ffffff22 2px,transparent 2px);
    background-color:#0e5a66;background-size:60px 60px} /* hamam fayansi */
  .bocek{position:absolute;bottom:8%;font-size:17vmin;animation:dans .6s infinite alternate ease-in-out}
  .coskun .bocek{animation-duration:.2s;font-size:23vmin}
  @keyframes dans{from{transform:translateY(0) rotate(-25deg)}to{transform:translateY(-9vh) rotate(25deg)}}
  #yazi{position:absolute;top:18%;width:100%;text-align:center;color:#ffe45c;font-size:9vmin;
    font-weight:bold;text-shadow:3px 3px 0 #7a0f3a;padding:0 10px;box-sizing:border-box}
  button{position:absolute;bottom:8px;left:8px}
  .bocek{font-size:12vmin;animation-duration:.5s;animation-delay:0s!important}
  .coskun .bocek{font-size:15vmin}
  .bocek:nth-of-type(even){bottom:24%}
  .d1 .bocek{animation-name:zipla}
  .d2 .bocek{animation-name:don;animation-duration:1s;animation-direction:normal}
  .d3 .bocek{animation-name:kay}
  .d4 .bocek{animation-name:titre;animation-duration:.25s}
  .coskun.d0 .bocek,.coskun.d1 .bocek,.coskun.d2 .bocek,.coskun.d3 .bocek,.coskun.d4 .bocek{animation-duration:.2s}
  @keyframes zipla{from{transform:scale(1.25,.7)}to{transform:translateY(-25vh) scale(.9,1.15)}}
  @keyframes don{to{transform:rotate(360deg)}}
  @keyframes kay{from{transform:translateX(-7vw) skewX(20deg)}to{transform:translateX(7vw) skewX(-20deg)}}
  @keyframes titre{from{transform:scale(1.3,.8) rotate(-8deg)}to{transform:scale(.8,1.3) rotate(8deg)}}
  .takla .bocek{animation:takla .8s linear infinite!important}
  .ucus .bocek{animation:ucus 1.5s ease-in-out infinite!important}
  .dev .bocek{animation:dev .7s infinite alternate!important}
  .firil .bocek{animation:firil .5s linear infinite!important}
  .dagil .bocek{animation:dagil 1.1s infinite alternate!important}
  @keyframes takla{50%{transform:translateY(-30vh) rotate(180deg)}to{transform:rotate(360deg)}}
  @keyframes ucus{50%{transform:translateY(-60vh) rotate(20deg)}}
  @keyframes dev{to{transform:translateY(-10vh) scale(2)}}
  @keyframes firil{to{transform:rotateY(360deg) translateY(0)}}
  @keyframes dagil{to{transform:translate(12vw,-45vh) rotate(-200deg)}}
  .konfeti{position:absolute;top:-10%;font-size:7vmin;animation:yag 3s linear forwards}
  @keyframes yag{to{top:110%;transform:rotate(360deg)}}
</style>
</head>
<body>
<div id="yazi">Hediye at, adını okuyayım 🎁</div>
<button id="ses">Sesi aç</button>
<script>
  const figurler = ['🪳','👽','🪳','🤖','🪳','🐸','🪳','🐔','🪳'];
  for (let i = 0; i < figurler.length; i++) {
    const b = document.createElement('div');
    b.className = 'bocek';
    b.textContent = figurler[i];
    b.style.left = (2 + i * 10.5) + '%';
    b.style.animationDelay = (-i * 0.17) + 's';
    document.body.appendChild(b);
  }
  // Her 4 saniyede herkes birlikte yeni dansa gecer
  let dans = 0;
  setInterval(() => {
    document.body.classList.remove('d' + dans);
    dans = (dans + 1) % 5;
    document.body.classList.add('d' + dans);
  }, 4000);

  // Dansci sirasi
  ['🕺🏻','💃🏿','🕺🏽','💃🏼','🕺🏿','💃🏾'].forEach((f, i) => {
    const b = document.createElement('div');
    b.className = 'bocek';
    b.textContent = f;
    b.style.left = (4 + i * 16) + '%';
    b.style.bottom = '45%';
    document.body.appendChild(b);
  });

  const yazi = document.getElementById('yazi');
  const kuyruk = [];
  let mesgul = false;

  document.getElementById('ses').onclick = (e) => {
    speechSynthesis.speak(new SpeechSynthesisUtterance('Ses açıldı'));
    e.target.remove();
  };

  const hareketler = ['takla','ucus','dev','firil','dagil'];
  const bekleme = 'Hediye at, adını okuyayım 🎁';
  function sirada() {
    if (mesgul || !kuyruk.length) return;
    mesgul = true;
    const v = kuyruk.shift();
    let metin, hareket;
    if (v.tur === 'takip') { metin = `${v.isim} takip etti, hoş geldin!`; hareket = 'ucus'; }
    else if (v.tur === 'paylasim') { metin = `${v.isim} yayını paylaştı, sağ ol!`; hareket = 'firil'; }
    else {
      metin = `${v.isim}, teşekkürler!`;
      // her hediyenin kendi hareketi var; pahali hediyede hepsi dev olur ve konfeti yagar
      const kod = [...v.hediye].reduce((t, c) => t + c.charCodeAt(0), 0);
      hareket = v.deger >= 100 ? 'dev' : hareketler[kod % hareketler.length];
      if (v.deger >= 100) konfeti();
    }
    yazi.textContent = metin;
    document.body.classList.add(hareket);
    const s = new SpeechSynthesisUtterance(metin);
    s.lang = 'tr-TR';
    speechSynthesis.speak(s);
    setTimeout(() => {
      document.body.classList.remove(hareket);
      yazi.textContent = bekleme;
      mesgul = false;
      sirada();
    }, 4500);
  }
  function konfeti() {
    for (let i = 0; i < 40; i++) {
      const k = document.createElement('div');
      k.className = 'konfeti';
      k.textContent = ['🎉','⭐','💖','💎'][i % 4];
      k.style.left = Math.random() * 95 + '%';
      k.style.animationDelay = Math.random() + 's';
      document.body.appendChild(k);
      setTimeout(() => k.remove(), 4500);
    }
  }
  function olay(v) { if (kuyruk.length < 20) kuyruk.push(v); sirada(); }
  new EventSource('/olay').onmessage = (e) => olay(JSON.parse(e.data));

  // Deneme modu: ekrana tiklayinca sahte gul gelir
  if (location.search.includes('test'))
    document.body.addEventListener('click', () => {
      const h = ['Rose','TikTok','Finger Heart','Doughnut','Galaxy'][Math.floor(Math.random() * 5)];
      olay({ tur: 'hediye', isim: 'Ayşe', hediye: h, adet: 3, deger: h === 'Galaxy' ? 3000 : 3 });
    });
</script></body></html>"""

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
