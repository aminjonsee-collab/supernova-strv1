# SatrLab v1.0 — Satr algoritmlari laboratoriyasi

O‘zbek tilida, Java 21 va Python 3 bilan satr algoritmlarini o‘rganish uchun statik veb-ilova. 8 modul, 45 dars, 72 961 nazariy so‘z, 180 dastur (90 juft), 450 quiz, 20 Step Player, 45 laboratoriya, 481 masala, 153 lug‘at atamasi, 1 468 qidiruv yozuvi va 8 ustunli Kanban.

**Reliz holati:** mahalliy algoritm testlari, build, ajratilgan Chromium DOM va statik HTTP fayl tekshiruvi o‘tgan. GitHub Pages uchun fayllar tayyor; real HTTPS PWA, to‘liq brauzer navigatsiyasi va Lighthouse sertifikatsiyasi ushbu muhitda tasdiqlanmagan. Nashr qilishdan oldin quyidagi qabul sinovlarini bajaring. Batafsil dalillar: [`manba/testlar/release/TEST_REPORT.md`](manba/testlar/release/TEST_REPORT.md).

## 1. Kompyuterda ishga tushirish

ZIP ichidagi fayllarni bitta papkaga to‘liq oching. `index.html` turgan papkada VS Code terminalini oching:

```bash
python -m http.server 8000
```

Windowsda `python` ishlamasa, `py -m http.server 8000`. So‘ng brauzerda `http://localhost:8000/#/` ni oching. Statik tayyor sahifalarni ishlatish uchun npm, Vite, React, build yoki server bazasi kerak emas. `file://` orqali ochish PWA sinoviga mos emas.

## 2. GitHub Pages nashri

1. GitHub’da masalan `satrlab` nomli repo yarating (Pages ruxsati tarifingizga mos bo‘lsin).
2. ZIP ichidagi **fayllarni** repo ildiziga joylang, ZIP faylning o‘zini emas. `index.html`, `assets/`, `manba/`, `manifest.webmanifest`, `sw.js` va yashirin `.nojekyll` ham ildizda bo‘lsin. GitHub Actions uchun `.github/` ham saqlansin.
3. `main` branchga commit va push qiling. Mavjud repoda avval progress JSON zaxirasi oling va kerakli o‘zgarishlarni tekshiring.

Yangi, bo‘sh repo uchun terminaldan:

```bash
git init
git add .
git commit -m "Release SatrLab v1.0"
git branch -M main
git remote add origin https://github.com/USERNAME/satrlab.git
git push -u origin main
```

`USERNAME` ni o‘zingizning GitHub loginiga almashtiring. Repo avval mavjud bo‘lsa, uni clone qilib ishlang; tarixni majburan almashtirmang.

4. GitHub → Settings → Pages → Build and deployment → Deploy from a branch → `main` → `/ (root)` → Save.
5. Pages ko‘rsatgan HTTPS manzilni oching, masalan `https://USERNAME.github.io/satrlab/#/`. Bu namuna URL, tayyor nashr manzili emas. Hash-marshrutlash sabab maxsus backend kerak emas. `.github/workflows/qa.yml` qo‘shimcha regressiya CI konfiguratsiyasi; u Pages nashrini o‘zi sozlamaydi. Ushbu muhitdan haqiqiy GitHub repoga push qilinmagan, workflow hosted runnerda bajarilmagan.

## 3. Sahifalar va foydalanish

| Marshrut | Vazifasi |
|---|---|
| `#/` | Bosh sahifa, davom etish, bugungi takrorlash |
| `#/xarita` | Sakkiz modul va darslar xaritasi |
| `#/darslar` | 45 nazariy dars |
| `#/dars/kmp` | Muayyan dars |
| `#/viz` | 20 asosiy vizualizator |
| `#/masalalar` | 481 masala, filtrlar |
| `#/masala/cses-1753` | Masala, ishora va yashirin yechim tahlili |
| `#/doska` | 8 holatli Kanban |
| `#/statistika` | O‘quv progressi |
| `#/algoritm-tanlash` | 33 turdagi tavsiya va murakkablik jadvali |
| `#/shablonlar` | Java/Python dasturlari |
| `#/lugat` | 153 atama |
| `#/sozlamalar` | Mavzu, eksport/import, PWA |

Ctrl+K / Cmd+K — qidiruv. ↑/↓ — natija tanlash, Enter — ochish, Esc — yopish. Kanban desktopda drag-and-drop, mobilda status tanlash orqali boshqariladi. Dars quizlari va izohlar localStorage’da saqlanadi. Bir xil masala turli darslarda uchrashi mumkin, lekin progressi bitta.

**Zaxira:** Sozlamalar → Eksport. JSON faylni saqlang. Boshqa qurilmada Import qiling; u mavjud progressni almashtiradi. Brauzer profilingizni, sayt manzilini yoki domenni almashtirish progressni avtomatik ko‘chirmaydi. Brauzer xotira kvotasi va saqlash siyosati ham ta’sir qiladi. Buzilgan seanslar relizda alohida filtrlanadi, yaroqli progress saqlanadi.

## 4. Darslar yoki masalalarni tahrirlash

Nazariya `manba/darslar/`, quiz `manba/quiz/`, kod `manba/kodlar/` va `manba/kodlar-qoshimcha/`, masala kataloglari `manba/masalalar/` ichida. Build uchun Python 3 va paketlar kerak:

```bash
python -m pip install -r manba/requirements.txt
python manba/build.py
```

Build tayyor `assets/js/content.js`, syntax highlighting va service worker kesh ro‘yxatini yaratadi. Generatsiya qilingan fayllarni qo‘lda emas, manbani tahrirlang. Build vaqtidagi 45 dars × 10 quiz va 10–20 masala biriktirilishi tekshiriladi. Eski kodlarni saqlash uchun `manba/` papkasini ham repoga yuklang.

### Ixtiyoriy mahalliy shriftlar

Internet mavjud kompyuterda `python manba/install_fonts.py` va `python manba/build.py` ni bajaring. Installer Inter va JetBrains Mono Fontsource paketlaridan mahalliy WOFF2 hamda litsenziyalarni o‘rnatishga mo‘ljallangan. Bu relizda binar shriftlar yo‘q: tarmoq DNS xatosi sabab yuklanmadi. Tizim shriftlari fallback sifatida ishlaydi; odatiy ishlashda CDN talab qilinmaydi.

## 5. Qayta testlash

