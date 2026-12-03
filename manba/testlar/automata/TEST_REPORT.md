# SatrLab 4.4 — Daraxtlar va avtomatlar: test hisoboti

Muhit: Python 3.13.5; openjdk version "21.0.12.1" 2026-08-18; Node.js 22.16.0. Yangi modul avvalgi 4.3 arxivdan yig‘ildi. Darslar, dasturlar, quiz va laboratoriyalar tayyor statik `content.js` ga integratsiya qilingan.

## Darslar va build

| Dars ID | Nazariya (so‘z) | Quiz bilan (so‘z) | Dasturlar | Quiz |
|---|---:|---:|---:|---:|
| trie | 1516 | 1715 | 4 | 10 |
| trie-game | 1550 | 1740 | 4 | 10 |
| aho-corasick | 1505 | 1708 | 4 | 10 |
| aho-dp | 1508 | 1695 | 4 | 10 |
| sam | 1552 | 1719 | 4 | 10 |
| sam-app | 1531 | 1715 | 4 | 10 |
| Jami | 9162 | 10292 | 24 | 60 |

Build 30 dars, 99 atama, 0 tashqi masala va 18 kesh yo‘lini yig‘di. `content.js`, `highlight.css` va `sw.js` qayta yig‘ilganda SHA-256 qiymatlari bir xil bo‘ldi. HTML, manifest va service worker kesh yo‘llari statik tekshiruvdan o‘tdi. 6 yangi darsning har birida ikki jadval, yig‘iladigan isbot, 2 kod jufti, 10 izohli quiz, 5 tuzoq va 4 pattern mavjud.

## Java va Python

12 juftlik (24 dastur, shundan 6 juft yangi) kompilyatsiya/ishga tushirish orqali tekshirildi. 2 400 tasodifiy sinov (har dasturga 100), 54 maxsus sinov (27 har tilda), 24 stdin/stdout namuna va 24 benchmark muvaffaqiyatli. Katta kirishlar uchun ikki til javoblari 12/12 mos. Brute-force etalonlar: lug‘atni to‘liq tekshirish, tokenlarning butun o‘yin holatlari rekursiyasi, sodda substring qidirish, ikkilik satrlar enumeratsiyasi, turli substringlar to‘plami va saralash. `aho-matrix` uchun n=10^18 holatida mustaqil Fibonacci tez ikkilantirish va modular darajalash sinovlari ham o‘tdi.

| Dastur | Katta test hajmi | Python ms | Java ms | Random (ikki til) | Maxsus (ikki til) |
|---|---|---:|---:|---:|---:|
| trie | n=q=20000, /s/=10 | 146.496 | 39.944 | 200/200 | 2/2 |
| trie-exact | n=q=20000, /s/=10 | 59.884 | 28.982 | 200/200 | 2/2 |
| trie-game | 20000 so‘z, /s/=10 | 33.632 | 12.363 | 200/200 | 4/4 |
| trie-grundy | 20000 so‘z va token | 44.197 | 31.690 | 200/200 | 4/4 |
| aho-corasick | n=100000, q=10000, /p/=8 | 31.008 | 10.793 | 200/200 | 2/2 |
| aho-first | n=100000, q=10000, /p/=8 | 35.214 | 16.901 | 200/200 | 4/4 |
| aho-dp | n=500, q=40, /p/=8 | 10.098 | 4.870 | 200/200 | 6/6 |
| aho-matrix | n=10^18, q=5, /p/=6 | 52.080 | 2.573 | 200/200 | 8/8 |
| sam | n=100000 | 177.760 | 32.338 | 200/200 | 6/6 |
| sam-occ | n=100000, q=10000, /p/=8 | 366.297 | 56.559 | 200/200 | 4/4 |
| sam-lcs | n=m=100000 | 319.967 | 93.365 | 200/200 | 4/4 |
| sam-kth | n=100000, k=123456789 | 509.641 | 108.561 | 200/200 | 8/8 |

