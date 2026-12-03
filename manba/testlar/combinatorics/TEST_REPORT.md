# SatrLab — 4.6-bosqich: Tuzilish va kombinatorika

## Kontent

| Dars | Nazariya (so‘z) | Quiz bilan | Dastur | Savol |
|---|---:|---:|---:|---:|
| Klassik Booth | 1669 | 1896 | 4 | 10 |
| Lyndon va Duval | 1706 | 1920 | 4 | 10 |
| Runs va Main–Lorentz | 1799 | 1987 | 4 | 10 |

Jami yangi nazariya: 5174 so‘z; quiz bilan 5803. 37 dars, 370 savol, 126 atama, 166 dastur. Har darsda kamida ikki jadvalli misol, yig‘iladigan isbot, ikki dastur juftligi, laboratoriya va 10 savol. Build so‘z chegarasini va quiz formatini tekshirdi.

## Dasturlar

Python 3.13.5, OpenJDK 21.0.12.1, Node.js 22.16.0. Oltita juftlik (12 dastur): 1200 random, 144 maxsus, 12 CLI, 6138 exhaustive (3 yangi juftlik, 0–9 uzunlikdagi barcha 1023 ikkilik satr har til uchun), 12 benchmark, 6 katta tillararo moslik — PASS. Dasturlar mustaqil brute-force oracle bilan tekshirildi: minimal rotatsiyalarni yaratish; barcha Lyndon bo‘linishlarini tekshirish; barcha kvadrat intervallarni sanash. Bir xil harfli katta benchmarklarda n²//4 formulasi ham tekshirildi. Klassik Booth uchun alfa, aaba, aaaba kontrmisollari alohida sinovga kiritildi.

| ID | O‘lcham | Python (ms) | Java (ms) |
|---|---|---:|---:|
| booth | n=200000 | 40.948 | 25.091 |
| booth-classic | n=200000 | 83.241 | 2.069 |
| duval | n=200000 | 20.474 | 8.238 |
| duval-rotation | n=200000 | 48.729 | 1.014 |
| runs-basic | n=2000 (bir xil) | 567.253 | 15.268 |
| main-lorentz | n=100000 (bir xil) | 1792.047 | 323.324 |

Bir martalik solve() o‘lchovi. I/O, JVM start, test generatsiyasi kiritilmagan; JIT holati va GC vaqtga ta’sir qiladi. PyPy va xotira alohida o‘lchanmagan. Test hajmlari rasmiy judge maksimumlari emas. Main–Lorentz 100 000 ta a uchun 2 500 000 000 kvadratni hisoblaydi, chiqish bitta son.

## Laboratoriyalar va regressiya

- 300 random, 1533 exhaustive (3 laboratoriya × 511 ikkilik satr, 0–8 uzunlik), 18 maxsus, 3 yaroqsiz kirish — PASS.
- Booth minimumi; Duval rekonstruksiya, xos suffikslar va o‘smaydigan tartib; Main–Lorentz guruhlarini ochib barcha (start,p) juftliklarini brute force bilan solishtirish; runs uchun kvadratlarni minimal davr bilan maksimal kengaytiruvchi mustaqil oracle.
- 30 quiz: to‘g‘ri/noto‘g‘ri ball, variantlar va tushuntirish validatsiyasi; barcha uch darsning ikki jadvali, isbot bloki va kod bog‘lanishlari — PASS.
- Avvalgi 20 vizualizator (2120), Step Player, asoslar (744 kontent/lab), moslashtirish (1200 random), palindromlar (1775 random/exhaustive), avtomatlar (1110 random/exhaustive), suffikslar (1420 random/exhaustive) — PASS. Avvalgi Java/Python dasturlarining faqat ushbu modulga tegishli oltita juftligi qayta bajarildi; qolganlari saqlangan.
- Takroriy build: content.js, highlight.css, sw.js baytma-bayt bir xil. HTML, manifest va 20 kesh yo‘li — PASS.

## Fayllarni saqlash

564 oldingi fayl, 556 baytma-bayt aynan saqlangan, 8 integratsiya uchun yangilangan, 0 o‘chirilgan. Oldingi barcha Java/Python kodlari, Markdown darslar, quizlar va algoritm/Step Player fayllari o‘zgarmagan.

Yangilangan: `README.md`, `assets/js/content.js`, `index.html`, `manba/catalog-qoshimcha.json`, `manba/curriculum.json`, `manba/lugat.json`, `manba/testlar/suffixes/test_content.js`, `sw.js`. Suffiks kontent testida darslar soni aynan 34 emas, kamida 34 bo‘lishi belgilandi. Oldingi vizualizator test natijasi saqlandi, yangi regressiya nusxasi shu modul papkasida.

## Cheklovlar

Playwright Chromium brauzeri ochildi, ammo Page.goto `net::ERR_BLOCKED_BY_ADMINISTRATOR` bilan bloklandi. Hech qanday browser smoke tekshiruvi muvaffaqiyatli bajarilmagan; mobil, qorong‘i mavzu, clipboard, import/eksport, oflayn rejim tasdiqlanmagan. Qayta ishlatish uchun browser.py va xato hisoboti mavjud.

Runs nazariyasi, maksimal davr ta’rifi, Lyndon ildizi va LCE yondashuvi tushuntirilgan. To‘liq optimal runs enumeratori va runs teoremasining to‘liq isboti yo‘q. Kichik laboratoriyada runs bevosita enumeratsiya bilan topiladi, Java/Python dasturlari kvadrat sonini hisoblaydi. Laboratoriyalar 0–30 kichik lotin harfiga cheklangan va jadval shaklida; yangi alohida SVG Step Player yo‘q (Booth va Duval oldingi Step Player saqlangan). Tashqi masalalar banki, Kanban, global qidiruv va mahalliy shriftlar keyingi bosqichlarda. 

## Ma’lumotnomalar

- Kellogg S. Booth, muallifning xato va erta chiqish sharti izohi: https://www.cs.ubc.ca/~ksbooth/PUB/LCS.shtml
- Duval: https://cp-algorithms.com/string/lyndon_factorization.html
- Main–Lorentz: https://cp-algorithms.com/string/main_lorentz.html (Z indekslari va siqilgan guruh formulalari; moslashtirilgan hisoblash kodi).
- Runs teoremasi: https://arxiv.org/abs/1406.0263
