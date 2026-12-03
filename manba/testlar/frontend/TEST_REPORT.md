# SatrLab 6 — frontend va integratsiya sinov hisoboti

## Yetkazilgan natija

Vanilla JavaScript statik sayt, 8 modul, 45 dars, 450 quiz savoli, 90 Java va 90 Python dasturi, 20 Step Player, 45 laboratoriya, 481 masala va 153 lug‘at atamasi saqlandi. Masalalar bankida 680 darsga biriktirish bor. 5-bosqichdagi masala manbalari va yechim tahlillari o‘zgartirilmagan.

Yangi `workspace.js`: bosh sahifa, progress va takrorlashlar, 8 modul/45 katakli interaktiv xarita, 1 468 yozuvli global qidiruv, 33 masala turi va 5 shartli tavsiya variantlari, 90 dastur juftligidan iborat shablon/complexity kutubxonasi, sozlamalar. 8 asosiy shablon: fast I/O, double hash, Mersenne hash, prefix, Z, radix SA, AC, char[]/list interval reversali. Shablonlar sinovdan o‘tgan mavjud to‘liq dasturlarni qayta ishlatadi; har birini yangi, mustaqil umumiy-purpose kutubxona sifatida yozmadik.

Yangi `workspace.css`: indeksli lentalar, neutral light/dark palitra, aniq holat ranglari, gorizontal desktop doska va vertikal mobil doska, sticky header, mobil menyu va dars mundarijasi, fokus konturi, modal qidiruv, reduced-motion. Mavzu birinchi tashrifda tizim sozlamasiga mos, keyingi tanlov progress bilan saqlanadi. Asosiy sahifalarda noscript, skip link, aria-current, aria-label va jonli status mavjud.

## Avtomatik sinovlar

| Sinov | Natija |
|---|---|
| Qidiruv, shablonlar, algoritm tavsiyalari | 1 524 / 1 524 |
| Barcha masalani ID bo‘yicha qidirish | 481 / 481 (yuqoridagi son tarkibida) |
| Barcha darsni qidirish | 45 / 45 (tarkibida) |
| Markdown bo‘lim anchorlari | 488 / 488 (tarkibida) |
| Atamalarni indekslash | 153 / 153 (tarkibida) |
| Shablon manba bog‘lanishi | 90 / 90 (tarkibida) |
| Algoritm yordamchisi shart kombinatsiyalari | 264 / 264 (tarkibida) |
| Service worker simulyatsiyasi | 7 / 7 guruh |
| Font installer sun’iy tar sinovi | 4 / 4 guruh |
| Tanlangan matn/fon kontrast juftliklari | 12 / 12, minimum 5.08:1 |
| Chromium DOM integratsiyasi | 19 / 19 guruh |
| Avvalgi vizualizatorlar | 2 120 / 2 120 + player PASS |
| Asoslar kontent va lab | 744 / 744 |
| Moslashtirish lab random | 1 200 / 1 200 |
| Palindrom lab random/exhaustive | 1 775 / 1 775 |
| Avtomatlar lab random/exhaustive | 1 110 / 1 110 |
| Suffiks lab random/exhaustive | 1 420 / 1 420 |
| Kombinatorika lab random/exhaustive | 1 833 / 1 833 |
| DP lab random/exhaustive | 1 561 / 1 561 |
| Tuzilmalar lab random/exhaustive | 554 / 554 |
| Bank va progress | 2 588 / 2 588 |
| Takroriy build | content.js, highlight.css va sw.js SHA256 bir xil |
| Statik HTML, manifest, kesh | 27 / 27 kesh yo‘li mavjud |

Sinov dalillari: `workspace-results.json`, `worker-results.json`, `font-setup-results.json`, `contrast-results.json`, `dom-results.json`, `http-results.json`, `regression.log`, `visualizer-regression.json`, `build-repeat.txt`, `static-results.txt`, `build.log`. Python 3.13.5, Node.js 22.16.0, Chromium/Playwright. Java/Python algoritmlarining oldingi natijalari saqlangan, bu bosqichda 180 dastur qayta ishga tushirilmagan.

## Brauzer QA