Java 21 (`javac` va `java`), Python 3.13 tavsiya etiladi, Node.js 22. Brauzer testiga Playwright va Chromium kerak. Linux/WSL uchun GNU `/usr/bin/time` xotira o‘lchovida ishlatiladi.

```bash
python -m pip install -r manba/requirements.txt
python manba/build.py
python manba/testlar/release/run_release.py --core
python manba/testlar/release/run_release.py --extra
python manba/testlar/release/verify_static.py
```

`--core` barcha 180 dasturni, oldingi 48 juftlikni qo‘shimcha, JS laboratoriya va kontentni qayta tekshiradi. `--extra` anti-hash, xotira va statik HTTP testlarini bajaradi. Regressiya runneri testlarni vaqtinchalik nusxada bajarib, `manba/testlar/release/recheck/` ga natijalarni yozadi. O‘sha papkadagi avvalgi qayta sinov natijalari almashtirilishi mumkin; tarixiy release JSON/log fayllar saqlanadi.

```bash
python -m pip install -r manba/testlar/visualizers/requirements.txt
python manba/testlar/release/run_release.py --browser
python manba/testlar/release/check_links.py
```

`CHROMIUM_PATH` bilan brauzer executable yo‘lini ko‘rsating, masalan PowerShellda `$env:CHROMIUM_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"`. Tashqi URL tekshiruvchisi host DNS, HTTP va HTML title bo‘yicha hisobot beradi; avtomatik title mos kelmasligi masala mavjud emasligini isbotlamaydi. LeetCode Premium holatini qo‘lda alohida tasdiqlang.

### Nashrdan oldin real brauzer qabul sinovi

- GitHub Pages URL’da 11 sahifa, 45 dars, kod tablari, qidiruv, masala va Kanban ochilishini sinang. DevTools Console’da xatolarni tekshiring.
- 390px mobil viewport, desktop, Light/Dark, klaviatura bilan Tab va Ctrl+K, Escape, reduced-motion. Yuzaga kelgan overflow yoki fokus muammosini tuzating.
- Dars va masala statusini o‘zgartirib, refresh va brauzerni yopib-ochgandan keyin progressni tekshiring. JSON eksport/import, haqiqiy clipboard va noto‘g‘ri JSON rad etilishini sinang.
- HTTPS yoki localhost’da DevTools Application → Service Workers: active/activated holatini, Cache Storage’ni tekshiring. Onlayn ochib, keyin DevTools Network → Offline qilib refresh, dars/kod/quiz/masala banki va laboratoriyalarga o‘ting. Tashqi judge manzillarining oflayn ishlashi kutilmaydi. Install UI brauzer va platformaga bog‘liq.
- Lighthouse’ni mobil va desktopda ishga tushirib, Performance, Accessibility, Best Practices va SEO natijalarini yozib oling. Bitta rang kontrast testi to‘liq WCAG auditi emas.
- Individual tashqi masalalarni, LC Premium holatini va muhim masalalardagi tahlilning mosligini tekshiring. PyPy bo‘lsa alohida benchmark qiling.

## 6. Muhim algoritmik chegaralar

Dasturlar o‘quv formatida, judge input/output formatlariga moslashtirish talab qilinishi mumkin. Katta benchmarklar katalogdagi tanlangan hajmlar, hamma judge maksimumi emas. Python obyekt xotirasi va kvadratik vaqtni e’tiborga oling. Hashlar ehtimoliy: v1.0 anti-hash testida 10^9+7 modulida ikki real kolliziya topildi. Bir modulli `hash-2d` va `segment-hash` kodlari ta’limiy variant sifatida saqlandi; tegishli ikki modulli variantlar bu kontrmisollarni to‘g‘ri rad etdi, ammo barcha kolliziyalarni istisno qilmaydi. Mutlaq aniqlik talabida bevosita tasdiqlash yoki deterministik algoritmni tanlang.

481 masala bankining barchasi oldingi manba kataloglari asosida tuzilgan. Yakuniy individual qayta tekshiruvda 46 rasmiy sahifa (43 CSES + CF 126B, AtCoder abc331_f, LC 1044) nomi tasdiqlandi; qolgan 435 ta individual qayta tekshiruv hali yopilmagan. Yashirin yechimlar qisqa algoritmik tahlil, barcha 481 masala uchun judge’da tekshirilgan to‘liq dastur emas.

## 7. Yakuniy hisobotlar

`manba/testlar/release/TEST_REPORT.md` — holatlar va cheklovlar. `memory-benchmarks.csv` — 90 juftlik, 180 jarayon o‘lchovlari. `*-programs.json`, `*-programs.log` — algoritm test dalillari. `anti-hash-results.json`, `catalog-results.json`, `link-review.json`, `link-http-results.json`, `dom-results.json`, `storage-dom-results.json`, `http-results.json`, `static-results.json`, `workspace-results.json`, `worker-results.json` — maxsus sinovlar. Reliz skrinshotlari ham shu papkada. Avvalgi bosqichlar hisobotlari tarix sifatida saqlangan.

---

## Avvalgi bosqichlarning tarixiy README matni

Quyidagi matnlar oldingi bosqichlar holatini aks ettiradi; v1.0 bo‘yicha yuqoridagi ko‘rsatmalar va yakuniy hisobot ustuvor.

# SatrLab — 6-bosqich: yakuniy frontend va integratsiya

SatrLab — o‘zbek tilidagi oflayn o‘quv muhiti: 8 modul, 45 dars, 180 Java/Python dasturi, 450 quiz savoli, 20 Step Player, 45 laboratoriya, 481 masala va 153 atama. Bu ZIP avvalgi barcha bosqichlarni o‘z ichiga oladi.

## Tez ishga tushirish

Arxivni papkaga oching. `index.html` turgan ildizdan terminalda:

```bash
python -m http.server 8000
```

Windowsda `py -m http.server 8000` ham ishlaydi. Brauzerda `http://localhost:8000/#/` ni oching. Oddiy foydalanish uchun npm, Python build yoki tashqi CDN kerak emas.

## Yangi sahifalar

| Marshrut | Vazifa |
|---|---|
| `#/` | Bosh sahifa, keyingi dars, bugungi takrorlash, progress va roadmap |
| `#/xarita` | 8 modul, 45 dars, rangli holatlar va yig‘iladigan tasmalar |
| `#/darslar` | Modullar bo‘yicha darslar |
| `#/viz` | Qadamli vizualizatorlar |
| `#/masalalar` | Masalalar banki |
| `#/doska` | 8 holatli Kanban |
| `#/statistika` | O‘quv statistikasi |
| `#/algoritm-tanlash` | 33 turdagi masala va 90 dastur murakkablik jadvali |
| `#/shablonlar` | 8 asosiy shablon, 90 juftlik; Java/Python tanlash va nusxalash |
| `#/lugat` | 153 atama |
| `#/sozlamalar` | Mavzu, progress eksport/import, PWA o‘rnatish |

