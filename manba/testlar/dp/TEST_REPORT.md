# SatrLab 4.7 — Test va benchmark hisoboti

## Natija

Beshta Markdown darsi, 50 izohli savol, beshta interaktiv jadval laboratoriyasi. Har darsga ikki algoritmik mashq (Java va Python) biriktirildi; jami 20 dastur, ulardan 8 tasi yangi. Oldingi algoritmlar saqlandi.

| Dars | Nazariya so‘zlari | Quiz bilan | Dastur | Savol |
|---|---:|---:|---:|---:|
| LCS — eng uzun umumiy qism ketma-ketlik | 1613 | 1858 | 4 | 10 |
| Edit Distance va Hirschberg | 1611 | 1831 | 4 | 10 |
| Turli qism ketma-ketliklar soni | 1594 | 1793 | 4 | 10 |
| Wildcard va Regex moslashtirish DP | 1578 | 1800 | 4 | 10 |
| Qism ketma-ketlik avtomati | 1563 | 1765 | 4 | 10 |
| **Jami** | **7959** | **9047** | **20** | **50** |

Build: 42 dars, 68143 nazariy so‘z, 420 savol, 139 atama, 0 tashqi masala. Har dars 1500–2500 nazariy so‘z talabiga javob berdi (kod bloklari hisoblanmagan).

## Amalda bajarilgan sinovlar

Python 3.13.5, OpenJDK 21, Node.js 22.

| Tekshiruv | Natija |
|---|---:|
| Python tasodifiy oracle | 1000/1000 |
| Java tasodifiy oracle | 1000/1000 |
| Maxsus chegaraviy testlar (ikkala til) | 120/120 |
| Stdin/stdout namunalar | 20/20 |
| Benchmark | 20/20 |
| Katta kirishda tillararo bir xil javob | 10/10 |
| JS tasodifiy tekshiruvlar (5 lab, wildcard va regex alohida) | 600/600 |
| JS Hirschberg barcha ikkilik satr juftlari, uzunlik 0–4 | 961/961 |
| Yaroqsiz JS kirishlar | 10/10 |
| Yangi quiz tuzilishi va ball tekshiruvi | 50/50 |
| Avvalgi 20 vizualizator va Step Player | 2120/2120; PASS |
| Asoslar kontent/lab | 744/744 |
| Moslashtirish random | 1200/1200 |
| Palindromlar random + exhaustive | 1775/1775 |
| Avtomatlar random + exhaustive | 1110/1110 |
| Suffikslar random + exhaustive | 1420/1420 |
| Kombinatorika random + exhaustive | 1833/1833 |
| Statik HTML, manifest, kesh | 21 yo‘l, PASS |
| Takroriy build | 3 generatsiya qilingan faylning SHA-256 qiymati bir xil |

Oracle: LCS barcha kichik indeks niqoblarini yaratadi va tiklangan javob ikkala satrda ham mavjudligini tekshiradi. Edit distance mustaqil memoizatsiyalangan rekursiya bilan; Hirschberg uchun defissiz asl satrlar, teng uzunlik, ikki bo‘shliq yo‘qligi, ustunlar narxi va har kesimning optimal narxi tekshiriladi (JS kesim tekshiruvi). Noyob ketma-ketliklar set bilan; aniq namuna indeks niqoblari bilan; wildcard Python fnmatchcase yoki JS uzunliklar enumeratsiyasi; regex tilning fullmatch/RegExp oracle bilan; subsequence avtomati bevosita skanerlash, JS barcha go kataklari indexOf bilan.

## Benchmarklar

Bir martalik solve() o‘lchovlari, millisekund; JVM start, stdin/stdout va test generatsiyasi kirmaydi. Java JIT holati vaqtga ta’sir qilishi mumkin. Katta testlarda tillararo natijalar teng, barcha katta testlar mustaqil brute-force bilan tekshirilmagan. O‘lchamlar tanlangan o‘quv benchmarklari, rasmiy judge maksimumi emas.

| Algoritm | Test | Python ms | Java ms |
|---|---|---:|---:|
| lcs | n=m=1500 | 315.066 | 49.112 |
| lcs-linear | n=m=1500 | 195.915 | 27.467 |
| edit-distance | n=m=1500 | 330.364 | 28.844 |
| hirschberg-edit | n=m=1500 | 701.333 | 33.199 |
| distinct-subseq | n=200000 | 18.946 | 4.324 |
| subseq-target-count | n=m=1500 | 126.392 | 24.938 |
| wildcard | n=m=1500 | 206.858 | 17.403 |
| regex-dp | n=m=1500 | 171.364 | 19.041 |
| subseq-automaton | n=50000, q=10000, m=20 | 100.312 | 18.379 |
| subseq-sparse | n=50000, q=10000, m=20 | 44.025 | 35.556 |

## Fayllarni saqlash

4.6 arxivida 596 fayl. 589 baytma-bayt o‘zgarmagan, 7 integratsiya fayli yangilangan, 0 o‘chirilgan.

- `README.md`
- `assets/js/content.js`
- `index.html`
- `manba/catalog-qoshimcha.json`
- `manba/curriculum.json`
- `manba/lugat.json`
- `sw.js`

## Cheklovlar

- Chromium navigatsiyasi `net::ERR_BLOCKED_BY_ADMINISTRATOR` bilan bloklandi. Brauzer orqali mobil, oflayn PWA, import/eksport, clipboard va konsol sinovlari tasdiqlanmadi. Playwright skripti va xato hisoboti kiritildi.
- Hirschberg kesim g‘oyasi Levenshtein tekislashida amalda ishlaydi. Ishchi xotira O(m+log(n+1)), chiqish O(n+m). Qisqaroq satrga mos swap optimallashtirish nazariy tushuntirilgan. Alohida LCS Hirschberg dasturi yo‘q. Laboratoriya namoyish uchun to‘liq DP jadvali va kesim loglarini ham saqlaydi, shuning uchun laboratoriya chiziqli xotirali dastur emas.
- Wildcard (? va *) va regex (. va atom*) cheklangan grammatika; to‘liq regex dvigateli emas. Avvalgi CLI regex dasturi yaroqli grammatik kirishni faraz qiladi.
- Laboratoriyalar 24 belgigacha. Yangi beshta laboratoriya jadval shaklida; LCS va Edit Distance eski Step Player saqlangan.
- PyPy, xotira benchmarki va tashqi 400+ masalalar banki hali bajarilmagan. Bu bosqichda faqat DP moduliga tegishli Java/Python dasturlari qayta tekshirildi.

## Ishga tushirish

```bash
python manba/build.py
python manba/testlar/dp/test_programs.py
node manba/testlar/dp/test_content.js
python manba/testlar/visualizers/static_check.py
python manba/testlar/dp/browser.py
```
