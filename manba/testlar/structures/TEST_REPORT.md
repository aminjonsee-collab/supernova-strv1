# SatrLab 4.8 — test va benchmark hisoboti

## Kontent va build

| Dars | Nazariy so‘z | Quiz bilan |
|---|---:|---:|
| Segment daraxtida ikki modulli hash | 1532 | 1779 |
| Satrlarda Mo algoritmi | 1580 | 1790 |
| Rekursiv tushish bilan parsing | 1591 | 1749 |

Jami: 4703 yangi nazariy so‘z, 30 savol, 3 laboratoriya. Butun loyiha: 45 dars, 72846 nazariy so‘z, 450 savol, 153 atama, 180 Java/Python dasturi, 20 oldingi Step Player, 45 dars laboratoriyasi.

Build.py ikki marta bajarildi; content.js, highlight.css va sw.js SHA-256 qiymatlari mos. HTML, manifest, .nojekyll va 22 kesh yo‘li tekshirildi.

## Dasturlar

Python 3.13.5; openjdk version "21.0.12.1" 2026-08-18; Node.js 22.16.0.

Har 6 juftlikning har bir tilida 100 tasodifiy test (jami 1200). Mustaqil etalon: intervalni teskari o‘qish, barcha indeks juftlarini tekshirish, Python AST orqali cheklangan operatorlarni hisoblash. 72 maxsus sinov, 12 CLI namuna, 12 benchmark; 6 katta testda tillararo javoblar mos. Qo‘shimcha 8 CLI stress sinovi: 100000 bir xil belgi → 4999950000 juft; parser 100 va 101 chuqurlik, 10000 raqamli son. Barchasi PASS.

| Algoritm | O‘lcham | Python ms | Java ms |
|---|---|---:|---:|
| segment-hash | n=50000, q=10000 | 174.739 | 48.661 |
| segment-double-hash | n=50000, q=10000 | 184.063 | 25.928 |
| mo | n=50000, q=4000 | 939.010 | 55.274 |
| mo-pairs | n=50000, q=4000 | 859.654 | 58.166 |
| parsing | 50000 operand | 13.324 | 3.405 |
| parser-extended | 50000 operand | 39.187 | 5.758 |

Bir martalik solve() o‘lchovlari; JVM start, I/O va test generatsiyasi kiritilmagan. JIT va muhitga bog‘liq; rasmiy judge maksimumi emas. PyPy va real xotira benchmarki bajarilmadi.

## JavaScript va regressiya

300 random, 254 exhaustive (0–6 uzunlikdagi 127 ikkilik satr × 2 algoritm; barcha intervallar, yangilashlar), 8 parser maxsus, 15 yaroqsiz kirish, 30 quiz sinovi: PASS. Segment daraxtida to‘rtta hashning har biri mustaqil polinom bilan solishtirildi; Mo da har harakatdan keyingi oyna javobi tekshirildi. Parser uchun mustaqil ifoda generatori qiymati va ustuvorlik misollari ishlatildi.

Oldingi vizualizatorlar: 2120, Step Player PASS. Asoslar: 744; moslashtirish: 1200 random; palindromlar: 1775; avtomatlar: 1110; suffiks: 1420; kombinatorika: 1833; DP: 1561. Barcha regressiya skriptlari muvaffaqiyatli yakunlandi; natijalar regression.log da. Eski testlar alohida vaqtinchalik nusxada ishga tushirildi, oldingi hisobotlar o‘zgarmadi. Oldingi Java/Python dasturlarining barchasi qayta testlanmadi, faqat shu modulga bog‘langan 12 dastur.

## Brauzer

Playwright Chromium navigatsiyasi ERR_BLOCKED_BY_ADMINISTRATOR bilan bloklandi. 45 marshrut, mobil 390px, clipboard, progress, import/eksport, offline service worker va konsol QA tasdiqlanmagan. browser.py va browser-results.json saqlangan.

## Saqlanish

4.7 arxividagi 638 fayldan 631 tasi baytma-bayt aynan saqlandi. O‘chirilgan: 0. Yangilangan: README.md, assets/js/content.js, index.html, manba/catalog-qoshimcha.json, manba/curriculum.json, manba/lugat.json, sw.js.

## Cheklovlar

Ikki modul hashni deterministik qilmaydi; katta modullarga qarshi maxsus kolliziya qidirilmadi. Mo faqat statik offline so‘rovlar; yangilashli variant nazariy tushuntirilgan. Parser faqat ko‘rsatilgan grammatika, maksimal chuqurlik 100, bo‘lish va daraja yo‘q. Dars laboratoriyalari interaktiv jadval, 32 harf/40 amal va parser 300 belgi chegaralari. Ayrim kodlarning izohlari kengaytirilishi mumkin. Tashqi masalalar banki, to‘liq Kanban, global qidiruv, WOFF2 va yakuniy brauzer QA keyingi bosqichlarga qolgan. Avvalgi bosqichlardagi boshqa ochiq cheklovlar o‘z kuchida.