`Ctrl+K` (macOS `Cmd+K`) global qidiruv; ↑/↓ natija tanlash, Enter ochish, Esc yopish. Qidiruv dars, bo‘lim, masala, algoritm vizualizatori, atama, shablon va sahifalarni indekslaydi. Dars bo‘limiga to‘g‘ridan-to‘g‘ri havolalar mavjud. Mobil menyu va dars mundarijasi yig‘iladi. Light/dark tanlovi progress bilan saqlanadi. Birinchi tashrifda tizim mavzusi olinadi.

## Mahalliy shriftlar (ixtiyoriy, bir martalik)

Tayyor ZIP tizim shriftlari bilan ishlaydi; WOFF2 binar fayllari kiritilmagan. Internet mavjud kompyuterda Inter va JetBrains Mono'ni mahalliy joylashtirish uchun:

```bash
python -m pip install -r manba/requirements.txt
python manba/install_fonts.py
python manba/build.py
```

Skript Fontsource npm registridan Inter 5.2.6 va JetBrains Mono 5.1.1 paketlarining latin/latin-ext WOFF2 fayllari hamda litsenziyalarini oladi. Npm kerak emas. Shriftlar `assets/fonts/` ga, CSS `assets/css/fonts.css` ga yoziladi. Build ularni oflayn keshga qo‘shadi. Runtime’da CDN yo‘q. Ushbu muhitda haqiqiy tarmoq yuklash sinovi bajarilmadi; installer mantiqi sun’iy tar ma’lumotlari bilan testlandi. Manbalar: https://fontsource.org/fonts/inter/use va https://fontsource.org/fonts/jetbrains-mono/use.

## GitHub Pages

1. ZIPni oching va ichki fayllarni repozitoriya ildiziga yuklang. `.nojekyll` ni ham saqlang.
2. GitHub → Settings → Pages → Deploy from a branch → `main` → `/ (root)` → Save.
3. Pages URL orqali saytni oching. Hash-marshrutlar repozitoriya subpath'ida ishlashga mo‘ljallangan; maxsus server routing yo‘q.
4. Progressni qurilmalar orasida ko‘chirish uchun JSON eksport/import qiling. Import oldingi progressni almashtiradi, avval eksport tavsiya etiladi.

## Build va sinovlar

```bash
python -m pip install -r manba/requirements.txt
python manba/build.py
node manba/testlar/frontend/test_workspace.js
node manba/testlar/frontend/test_worker.js
python manba/testlar/frontend/test_font_setup.py
python manba/testlar/frontend/test_contrast.py
python manba/testlar/visualizers/static_check.py
```

Brauzer sinovlari (Playwright/Chromium kerak):

```bash
python -m pip install -r manba/testlar/visualizers/requirements.txt
python manba/testlar/frontend/browser_dom.py
python manba/testlar/frontend/browser_http.py
```

Chromium yo‘lini `CHROMIUM_PATH` muhit o‘zgaruvchisi orqali ko‘rsatish mumkin. Windowsda PowerShell: `$env:CHROMIUM_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"`.

19 ta guruhli Chromium DOM sinovi o‘tdi (45 dars, 20 vizualizator, 390 px mobil, drag/drop, test-storage import/eksport). HTTP navigatsiyasi `ERR_BLOCKED_BY_ADMINISTRATOR` sabab bloklangan. PWA kesh mantiqi alohida simulyatsiya bilan tekshirildi, haqiqiy oflayn reload hali tasdiqlanmagan. Kontrast sinovi tanlangan ranglar uchun; to‘liq WCAG sertifikati emas. 180 dasturni bu bosqichda qayta ishga tushirmadik, oldingi kodlar va natijalar saqlandi. Masalalar bankining individual URL/premium tekshiruvi 5-bosqichdagi holaticha qolgan.

Batafsil hisobot: `manba/testlar/frontend/TEST_REPORT.md`. Skrinshotlar ham shu papkada. Quyidagi eski README matnlari tarixiy ma’lumot, joriy holat uchun yuqoridagi 6-bosqich qo‘llanmasidan foydalaning.

---

## Tarixiy README (2–5-bosqichlar)

# SatrLab — 4.1-bosqich: Satrlar asoslari

Ushbu arxiv 2–3-bosqich fayllarini ham o‘z ichiga oladi. Alohida arxivlarni birlashtirish kerak emas. 7 ta nazariy dars, 70 savol, 7 ta kichik interaktiv amaliyot, 34 atama, darsga bog‘langan 28 ta Java/Python dasturi va Markdown build tizimi qo‘shildi. Umumiy manba kutubxonasida 110 ta dastur (55 Python, 55 Java) bor.

## Saytni ishga tushirish

ZIP ichidagi fayllarni bitta papkaga oching. Terminalda ildiz papkadan:

```bash
python -m http.server 8000
```

Windowsda `py -m http.server 8000` ham ishlaydi. Brauzerda `http://localhost:8000/#/darslar` ni oching. `#/viz` oldingi 20 vizualizator, `#/lugat` atamalar, `#/dars/encoding` birinchi dars. Barcha dars materiallari tayyor holda `assets/js/content.js` ga yig‘ilgan, oddiy foydalanuvchi build qilishi shart emas.

## GitHub Pages

1. GitHub repozitoriyasida ildizga arxiv ichidagi barcha fayllarni, shu jumladan `.nojekyll` ni joylang (arxivning o‘zini emas).
2. Settings → Pages → Build and deployment → Deploy from a branch → `main` → `/ (root)` ni tanlang va Save bosing.
3. Pages manzilida `#/darslar` ni oching. Hash-marshrutlar GitHub Pages subpapkasiga mos. Birinchi tashrifda tarmoq talab qilinadi; service worker keyingi tashriflar uchun sayt resurslarini keshga oladi. Oflayn rejimning haqiqiy brauzer sinovi hozircha bloklangan, quyidagi sinov skriptidan foydalaning.

## Darsni tahrirlash va qayta yig‘ish