Ajratilgan Chromium DOM muhitida real HTML va barcha lokal CSS/JS in'eksiya qilindi; test storage va clipboard ishlatildi. 19 guruh: desktop home va roadmap, roadmap toggle, Ctrl+K, qidiruv turi/Enter, progress/due, Escape/fokus, dars bo‘limiga fokus, yordamchi va jadval, shablon filtrlari/til/copy, lug‘at, barcha 45 dars va ularning masalalari, barcha 20 Step Player, filtrlangan Kanban uchun real pointer drag/drop, dark tema, 390px mobil menyu, dars mundarijasi, Kanban select, JSON Blob eksport/import, noma’lum marshrut, pageerror yo‘q. Guruhlar ko‘p assertionni o‘z ichiga oladi. Dastlab Escape qidiruv matnini tozalab, dialogni yopmadi; aniq keydown handler bilan tuzatildi va qayta sinovdan o‘tdi. Drag/drop qayta sinovi bir viewportga sig‘adigan qo‘shni ustunlar orasida bajarildi.

Skrinshotlar: `home-desktop.png`, `chooser-desktop.png`, `templates-desktop.png`, `home-mobile-dark.png`, `lesson-mobile-dark.png`, `board-mobile-dark.png`. Desktop 1440×900, mobil 390×844. Bosh sahifa, yordamchi, mobil dars va mobil doska ko‘zdan kechirildi. Tekshirilgan mobil marshrutlarda document scrollWidth <= innerWidth. Toast vaqtincha skrinshotlarda ko‘rinishi mumkin. To‘liq WCAG, screen reader va barcha viewport kombinatsiyalari bo‘yicha audit emas.

## PWA va WOFF2

Manifest start_url `./#/`, scope `./`, education kategoriyasi, 3 shortcut. SW kesh kaliti registration scope bilan ajratiladi; faqat o‘z loyihasining eski scope-keyli keshlarini tozalaydi. Avvalgi global satrlab- keshlar avtomatik o‘chirilmaydi (boshqa loyihaga zarar bermaslik uchun). Cross-origin, scope tashqarisi va POST so‘rovlarini ushlamaydi. Yo‘q JS/CSS uchun HTML qaytarmaydi. Navigatsiya fallback keshga tayangan. Worker template ham build hashiga kiradi.

Haqiqiy HTTP subpath sinovi `net::ERR_BLOCKED_BY_ADMINISTRATOR` sabab navigatsiya bosqichida to‘xtadi. Shu sabab localStorage real reload, PWA o‘rnatish, service worker real offline reload, diskka yuklash va real clipboard tasdiqlanmagan. Mock SW va DOM testlari bularning to‘liq o‘rnini bosmaydi. `browser_http.py` haqiqiy serverda qayta bajarish uchun mavjud.

WOFF2 binar fayllari arxivga kiritilmagan. `manba/install_fonts.py` internet mavjud kompyuterda Fontsource Inter 5.2.6 va JetBrains Mono 5.1.1 latin/latin-ext fayllari va litsenziyalarini o‘rnatadi; build ularni SW ro‘yxatiga oladi. Runtime tarmoq/CDN talab qilmaydi; dastlab tizim shriftlari ishlatiladi. Installer sun’iy tar bilan tekshirildi, real yuklash tekshirilmadi. Manba: https://fontsource.org/fonts/inter/use, https://fontsource.org/fonts/jetbrains-mono/use, https://app.unpkg.com/@fontsource/inter@5.2.6, https://app.unpkg.com/@fontsource/jetbrains-mono@5.1.1.

## Saqlanish

5-bosqichdagi 696 fayldan 687 tasi baytma-bayt bir xil, 9 tasi integratsiya sabab yangilangan: README, index, app, bank, lessons, build, SW template, manifest, SW. 551 ta himoyalangan kod/dars/quiz/masala manba fayli o‘zgarmagan. Hech biri o‘chirilmagan. `content.js` ham eski arxiv bilan bir xil. `preservation.json` dalillarni saqlaydi. Avvalgi regression natijalari fayllari saqlanib, 6-bosqich natijasi alohida frontend papkasiga yozilgan.

## Keyingi bosqich

Yakuniy QA: HTTP/PWA real sinovi, URL/Premium tekshirish, 180 dasturni qayta sinash, PyPy/xotira, anti-hash, to‘liq accessibility va yakuniy GitHub Pages nashr tekshiruvi. 6-bosqich doirasida sayt ishlab chiqildi, ammo bu cheklovlar sabab production QA yakunlangan deb hisoblanmaydi.
