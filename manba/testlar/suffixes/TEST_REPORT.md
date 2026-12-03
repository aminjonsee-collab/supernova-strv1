# SatrLab — 4.5-bosqich: Suffiks tuzilmalari

## Kontent

| Dars | Nazariya (so‘z) | Quiz bilan | Dastur | Savol |
|---|---:|---:|---:|---:|
| Suffiks massiv — ikkilantirish va radix | 1519 | 1745 | 4 | 10 |
| Kasai, LCP va Sparse Table | 1568 | 1773 | 4 | 10 |
| Suffiks massiv — amaliy qo‘llanishlar | 1517 | 1720 | 4 | 10 |
| Suffiks daraxti va Ukkonen | 1681 | 1918 | 4 | 10 |

Jami yangi nazariya: 6285 so‘z; quiz bilan 7156. 34 dars, 340 savol, 114 lug‘at yozuvi. Nazariya va quiz bilan so‘z hajmi build orqali tekshirildi. Ikki jadvalli misol va yig‘iladigan isbot har darsda mavjud.

## Dasturlar va benchmark

Muhit: Python 3.13.5; openjdk version "21.0.12.1" 2026-08-18; Node.js 22.16.0.

16 dastur × 100 = 1600 tasodifiy oracle sinovi; 50 maxsus sinov; 16 CLI namunasi; 16 benchmark, 8 tillararo moslik. Hammasi PASS.

| ID | O‘lcham | Python (ms) | Java (ms) |
|---|---|---:|---:|
| suffix-array | n=100000 | 397.773 | 206.048 |
| suffix-radix | n=100000 | 407.448 | 124.553 |
| kasai | n=q=50000 | 211.421 | 114.526 |
| kasai-array | n=100000 | 411.141 | 194.994 |
| suffix-app | n=100000 | 438.282 | 107.039 |
| suffix-kth | n=100000 | 631.891 | 118.232 |
| suffix-tree | n=100000 | 462.367 | 121.597 |
| ukkonen | n=100000 | 196.386 | 50.466 |

Bir martalik solve() o‘lchovi; JVM ishga tushishi, stdin/stdout va test generatsiyasi kiritilmagan. Katta javoblar ikki til orasida solishtirildi, mustaqil oracle katta inputda bajarilmadi. PyPy/xotira o‘lchovi yo‘q.

## Laboratoriya va strukturaviy testlar

- JS: 400 random, 1020 exhaustive (0–7 uzunlikdagi ikkilik satrlar, Kasai bo‘sh satr uchun a ishlatadi), 40 quiz validatsiyasi, 6 yaroqsiz input — PASS.
- Ukkonen Python: 511 exhaustive (0–8 uzunlik), 100 random — PASS.
- Ukkonen Java: 511 exhaustive, 100 random — PASS.
- Strukturaviy tekshiruv: barcha barg yo‘llari suffikslar bilan aynan mos, qirra chegaralari, ichki tugun darajasi, suffix link yorlig‘i, tugunlar chegarasi.
- JS Ukkonen: qirralar soni siqilgan brute-force trie bilan ham solishtirildi.
- Regressiya: 2120 avvalgi vizualizator testi va Step Player; 744 asoslar kontent/lab; 1200 moslashtirish random; 1775 palindrom random/exhaustive; 1110 avtomatlar random/exhaustive — PASS.
- HTML, manifest va 19 kesh yo‘li — PASS. Build qayta bajarilganda content.js, highlight.css, sw.js hash qiymatlari teng.
- Chromium: FAIL (muhit cheklovi) `net::ERR_BLOCKED_BY_ADMINISTRATOR`. Mobil, klaviatura/clipboard, progress va oflayn sinovlar tasdiqlanmagan.

## Fayllarni saqlash

526 eski faylning 518 tasi baytma-bayt saqlandi. O‘chirilgan: 0. Yangilangan: 8.

- `README.md`
- `assets/js/content.js`
- `index.html`
- `manba/catalog-qoshimcha.json`
- `manba/curriculum.json`
- `manba/lugat.json`
- `manba/testlar/automata/test_content.js`
- `sw.js`

## Cheklovlar

- Avvalgi barcha algoritmik dasturlar saqlangan, bu bosqichda faqat suffiks modulidagi dasturlar qayta sinovdan o‘tdi.
- LCP Step Player avvalgi qo‘shni (n element), darslar va yangi laboratoriya keyingi qo‘shni (n−1 element) konvensiyasida.
- Ukkonen uchun yangi qadamlar jadvali mavjud; alohida SVG Step Player yo‘q. Dasturlar daraxt qirralari sonini chiqaradi; qidirish va umumiy qism satr nazariy kengaytma.
- Eng uzun takror, ikki satr LCS substring, ko‘p k so‘rovlari nazariy yoritilgan; alohida yangi Java/Python yechimlar kiritilmagan.
- Tashqi masalalar banki, Kanban, global qidiruv va mahalliy shriftlar keyingi bosqichlarda.