`manba/darslar/01-asoslar/*.md` nazariy matnlar, `manba/quiz/*.json` savollar, `manba/curriculum.json` modul va dars bog‘lanishlari. `manba/kodlar/` oldingi dasturlar, `manba/kodlar-qoshimcha/` yangi dasturlar. `manba/catalog-qoshimcha.json` yangi kodlar metadata fayli. `manba/lugat.json` atamalar.

```bash
python -m pip install -r manba/requirements.txt
python manba/build.py
```

Build mahalliy Markdown matnini HTML ga aylantiradi, Pygments bilan kodni ranglaydi, darslar, savollar, dasturlar, atamalar va mavjud masalalar JSON fayllarini `assets/js/content.js` ga birlashtiradi. `assets/css/highlight.css` va `sw.js` ham avtomatik yangilanadi. Cache versiyasi sayt fayllari tarkibiga bog‘liq. `content.js`, `highlight.css`, `sw.js` ni qo‘lda tahrirlamang. Yangi modulni `curriculum.json` da e’lon qilib, Markdown, quiz va kod kataloglarini qo‘shing. HTML faqat ishonchli loyiha manbalaridan olinadi.

## Testlar

```bash
python manba/testlar/lessons/test_programs.py
node manba/testlar/lessons/test_content.js
python manba/testlar/visualizers/static_check.py
node manba/testlar/visualizers/test.js
```

JDK 21 va Node.js talab qilinadi. Brauzer tekshiruvi uchun:

```bash
python -m pip install -r manba/testlar/visualizers/requirements.txt
python manba/testlar/lessons/browser.py
```

Agar Chromium standart `/usr/bin/chromium` manzilida bo‘lmasa, `CHROMIUM_PATH` muhit o‘zgaruvchisini brauzer yo‘liga sozlang. Windows PowerShell misoli: `$env:CHROMIUM_PATH="C:\Program Files\Google\Chrome\Application\chrome.exe"`. Batafsil natija `manba/testlar/lessons/TEST_REPORT.md` da.

## Holat va cheklovlar

4.1-bosqich nazariya va frontend integratsiyasini qamrab oladi. Tashqi masalalar banki 5-bosqichda tekshiriladi; bu nashrda tekshirilmagan masala yo‘q. Global qidiruv, Kanban doskasi, to‘liq o‘quv xaritasi, qolgan 38 dars va mahalliy WOFF2 shriftlar hali qo‘shilmagan. Darslarning holatlari, izohlar, quiz va takrorlash sanasi localStorage da saqlanishi va JSON eksport/importga kirishi kodda mavjud; brauzer testi administrator siyosati bilan bloklangan. 7 kichik amaliyot — natijani va qadam jadvalini hisoblovchi mini-laboratoriyalar, 3-bosqich Step Player vizualizatorlarining o‘rnini bosmaydi. Oldingi kodlar va test hisobotlari saqlandi.

---

## Avvalgi 3-bosqich README (tarixiy, asl matn)

# SatrLab — 2-bosqich: algoritm kodlari va sinovlar

Bu arxiv 2-bosqichning ishlaydigan kod kutubxonasi. **GitHub Pages sayti hali emas**: HTML, vizualizator, nazariy darslar, masalalar banki va PWA keyingi bosqichlarda. Ushbu papkani keyingi bosqichlarda saytning `manba/` papkasi sifatida ishlatish mumkin.

## Tarkib

- 48 ta alohida mashq (96 ta mustaqil dastur: 48 Python, 48 Java 21).
- 45 mavzuga mos kamida bitta tayanch mashq, 3 qo‘shimcha variant (Z qidiruvi, radix suffiks massiv, regex DP).
- Har bir papkada `main.py`, `Main.java`, `README.md`, `input.txt`, `output.txt`.
- `manba/catalog.json` — darslar bilan bog‘lash uchun ID, modul, format, murakkablik va fayl yo‘llari.
- `manba/testlar/cases.py` — mustaqil oracle, tasodifiy testlar, maxsus testlar va katta yuklama.
- `manba/testlar/run.py` — avtomatik Java kompilyatsiyasi, Python va Java natijalarini tekshirish, benchmark.
- `manba/testlar/results.json`, `benchmarks.csv` va `TEST_REPORT.md` — haqiqatda bajarilgan sinovlar.

## Ishga tushirish

Python 3.10+ va JDK 21 kerak. Tashqi Python kutubxonasi talab qilinmaydi. Kiritish formati o‘quv maqsadida tanlangan; Codeforces, CSES yoki boshqa judge masalasiga topshirishdan oldin formatni moslang.

