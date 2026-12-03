# SatrLab — 4.3-bosqich test va build hisoboti

## Natija

Palindromlar moduli: beshta Markdown darsi, 50 ta izohli test savoli, 5 ta interaktiv jadval laboratoriyasi, 10 ta Java/Python dastur juftligi (20 dastur). Shundan 5 juftlik yangi, 5 juftlik oldingi bosqichdan saqlangan. Jami sayt: 24 dars, 240 savol, 81 lug‘at atamasi, 142 dastur, 20 oldingi Step Player vizualizatori va 24 dars laboratoriyasi.

## Hajm

| Dars | Nazariya (kod bloklarisiz) | Quiz bilan |
|---|---:|---:|
| center | 1790 | 1958 |
| manacher | 1766 | 1955 |
| eertree | 1714 | 1913 |
| pal-dp | 1641 | 1817 |
| pal-hash | 1571 | 1812 |
| Jami | 8482 | 9455 |

Build so‘z sanog‘i Markdown HTML matnidan olinadi; pre va code chiqarib tashlanadi. Har ikki sanoq 1500–2500 oralig‘ida bo‘lishi tekshirildi. Har darsda ikki jadval misoli, yig‘iladigan isbot, 10 quiz va ikki dastur juftligi bor.

## Amalda bajarilgan sinovlar

| Sinov | Natija |
|---|---|
| Python mustaqil oracle | 1000/1000 |
| Java mustaqil oracle | 1000/1000 |
| CLI namunalar | 20/20 |
| Benchmark o‘lchovlari | 20/20 |
| Katta testda tillararo javob | 10/10 |
| Yangi JS laboratoriya tasodifiy testlari | 500/500 |
| Ikkilik alifbo, 0–7 uzunlik, barcha satrlar × 5 laboratoriya | 1275/1275 |
| Kontent / quiz tekshiruvi | 5 dars / 50 savol |
| Kichik modulda kolliziya | 1/1 |
| Noto‘g‘ri laboratoriya kirishlari | 6/6 rad etildi |
| Avvalgi 20 vizualizator | 2120/2120 |
| Step Player | PASS |
| 4.1 kontent va laboratoriya | 744/744 |
| 4.2 laboratoriya | 1200/1200; 12 dars; 3 maxsus; 12 noto‘g‘ri kirish |
| HTML, manifest va 17 kesh yo‘li | PASS |
| Qayta build (content.js, highlight.css, sw.js) | Baytma-bayt bir xil |

Java va Python uchun kichik satrlarda barcha qism satrlar, indeks niqoblari yoki rekursiv minimal bo‘linish orqali etalon javob hisoblandi. JS sinovlari Manacherning har bir radiusini, Eertree tugunlaridagi to‘liq uchrashlar sonini, hashning har ikki yo‘nalishdagi aniq modular qiymatini ham mustaqil tekshiradi. Hash laboratoriyasi kichik modul kolliziyasini aniqlash uchun haqiqiy belgilarni ham solishtiradi; bu haqiqiy hash dasturlarining kolliziyasizligini isbotlamaydi.

## Benchmark

Muhit: Python 3.13.5; openjdk version "21.0.12.1" 2026-08-18. Node 22.16.0. Quyidagi o‘lchovlar solve() uchun bir martalik testlar; JVM start, stdin/stdout, generator va kompilyatsiya vaqtini o‘z ichiga olmaydi. Hajmlar rasmiy online judge limitlari emas.

| Dastur | Hajm | Python, ms | Java, ms |
|---|---|---:|---:|
| center | n=2000, bir xil harflar | 206.308 | 17.262 |
| center-longest | n=2000, bir xil harflar | 274.740 | 20.007 |
| manacher | n=200000, bir xil harflar | 229.584 | 13.689 |
| manacher-queries | n=q=100000 | 106.652 | 50.571 |
| eertree | n=200000, bir xil harflar | 153.514 | 22.606 |
| eertree-frequency | n=200000, bir xil harflar | 136.695 | 41.055 |
| pal-dp | n=2000 | 210.923 | 16.828 |
| pal-dp-partition | n=2000, bir xil harflar | 302.280 | 27.579 |
| pal-hash | n=q=100000 | 455.605 | 87.478 |
| pal-hash-longest | n=20000, bir xil harflar | 511.830 | 18.477 |

## Saqlangan fayllar

4.2 ZIP dagi 427 faylning hammasi mavjud. 420 ta fayl baytma-bayt bir xil; yetti fayl integratsiya uchun yangilangan. Hech bir eski fayl o‘chirilmagan. Avvalgi dasturlar, nazariy Markdown va quizlar, vizualizatorlar, build skripti va test hisobotlari aynan saqlangan. Regressiya natijasi yangi papkada saqlangan. Yangilangan yo‘llar:

- `README.md`
- `assets/js/content.js`
- `index.html`
- `manba/catalog-qoshimcha.json`
- `manba/curriculum.json`
- `manba/lugat.json`
- `sw.js`

## Cheklovlar

- Playwright Chromium navigatsiyasi `net::ERR_BLOCKED_BY_ADMINISTRATOR` bilan bloklandi. Haqiqiy brauzerda barcha marshrutlar, mobil va qorong‘i mavzu, nusxalash, saqlash/import/eksport va offline PWA tasdiqlanmadi. Test skripti va xato natijasi arxivda.
- Yangi laboratoriyalar 0–30 ta kichik lotin harfini qabul qiladi. DP va hash uchun jadval laboratoriyasi ishlatilgan, yangi alohida Step Player yaratilmagan. Uchta oldingi palindrom Step Player saqlangan.
- Ikki modulli hash dasturlari ehtimoliy; katta modulda maxsus kolliziya qidirish to‘liq bajarilmadi. Manacher so‘rovlari deterministik.
- Palindromik qism ketma-ketliklar soni va dinamik hash formulalari nazariy tushuntirilgan; alohida yangi dastur sifatida yozilmagan. Series link ham nazariy yo‘nalish sifatida tilga olingan.
- PyPy va xotira benchmarklari bajarilmadi. Avvalgi 4.2 dasturlarining hammasi qayta kompilyatsiya qilinmadi; ushbu bosqichning 20 dasturi qayta testlandi.
- Tashqi masalalar banki, to‘liq Kanban, global qidiruv, mahalliy WOFF2 va yakuniy dizayn keyingi bosqichlarga qolgan.

## Qayta tekshirish

```bash
python -m pip install -r manba/requirements.txt
python manba/build.py
python manba/testlar/palindromes/test_programs.py
node manba/testlar/palindromes/test_content.js
python manba/testlar/visualizers/static_check.py
```

Playwright o‘rnatilgan muhitda `python manba/testlar/palindromes/browser.py` ni bajaring.