Vaqtlar `solve()` ning bir martalik o‘lchovi, JVM start, stdin/stdout va test generatsiyasi kiritilmagan. Kirish hajmlari o‘quv dasturlari uchun tanlangan, online judge maksimal chegaralari emas. Katta benchmark natijalari asosan tillararo solishtirilgan; brute force faqat kichik testlarda, maxsus etalon formulalar ayrim katta testlarda ishlatilgan. PyPy, xotira sarfi va rasmiy judge acceptance o‘lchanmagan.

## JavaScript va regressiya

| Tekshiruv | Natija |
|---|---:|
| 6 yangi lab random | 600/600 |
| SAM va SAM-app: 0..7 uzunlikdagi barcha ikkilik satrlar | 510/510 |
| Noto‘g‘ri kirishni rad etish | 7/7 |
| Quiz validatsiyasi | 60/60 |
| Dars kontenti | 6/6 |
| Avvalgi 20 vizualizator | 2120/2120 |
| Step Player | PASS |
| Asoslar kontent/quiz/lab | 744/744 |
| Moslashtirish random | 1200/1200 |
| Palindromlar random + exhaustive | 1775/1775 |

SAM laboratoriyasida endpos sinflari, havolalarda len kamayishi, qirralarda len ortishi va holatlar chegarasi ham mustaqil tekshirildi. AC laboratoriyasida har failure/dictionary havolasi bevosita suffikslarni solishtirib tekshirildi. 4.3 kontent testidagi aynan 24 dars sharti yangi modullar qo‘shilishi uchun kamida 24 ga almashtirildi. Avvalgi Java/Python kutubxonasining faqat ushbu modulga tegishli olti juftligi qayta sinovdan o‘tdi; qolgan kodlar aynan saqlangan.

## Fayllarning saqlanishi

Oldingi 473 fayldan 465 tasi baytma-bayt o‘zgarmagan, hech biri o‘chirilmagan. 8 ta integratsiya fayli yangilandi:

- `README.md`
- `assets/js/content.js`
- `index.html`
- `manba/catalog-qoshimcha.json`
- `manba/curriculum.json`
- `manba/lugat.json`
- `manba/testlar/palindromes/test_content.js`
- `sw.js`

## Brauzer va cheklovlar

Chromium/Playwright sinoviga urinildi, ammo `Page.goto: net::ERR_BLOCKED_BY_ADMINISTRATOR` xatosi tufayli birinchi navigatsiya bloklandi. Shuning uchun haqiqiy brauzerdagi 390 px mobil, qorong‘i mavzu, clipboard, konsol, import/eksport va oflayn PWA tekshiruvlari tasdiqlanmagan. `browser.py` va `browser-results.json` arxivda mavjud.

Yangi oltita laboratoriya interaktiv hisoblanadigan jadval shaklida. Ular alohida oltita Step Player emas; Trie, AC va SAM uchun 3-bosqichdagi vizualizatorlarga havola berilgan. Kichik lotin alifbosi va o‘quv hajmi cheklovlari bor. AC matritsa darajalash dasturi V ≤ 80 uchun, token o‘yini mustaqil normal-play qoidasi uchun. SAM to‘g‘rilik isboti mavjud, ammo klassik chiziqli vaqt teoremasining to‘liq amortizatsion isboti alohida keltirilmagan. Dasturlarning barcha qatorlari kengaytirilgan izohga ega emas. Tashqi masalalar banki, to‘liq Kanban, global qidiruv, WOFF2 va avvalgi modullardagi qolgan cheklovlar keyingi bosqichlarda.

## Qayta ishlatish

```bash
python -m pip install -r manba/requirements.txt
python manba/build.py
python manba/testlar/automata/test_programs.py
node manba/testlar/automata/test_content.js
python manba/testlar/visualizers/static_check.py
python -m http.server 8000
```

Brauzer: `http://localhost:8000/#/darslar`. To‘liq test natijalari `program-results.json`, `lab-results.json`, `build-results.txt`, `preservation.json`, `visualizer-regression.json` va `browser-results.json` da.