```sh
cd manba/kodlar/kmp
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Windows PowerShell uchun fayldan kiritish:

```powershell
Get-Content input.txt | python main.py
javac -encoding UTF-8 Main.java
Get-Content input.txt | java Main
```

Barcha testlarni qayta ishlatish (arxiv ildizidan):

```sh
python manba/testlar/run.py
```

Benchmarklarsiz: `python manba/testlar/run.py --no-benchmark --output quick-results.json`.
Ko‘proq tasodifiy test: `python manba/testlar/run.py --count 1000 --seed 42 --output extended-results.json`.
Avvalgi bajarilgan tekshiruvlarni davom ettirish: `python manba/testlar/run.py --resume` (seed va count o‘zgarmasin; kodlar o‘zgarganida to‘liq sinov kerak).

## Muhim cheklovlar

- Boshlang‘ich rejada 180+ dastur bo‘lishi kerak edi. Bu yetkazib berishda 96 ta dastur mavjud; har darsga ikkinchi mustaqil mashq hali to‘liq yozilmagan.
- FFT mavzusida kompleks FFT emas, NTT ishlatilgan. Suffiks daraxti uchun Ukkonen emas, SA/LCP yordamida siqilgan daraxt qirralarini qurish; runs/Main–Lorentz o‘rniga O(n²) kvadrat qism satrlar algoritmi; edit distance uchun ikki qatorli DP, Hirschberg yo‘l tiklashi hali yo‘q. Minimal rotatsiya uchun ikki nomzodli chiziqli variant; failure-jadvalli klassik Booth emas.
- 2^61−1 hash, ko‘p so‘zli Shift-And, Aho–Corasick dictionary link, SAM k-chi qism satr va boshqa chuqur variantlar hali to‘liq qoplanmagan. 2D va dinamik palindrom hashi bitta modul; ikki modulli hash ham kolliziyadan matematik kafolat bermaydi. Rabin–Karp mos hashni asl matn bilan tekshiradi.
- Kodlarda o‘zbekcha izohlar bor, ammo har muhim Java qatori alohida sharhlanmagan; ayrim kodlar ixcham. Dars bosqichida izohlar, isbot va qo‘shimcha variantlar kengaytirilishi kerak.
- Benchmark o‘lchamlari ushbu o‘quv mashqlari uchun tanlangan, rasmiy masala maksimumlari emas. PyPy ishlatilmagan. Java va Python vaqti bir martalik `solve` o‘lchovi; universal tezlik taqqoslash emas.
- Maxsus testlarda takroriy satrlar, chegaralar va uzun umumiy prefikslar bor. Ataylab topilgan hash kolliziyalari bilan to‘liq adversarial test, xotira profilini o‘lchash va brauzer tekshiruvi hali yo‘q.

## Modullar va kodlar

### Asoslar (7 mashq)

- [Belgilar va Unicode](manba/kodlar/encoding/README.md)
- [Satr va StringBuilder](manba/kodlar/strings/README.md)
- [Tez kiritish va chiqarish](manba/kodlar/fastio/README.md)
- [Leksikografik saralash](manba/kodlar/lexsort/README.md)
- [Ikki ko‘rsatkich: takrorsiz eng uzun qism satr](manba/kodlar/window/README.md)
- [Prefiks sanash: anagramma oynalari](manba/kodlar/anagram/README.md)
- [Qavslar ketma-ketligi](manba/kodlar/brackets/README.md)

### Moslashtirish (13 mashq)

- [Sodda qidiruv](manba/kodlar/naive/README.md)
- [Prefiks funksiya](manba/kodlar/prefix/README.md)
- [KMP qidiruvi](manba/kodlar/kmp/README.md)
- [KMP avtomati](manba/kodlar/kmp-automaton/README.md)
- [Z-funksiya](manba/kodlar/zfunc/README.md)
- [Satr davrlari](manba/kodlar/periods/README.md)
- [Rabin–Karp](manba/kodlar/rabin-karp/README.md)
- [Polinomial hash: ikki modul](manba/kodlar/hash/README.md)
- [Hash va binary search: LCP](manba/kodlar/hash-lcp/README.md)
- [Ikki o‘lchamli hash](manba/kodlar/hash-2d/README.md)
- [Shift-And](manba/kodlar/shift-and/README.md)
- [Joker belgili moslashtirish: NTT (FFT ning modular varianti)](manba/kodlar/ntt-wildcard/README.md)
- [Z-funksiya orqali qidirish](manba/kodlar/z-search/README.md)

### Palindromlar (5 mashq)

- [Markazdan kengaytirish](manba/kodlar/center/README.md)
- [Manacher](manba/kodlar/manacher/README.md)
- [Palindromik daraxt (Eertree)](manba/kodlar/eertree/README.md)
- [Palindrom DP: eng uzun palindromik qism ketma-ketlik](manba/kodlar/pal-dp/README.md)
- [Hash orqali palindrom so‘rovlari](manba/kodlar/pal-hash/README.md)

### Daraxtlar va avtomatlar (6 mashq)

- [Trie: prefiks bo‘yicha sanash](manba/kodlar/trie/README.md)
- [Trie ustida o‘yin DP](manba/kodlar/trie-game/README.md)
- [Aho–Corasick: har namunaning moslik soni](manba/kodlar/aho-corasick/README.md)
- [Aho–Corasick ustida DP](manba/kodlar/aho-dp/README.md)
- [Suffiks avtomat qurish: turli qism satrlar](manba/kodlar/sam/README.md)
- [Suffiks avtomat: eng uzun umumiy qism satr](manba/kodlar/sam-lcs/README.md)

### Suffiks tuzilmalari (5 mashq)

- [Suffiks massiv: ikkilantirish](manba/kodlar/suffix-array/README.md)
- [Suffiks massiv: counting sort bilan ikkilantirish](manba/kodlar/suffix-radix/README.md)
- [Kasai va Sparse Table: suffiks LCP so‘rovlari](manba/kodlar/kasai/README.md)
- [Suffiks massiv: turli qism satrlar](manba/kodlar/suffix-app/README.md)
- [Siqilgan suffiks daraxti: SA va LCP orqali](manba/kodlar/suffix-tree/README.md)

### Tuzilish va kombinatorika (3 mashq)

- [Booth: minimal siklik siljish](manba/kodlar/booth/README.md)
- [Duval: Lyndon faktorizatsiyasi](manba/kodlar/duval/README.md)
- [Davrlar va takrorlanishlar: kvadrat qism satrlar](manba/kodlar/runs-basic/README.md)

### Satrlarda DP (6 mashq)

- [LCS va yo‘lni tiklash](manba/kodlar/lcs/README.md)
- [Edit distance: ikki qatorli DP](manba/kodlar/edit-distance/README.md)
- [Turli qism ketma-ketliklar soni](manba/kodlar/distinct-subseq/README.md)
- [Wildcard DP](manba/kodlar/wildcard/README.md)
- [Regex DP: nuqta va yulduz](manba/kodlar/regex-dp/README.md)
- [Qism ketma-ketlik avtomati](manba/kodlar/subseq-automaton/README.md)

### Satrlar va ma’lumotlar tuzilmalari (3 mashq)

- [Segment daraxtida dinamik palindrom hash](manba/kodlar/segment-hash/README.md)
- [Satrlarda Mo algoritmi: turli belgilar soni](manba/kodlar/mo/README.md)
- [Rekursiv tushish: arifmetik ifoda](manba/kodlar/parsing/README.md)

---

## 3-bosqich — interaktiv vizualizatorlar

Bu arxiv 2-bosqichdagi barcha `manba/` fayllarini o‘zgartirmasdan saqlaydi va 20 ta statik vizualizator qo‘shadi. Hali yakuniy 7-bosqich sayti emas.

### Ishga tushirish (Windows / VS Code)

1. ZIP arxivni bitta papkaga oching.
2. O‘sha papkada terminal ochib `python -m http.server 8000` buyrug‘ini bajaring (`py -m http.server 8000` ham mumkin).
3. Brauzerda `http://localhost:8000/#/viz` ni oching. Oddiy `index.html` ham ishlashi uchun skriptlar modul bo‘lmagan shaklda yozilgan, lekin service worker faqat HTTP(S) xavfsiz kontekstida ishlaydi (localhost yoki HTTPS).
4. Algoritmni tanlang, satr kiriting, qadamlar, tezlik va bashorat rejimidan foydalaning. A–Z emas, kichik lotincha a–z; bo‘sh satr qabul qilinmaydi. Maksimal uzunlik vizualizatorga qarab 22–36, Shift-And namunasi 24 belgigacha.

