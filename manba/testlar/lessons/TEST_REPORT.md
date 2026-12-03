# SatrLab 4.1 — tekshiruv hisoboti

## Kontent

| Dars | Nazariy so‘zlar | Test bilan | Savol | Dastur |
|---|---:|---:|---:|---:|
| Belgilar va kodlash | 1589 | 1826 | 10 | 4 |
| String, StringBuilder, char[] va str | 1542 | 1770 | 10 | 4 |
| Tez kiritish va chiqarish | 1557 | 1809 | 10 | 4 |
| Leksikografik tartib | 1535 | 1760 | 10 | 4 |
| Ikki ko‘rsatkich va siljuvchi oyna | 1511 | 1741 | 10 | 4 |
| Prefiks sanash va anagrammalar | 1523 | 1772 | 10 | 4 |
| Qavslar ketma-ketligi | 1589 | 1784 | 10 | 4 |
| Jami | 10846 | 12462 | 70 | 28 |

So‘zlar Unicode so‘zlar bo‘yicha hisoblangan: HTML matnidan kod bloklari va inline kodlar chiqarib tashlangan; test bilan ustunida savol, variant va izohlar qo‘shilgan. Markdown manba matni har birida 1 500–2 500 so‘z chegarasida. Barcha darsda kamida ikki jadval, yig‘iladigan isbot, 5 tuzoq, 4 olimpiada patterni, 2 juft Java/Python dasturi, interaktiv mini-laboratoriya mavjud.

## Amalda bajarilgan avtomatik testlar

Muhit: Python 3.13.5; openjdk version "21.0.12.1" 2026-08-18; Node v22.16.0. Mistune 3.2.1 va Pygments 2.20.0.

| Tekshiruv | Natija |
|---|---|
| 14 dastur juftligi, har tilga 100 tasodifiy test | 2 800 / 2 800 |
| Stdin/stdout namuna (28 dastur) | 28 / 28 |
| Yangi 7 juft dastur katta testda Java/Python tengligi | 7 / 7 |
| Kontent, quiz, import ma’lumotini tozalash va 7 mini-lab | 744 / 744 (700 tasodifiy) |
| Avvalgi 20 vizualizator regressiyasi | 2120 / 2 120 |
| Step Player regressiyasi | PASS |
| JS sintaksisi | PASS |
| HTML, manifest, 15 ta service worker kesh yo‘li | PASS |
| Build takrorlanuvchanligi | 3 chiqish fayli baytma-bayt bir xil |

Tasodifiy testlar mustaqil oracle bilan solishtirildi. Katta window-at-most javobi yopiq formula bilan, Catalan javobi binomial formula bilan ham tekshirildi. Barcha avvalgi 96 dastur qayta testlanmadi; ulardan ushbu modulda foydalanilgan 14 tasi qayta testlandi, qolganlari saqlangan.

## Yangi dasturlar benchmarki

| ID | O‘lcham | Python (ms) | Java (ms) |
|---|---|---:|---:|
| encoding-count | n=200000 | 11.976 | 5.521 |
| strings-reverse-range | n=200000, to‘liq interval | 10.676 | 3.865 |
| fastio-sum | n=200000 | 46.113 | 40.310 |
| lexsort-max-lcp | q=50000, L=20 | 32.875 | 51.549 |
| window-at-most | n=200000 (long chegarasi) | 42.214 | 7.303 |
| anagram-prefix-count | n=q=100000 | 149.223 | 66.490 |
| brackets-catalan | n=2000 | 276.284 | 10.165 |

Bir martalik solve() o‘lchovlari, stdin/stdout va JVM ishga tushishi kirmaydi. O‘lchamlar o‘quv dasturlarining tanlangan katta testlari, judge maksimumlari emas. PyPy va xotira benchmarki bajarilmadi.

## Arxivning saqlanishi

2-bosqich arxividagi 247 fayldan 246 tasi baytma-bayt bir xil; README oldingi bosqichda kengaytirilgan. 3-bosqich arxividagi 266 fayldan 262 tasi baytma-bayt bir xil; 4 tasi integratsiya uchun o‘zgargan: `README.md`, `index.html`, `assets/js/app.js`, `sw.js`. Hech qanday eski fayl o‘chirilmagan. 254 ta oldingi `manba/` fayli, 96 ta oldingi dastur va test hisobotlari aynan saqlangan. 3-bosqich regressiya natijasining yangi nusxasi `visualizer-regression.json` da. Umumiy kutubxona 55 juft, 110 ta dastur.

## Brauzer sinovi va cheklovlar

Playwright Chromium orqali sahifa ochishga urinildi. Natija: **bloklandi** (`net::ERR_BLOCKED_BY_ADMINISTRATOR`). Birinchi navigatsiyadan o‘tilmadi, shuning uchun UI, 390px, qorong‘i/yorug‘ mavzu skrinshoti, clipboard, JSON import/export va oflayn ishlash brauzerda tasdiqlanmagan. `browser.py` va `browser-results.json` arxivda; ruxsatli muhitda qayta ishlating. Dars progressi, test, izoh va takrorlash sanasi saqlanishi kodga kiritilgan, score/import sanitizatsiyasi Node orqali tekshirilgan.

Masalalar banki (har darsga 10–20 tekshirilgan tashqi masala), global qidiruv, Kanban, to‘liq o‘quv xaritasi va mahalliy shriftlar keyingi bosqichlarga qoldirilgan. 34 atama tayyor, 80+ talik to‘liq lug‘at hali yakunlanmagan. 7 mini-lab jadval asosida ishlaydi; ular 20 ta Step Player vizualizatorining o‘rnini bosmaydi. Avvalgi algoritmik kengaytmalarning 2-bosqichda qayd etilgan cheklovlari saqlanadi.