### GitHub Pages (sinov nashri)

Arxiv ichidagi fayllarni repository ildiziga yuklang (`index.html` va `.nojekyll` ildizda bo‘lsin). Settings → Pages → Deploy from a branch → main → /(root) ni tanlang. Saytga HTTPS orqali birinchi marta kirib service worker tayyor bo‘lishini kuting. Keyingi ochish oflayn keshga tayanadi. Bu xususiyat kodda mavjud, ushbu muhitda brauzer orqali tasdiqlanmadi.

### Testlar

- `node manba/testlar/visualizers/test.js` — 20 algoritm, mustaqil oracle, 100 tasodifiy + 6 qo‘shimcha test har algoritmga, noto‘g‘ri kirishlar va StepPlayer.
- `python manba/testlar/visualizers/static_check.py` — HTML, manifest, kesh yo‘llari; argument sifatida oldingi ZIP berilsa, oldingi manba fayllari baytma-bayt tekshiriladi.
- `pip install -r manba/testlar/visualizers/requirements.txt` va `python manba/testlar/visualizers/browser.py` — Chromium bilan smoke, mobil, progress, havola, oflayn va konsol testlari. Windowsda `CHROMIUM_PATH` muhit o‘zgaruvchisini Chrome/Chromium to‘liq yo‘liga qo‘ying. Linuxda default `/usr/bin/chromium`. Test ushbu muhitda administrator siyosati sabab bloklangan.
- Avvalgi Java/Python testlarini ishga tushirish yo‘li yuqoridagi 2-bosqich bo‘limida saqlangan.

### Yangi fayllar

`assets/js/algorithms.js` — DOMdan mustaqil qadam generatorlari; `player.js` — umumiy boshqaruvchi; `app.js` — marshrut, SVG grafik, jadval va lenta, progress, import/eksport; `assets/css/visualizers.css` — moslashuvchan dizayn; `sw.js` va manifest — PWA. `manba/testlar/visualizers/` — testlar va natijalar. Keyingi bosqichda Markdown darslari, masalalar, build skripti va umumiy navigatsiya qo‘shiladi.

## 4.2-bosqich — Satrlarni moslashtirish

19 darsdan iborat ikki modul mavjud. `#/darslar` katalogida ikkinchi modulni tanlang. Yangi marshrutlar: `#/dars/naive`, `#/dars/prefix`, `#/dars/kmp`, `#/dars/kmp-automaton`, `#/dars/zfunc`, `#/dars/periods`, `#/dars/rabin-karp`, `#/dars/hash`, `#/dars/hash-lcp`, `#/dars/hash-2d`, `#/dars/shift-and`, `#/dars/fft-wildcard`.

Tayyor statik saytni build qilmasdan ishlatish mumkin: loyiha ildizida `python -m http.server 8000` (Windows: `py -m http.server 8000`), so‘ng `http://localhost:8000/#/darslar` manzilini oching. GitHub Pages uchun ZIP ichidagi fayllarni repository ildiziga joylang, Settings → Pages → Deploy from a branch → main / root ni tanlang. Bu hali to‘liq yakuniy nashr emas.

Yangi Markdown fayllari `manba/darslar/02-moslashtirish/`, savollar `manba/quiz/`, yangi dasturlar `manba/kodlar-qoshimcha/` ichida. `assets/js/matching-lab.js` jadval laboratoriyalarini mavjud dars rendereriga ulaydi. FFT darsi kichik kirishda konvolyutsiya koeffitsiyentlarini bevosita hisoblaydi; haqiqiy kompleks FFT va NTT algoritmlari Java/Python dasturlarida mavjud. 2D laboratoriyada qator va vertikal imzolar hamda aniq taqqoslash ko‘rsatiladi. Bu ikki jadval laboratoriyasi 3-bosqichning alohida Step Player vizualizatori emas.

Tahrirdan keyin `python -m pip install -r manba/requirements.txt` va `python manba/build.py` ni bajaring. Testlar: `python manba/testlar/matching/test_programs.py`, `node manba/testlar/matching/test_content.js`, `node manba/testlar/lessons/test_content.js`, `node manba/testlar/visualizers/test.js`, `python manba/testlar/visualizers/static_check.py`. Mersenne arifmetika sinovi uchun vaqtinchalik katalogga `javac -d out manba/kodlar-qoshimcha/hash-mersenne/Main.java manba/testlar/matching/MersenneCheck.java`, keyin `java -cp out MersenneCheck`. Brauzer testi: `python manba/testlar/matching/browser.py` (Playwright va Chromium kerak, CHROMIUM_PATH orqali yo‘lni ko‘rsatish mumkin). Batafsil natija `manba/testlar/matching/TEST_REPORT.md` da.

Cheklovlar: hash algoritmlari kolliziyasiz deb kafolatlanmaydi; kompleks FFT suzuvchi nuqtali yaxlitlashga bog‘liq, NTT esa hujjatdagi chegaralarda aniq. 4.2 brauzer sinovi muhit siyosati tomonidan bloklandi. Masalalar banki, qolgan modullar, to‘liq doska va shriftlar keyingi bosqichlarda.


## 4.3-bosqich — Palindromlar

Yangi beshta dars `#/dars/center`, `#/dars/manacher`, `#/dars/eertree`, `#/dars/pal-dp`, `#/dars/pal-hash` marshrutlarida. 24 ta dars, 240 ta quiz savoli va 81 ta lug‘at atamasi mavjud. Har darsda ikki Java/Python dastur juftligi va hisoblanadigan jadval laboratoriyasi bor. Markaz, Manacher va Eertree uchun oldingi Step Player ham saqlangan.

- Lokal ishga tushirish: `python -m http.server 8000`, so‘ng `http://localhost:8000/#/darslar` ni oching.
- Dars manbalari: `manba/darslar/03-palindromlar/`, quizlar: `manba/quiz/`.
- Qayta build: `python -m pip install -r manba/requirements.txt` va `python manba/build.py`.
- Dastur testlari: `python manba/testlar/palindromes/test_programs.py` (Python 3, JDK 21).
- Laboratoriya testlari: `node manba/testlar/palindromes/test_content.js` (Node 22 da sinalgan).
- Brauzer testi: `python manba/testlar/palindromes/browser.py` (Playwright va Chromium; `CHROMIUM_PATH` ixtiyoriy).
- Batafsil hisobot: `manba/testlar/palindromes/TEST_REPORT.md`.

Hash dasturlari ehtimoliy; statik aniq so‘rovlarda Manacher tavsiya etiladi. Laboratoriyalar ta’limiy maqsadda 30 tagacha kichik lotin harfini qabul qiladi. Brauzer navigatsiyasi test muhitida ERR_BLOCKED_BY_ADMINISTRATOR bilan bloklandi. Masalalar banki 5-bosqichda to‘ldiriladi.

## 4.4-bosqich — Daraxtlar va avtomatlar

Joriy versiya 30 ta dars, 300 ta quiz savoli, 99 ta lug‘at atamasi, 77 algoritmik juftlik (154 Java/Python dasturi), 30 dars laboratoriyasi va oldingi 20 Step Player vizualizatorini o‘z ichiga oladi. Yangi marshrutlar: `#/dars/trie`, `#/dars/trie-game`, `#/dars/aho-corasick`, `#/dars/aho-dp`, `#/dars/sam`, `#/dars/sam-app`.

Lokal ishga tushirish: `python -m http.server 8000`; `http://localhost:8000/#/darslar`. ZIP ichidagi fayllar GitHub Pages ildiziga joylanadi; build shart emas. Qayta yig‘ish: `python -m pip install -r manba/requirements.txt`, `python manba/build.py`.

Yangi manbalar: `manba/darslar/04-avtomatlar/`, `manba/quiz/`, `manba/kodlar-qoshimcha/`, `assets/js/automata-lab.js`. Yangi kodlar: aniq so‘z chastotasi, Grundy/XOR o‘yini, AC birinchi uchrash, AC matritsa darajalash, SAM chastota va leksikografik k-chi bo‘lak.

Sinovlar:

```bash
python manba/testlar/automata/test_programs.py
node manba/testlar/automata/test_content.js
python manba/testlar/visualizers/static_check.py
python manba/testlar/automata/browser.py
```

Oxirgi buyruq uchun Playwright va Chromium kerak. Muhitdagi administrator siyosati navigatsiyani blokladi; mobil, oflayn va clipboard sinovlari tasdiqlanmagan. Yangi laboratoriyalar jadvalga asoslangan; Trie, AC va SAM uchun avvalgi Step Player mavjud. Matritsa dasturi kichik avtomatlar (V ≤ 80) uchun; Grundy dasturi mustaqil normal-play tokenlar uchun. SAM darsida qurilish to‘g‘riligi isboti keltirilgan, chiziqli vaqt teoremasining to‘liq amortizatsion isboti keltirilmagan. Masalalar banki hali 5-bosqichda. Batafsil hisobot: `manba/testlar/automata/TEST_REPORT.md`.

## 4.5-bosqich — Suffiks tuzilmalari

To‘rtta yangi dars: `#/dars/suffix-array`, `#/dars/kasai`, `#/dars/suffix-app`, `#/dars/suffix-tree`. Endi 34 dars va 340 quiz savoli bor. Yangi Java/Python juftliklari: `kasai-array`, `suffix-kth`, `ukkonen`. Oldingi `suffix-tree` offline SA/LCP algoritmi saqlangan, `ukkonen` esa haqiqiy onlayn variant. Kichik lotin alifbosi, sentinel kirishda bo‘lmasligi kerak. Yangi jadval laboratoriyalari `assets/js/suffix-lab.js` da; avvalgi Step Player LCP konvensiyasi oldingi qo‘shni bilan, yangi dars va laboratoriyalar esa keyingi qo‘shni bilan ishlaydi.

```bash
python manba/build.py
python manba/testlar/suffixes/test_programs.py
node manba/testlar/suffixes/test_content.js
python manba/testlar/suffixes/test_tree_structure.py
python manba/testlar/visualizers/static_check.py
python manba/testlar/suffixes/browser.py
```

Java strukturaviy testini alohida vaqtinchalik papkaga kompilyatsiya qiling (`mkdir tree-check`):

```bash
javac --release 21 -encoding UTF-8 -d tree-check manba/kodlar-qoshimcha/ukkonen/Main.java manba/testlar/suffixes/TreeCheck.java
java -cp tree-check TreeCheck
```

Sinovlarning batafsil hisoboti: `manba/testlar/suffixes/TEST_REPORT.md`. Chromium navigatsiyasi administrator siyosati bilan bloklangan; brauzerga bog‘liq amallar amaliy tasdiqlanmagan. Eng uzun takror va ikki satrning umumiy qism satri SA orqali nazariy tushuntirilgan; ular uchun bu bosqichda yangi alohida dasturlar yozilmagan. Ukkonen dasturlari qirralar sonini chiqaradi, to‘liq tuzilma testlarda tekshiriladi.

## 4.6-bosqich — Tuzilish va kombinatorika

Joriy versiya: 37 dars, 370 quiz, 126 atama, 83 Java/Python juftligi (166 dastur), 37 dars laboratoriyasi, 20 avvalgi Step Player. Yangi darslar: `#/dars/booth`, `#/dars/duval`, `#/dars/runs`.

Yangi dasturlar `manba/kodlar-qoshimcha/booth-classic`, `duval-rotation`, `main-lorentz` papkalarida. Klassik Booth failure-jadvalli va noto‘g‘ri erta chiqish shartisiz; avvalgi ikki nomzodli kod saqlangan. Main–Lorentz siqilgan guruhlar asosida kvadrat interval sonini O(n log n) vaqtda hisoblaydi. Runs nazariy yoritiladi va kichik kirishlar uchun aniq, sodda laboratoriya mavjud; optimal chiziqli runs enumeratori ushbu bosqichda yozilmagan.

```bash
python -m pip install -r manba/requirements.txt
python manba/build.py
python manba/testlar/combinatorics/test_programs.py
node manba/testlar/combinatorics/test_content.js
python manba/testlar/visualizers/static_check.py
python manba/testlar/combinatorics/browser.py
```

Dars matnlari `manba/darslar/06-kombinatorika/`, quizlar `manba/quiz/`, interaktiv jadval algoritmlari `assets/js/combinatorics-lab.js` da. Brauzer testini Playwright va Chromium bilan bajaring. Bu muhitda administrator siyosati navigatsiyani blokladi, shu sabab mobil/oflayn va boshqa brauzer funksiyalari tasdiqlanmagan. Batafsil natijalar: `manba/testlar/combinatorics/TEST_REPORT.md`.


## 4.7-bosqich — Satrlarda dinamik dasturlash

42 ta dars, 420 ta quiz savoli, 139 ta atama. Yangi beshta dars: LCS, Edit Distance va Hirschberg, Distinct Subsequences, Wildcard va Regex, Subsequence Automaton. 4.6 arxividagi barcha manba fayllari saqlangan; integratsiya fayllari yangilangan.

- Darslar: `manba/darslar/07-dp/`; laboratoriyalar: `assets/js/dp-lab.js`.
- Yangi dasturlar: `lcs-linear`, `hirschberg-edit`, `subseq-target-count`, `subseq-sparse` (`manba/kodlar-qoshimcha/`).
- Hirschberg dasturi birlik narxli Levenshtein optimal tekislashini chiqaradi (ikki qator, defis bo‘shliqni anglatadi). O(m+log(n+1)) ishchi xotira, O(n+m) chiqish. Klassik LCS Hirschberg g‘oyasi nazariy izohlangan, alohida LCS Hirschberg dasturi bu bosqichda yo‘q.
- Laboratoriyalar 0–24 kichik lotin harfini qabul qiladi; wildcard va regex faqat darsda ta’riflangan grammatikani ishlatadi.

```bash
python -m http.server 8000
# Brauzer: http://localhost:8000/#/darslar
python -m pip install -r manba/requirements.txt
python manba/build.py
python manba/testlar/dp/test_programs.py
node manba/testlar/dp/test_content.js
python manba/testlar/visualizers/static_check.py
python manba/testlar/dp/browser.py
```

Brauzer sinovi administrator siyosati bilan bloklandi; mobil/oflayn/clipboard tekshiruvlari tasdiqlanmagan. Batafsil: `manba/testlar/dp/TEST_REPORT.md`.

## 4.8-bosqich — Satrlar va ma’lumotlar tuzilmalari

45 ta dars, 450 ta izohli savol va 153 ta lug‘at atamasi. Nazariy o‘quv dasturining sakkizinchi moduli: ikki modulli segment hash, Mo algoritmi, rekursiv parser. Oldingi dasturlar va darslar saqlangan.

- Yangi darslar: `manba/darslar/08-tuzilmalar/`; interaktiv jadvallar: `assets/js/structures-lab.js`.
- Yangi dasturlar: `segment-double-hash`, `mo-pairs`, `parser-extended` (`manba/kodlar-qoshimcha/`). Segment hash ehtimoliy; ikki modul ham mutlaq kolliziyasizlikni kafolatlamaydi. Mo statik offline so‘rovlarga mo‘ljallangan. Parser +, -, *, unary, ko‘p xonali ASCII sonlar va qavslarni qo‘llaydi; chuqurlik 100, natija mod 1000000007, sintaksis xatosi ERROR. Bo‘lish va to‘liq dasturlash tili grammatikasi yo‘q.
- Laboratoriyalarda satr 32 ta kichik lotin harfigacha, amallar 40 tagacha, parser 300 belgigacha. Interaktiv jadval, alohida Step Player emas.

```bash
python -m http.server 8000
# http://localhost:8000/#/darslar
python -m pip install -r manba/requirements.txt
python manba/build.py
python manba/testlar/structures/test_programs.py
python manba/testlar/structures/test_stress.py
node manba/testlar/structures/test_content.js
python manba/testlar/visualizers/static_check.py
python manba/testlar/structures/browser.py
```

Brauzer sinovi bu muhitda administrator siyosati tufayli bloklandi. 45 nazariy dars tayyor, lekin tashqi masalalar banki, Kanban, global qidiruv va yakuniy PWA QA keyingi bosqichlarda. Batafsil: `manba/testlar/structures/TEST_REPORT.md`.

## 5-bosqich — Masalalar banki va Kanban

481 ta katalog/rasmiy manba asosidagi masala: Codeforces 113, AtCoder 102, CSES 43, LeetCode 223. 45 darsga jami 680 ta biriktirish (har darsda 10–20). Besh masala faqat umumiy bankda. Har yozuvda ID, asl nom, rasmiy URL, qiyinlik, manba, o‘zbekcha ishora va yig‘iladigan qisqa tahlil. Ba’zi mashqlar muqobil algoritm yoki o‘xshash g‘oyani mashq qiladi. 744E uchun tahlil dastlabki yo‘nalish sifatida belgilangan.

- `#/` — o‘quv yo‘li va bugungi/kechikkan takrorlashlar.
- `#/masalalar` — qidiruv, platforma, daraja, modul, dars, status, takrorlash filtrlari va sahifalash.
- `#/masala/cses-1753` — masala tafsiloti, rasmiy havola, ishora, yashirin tahlil va progress.
- `#/doska` — 8 ustun; desktopda tutqichni tortish, mobil/klaviaturada status select; kartada izoh, sana, tarix. Ustunlar 30 tadan ochiladi.
- `#/statistika` — modul va manba bo‘yicha progress, status taqsimoti va quiz ballari.

Dars va masala progressi avvalgi `satrlab-viz-v1` localStorage yozuvida saqlanadi. Eksport/import darslar, masalalar, vizualizatorlar va mavzuni birlashtiradi. Import mavjud progressni almashtiradi; oldin eksport orqali zaxiralash tavsiya etiladi. Saqlash kvotasi brauzerga bog‘liq; lokal ma’lumotlar qurilmalar orasida avtomatik sinxronlanmaydi.

```bash
python -m http.server 8000
# http://localhost:8000/#/masalalar
python -m pip install -r manba/requirements.txt
python manba/build.py
node manba/testlar/bank/test_bank.js
python manba/testlar/visualizers/static_check.py
# Ixtiyoriy haqiqiy brauzer sinovlari (Playwright va Chromium kerak):
python manba/testlar/bank/browser.py
python manba/testlar/bank/browser_dom.py
python manba/testlar/bank/app_dom.py
```

Manba va tekshirish tafsilotlari: `manba/masalalar/README.md`. API tarmoqdan yuklanmagan; har URL individual HTTP/premium tekshiruvidan o‘tmagan. Yechimlar qisqa mustaqil tahlil, judge da tekshirilgan to‘liq kodlar emas. HTTP Chromium navigatsiyasi bloklandi, biroq ajratilgan haqiqiy Chromium DOM sinovida drag-and-drop, 390px mobil, filtrlar va darslar, test-storage bilan app eksport/import o‘tdi. Batafsil: `manba/testlar/bank/TEST_REPORT.md`.
