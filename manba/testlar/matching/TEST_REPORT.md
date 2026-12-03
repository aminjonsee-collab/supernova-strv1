# SatrLab — 4.2-bosqich test va integratsiya hisoboti

## Kontent
- 12 yangi Markdown dars; jami 19 dars.
- Yangi nazariy matn: 20235 so‘z; quiz bilan 22427. Kodlar va inline kodlar so‘z hisobidan chiqarilgan (build.py hisoblash qoidasi).
- Har dars 10 ta izohli savol, 2 ta dastur juftligi, kamida 2 ta jadval misoli, yig‘iladigan isbot, tuzoqlar va patternlarga ega. Jami 120 yangi savol, 190 umumiy savol.
- 11 yangi Java/Python juftligi, Z qidiruvi uchun mavjud z-search juftligi qayta ishlatilgan. Katalogda jami 132 dastur (66 juft). 48 ta dastur ikkinchi modul darslarida biriktirilgan.
- 12 yangi jadval laboratoriyasi. 20 ta avvalgi Step Player vizualizatori va 7 ta asoslar laboratoriyasi saqlangan.
- 66 lug‘at atamasi. Masalalar banki hozircha bo‘sh.

| Dars ID | Nazariya | Quiz bilan |
|---|---:|---:|
| naive | 1834 | 2021 |
| prefix | 1845 | 1995 |
| kmp | 1807 | 1983 |
| kmp-automaton | 1668 | 1842 |
| zfunc | 1897 | 2087 |
| periods | 1720 | 1903 |
| rabin-karp | 1630 | 1825 |
| hash | 1557 | 1740 |
| hash-lcp | 1574 | 1757 |
| hash-2d | 1652 | 1853 |
| shift-and | 1543 | 1732 |
| fft-wildcard | 1508 | 1689 |

## Amalda bajarilgan tekshiruvlar

- Python 3.13.5, openjdk version "21.0.12.1" 2026-08-18.
- 24 juftlik: 2400 Python va 2400 Java tasodifiy oracle sinovi (4800 jami), 48 stdin/stdout namuna tekshiruvi. Barchasi PASS.
- 48 solve() benchmark o‘lchovi; 24 juftlikning katta testdagi chiqishlari teng. Katta testlarda mustaqil oracle emas, tillararo tenglik tekshirildi. JVM ishga tushishi, I/O, test generatsiyasi kiritilmagan. Rasmiy judge maksimumlari emas. PyPy va xotira o‘lchanmagan.
- 12 yangi JS laboratoriyasi: 1200 tasodifiy, 3 maxsus (sun’iy kichik modulli kolliziya va ikki wildcard holati), 12 noto‘g‘ri kirish rad etish. PASS.
- 12 yangi dars strukturasi, kod havolalari va quiz scoring tekshiruvi. PASS.
- 10 049 Java Mersenne modular ko‘paytma sinovi (10 000 tasodifiy, 49 chegara jufti), BigInteger bilan mustaqil tekshirildi. PASS.
- 4.1 kontent va laboratoriya regressiyasi 744 tekshiruv, shu jumladan 700 tasodifiy lab sinovi. PASS.
- 3-bosqich vizualizatorlari regressiyasi 2120 algoritm holati va Step Player. PASS.
- Statik HTML/manifest/16 kesh yo‘li va takrorlanadigan build. PASS.

## Benchmarklar

| ID | O‘lcham | Python ms | Java ms |
|---|---|---:|---:|
| naive | Avvalgi katalog benchmark o‘lchami | 268.765 | 28.550 |
| naive-hamming | n=5000,m=1000 | 265.313 | 22.663 |
| prefix | Avvalgi katalog benchmark o‘lchami | 43.422 | 41.234 |
| prefix-borders | n=200000 | 59.297 | 33.046 |
| kmp | Avvalgi katalog benchmark o‘lchami | 28.952 | 19.478 |
| kmp-count | n=200000,m=1000 | 20.658 | 14.602 |
| kmp-automaton | Avvalgi katalog benchmark o‘lchami | 44.987 | 25.268 |
| automaton-dp | n=1000,m=200 | 38.187 | 8.487 |
| zfunc | Avvalgi katalog benchmark o‘lchami | 70.395 | 19.491 |
| z-search | Avvalgi katalog benchmark o‘lchami | 77.430 | 13.813 |
| periods | Avvalgi katalog benchmark o‘lchami | 103.912 | 28.938 |
| periods-root | n=200000 | 22.794 | 10.914 |
| rabin-karp | Avvalgi katalog benchmark o‘lchami | 131.552 | 14.817 |
| rk-rolling | n=200000,m=1000 | 43.090 | 15.089 |
| hash | Avvalgi katalog benchmark o‘lchami | 90.123 | 104.034 |
| hash-mersenne | n=q=100000 | 143.551 | 53.747 |
| hash-lcp | Avvalgi katalog benchmark o‘lchami | 372.175 | 24.557 |
| hash-lexcompare | n=q=100000 | 910.942 | 119.724 |
| hash-2d | Avvalgi katalog benchmark o‘lchami | 69.237 | 17.715 |
| hash2d-double | h=w=400,x=y=30 | 131.780 | 45.513 |
| shift-and | Avvalgi katalog benchmark o‘lchami | 33.553 | 13.132 |
| shift-and-wide | n=200000,m=256 | 25.919 | 4.104 |
| ntt-wildcard | Avvalgi katalog benchmark o‘lchami | 543.391 | 20.250 |
| fft-wildcard | n=20000,m=5000 | 486.431 | 13.484 |

## Saqlanish

4.1 arxividagi 335 fayldan 325 tasi baytma-bayt bir xil, 10 tasi integratsiya uchun yangilangan, o‘chirilgan fayl 0. Avvalgi barcha dasturlar, asoslar Markdown darslari, Step Player va vizualizator algoritmlari aynan saqlangan. Yangilangan fayllar:
- `README.md`
- `assets/js/app.js`
- `assets/js/content.js`
- `index.html`
- `manba/catalog-qoshimcha.json`
- `manba/curriculum.json`
- `manba/lugat.json`
- `manba/testlar/lessons/browser.py`
- `manba/testlar/lessons/test_content.js`
- `sw.js`

## Tasdiqlanmagan va cheklangan qismlar

- Playwright Chromium navigatsiyasi `net::ERR_BLOCKED_BY_ADMINISTRATOR` bilan bloklandi. Mobil ko‘rinish, clipboard, brauzer konsoli, import/eksport va PWA oflayn rejimini amalda tasdiqlash imkoni bo‘lmadi. Skript va xato natijasi arxivda.
- FFT laboratoriyasi kichik kirishda konvolyutsiya koeffitsiyentini bevosita hisoblaydi, butterfly animatsiyasi emas. 2D hash, davr va LCP laboratoriyalari ham jadval ko‘rinishida. Mavjud 20 Step Player o‘zgarmagan.
- Katta real modullarda kolliziyani qidirib topish sinovi bajarilmadi; kichik modulli ataylab yaratilgan kolliziya JS da aniq tasdiqlash bilan rad etildi. Mersenne arifmetikasi mustaqil tekshirilgan, bu hashning kolliziyasizligini bildirmaydi.
- Kompleks FFT aniqligi barcha mumkin bo‘lgan kirishlar uchun kafolatlanmagan; NTT ko‘rsatilgan chegaralarda aniq. Katalogdagi hash kodlari belgilangan asoslardan foydalanadi va ehtimoliy.
- Qolgan 26 dars, tashqi masalalar banki, to‘liq Kanban, global qidiruv, WOFF2 shriftlar va boshqa oldingi cheklovlar hali qolgan. Kodlarning ayrim yordamchi funksiyalari va muhim qatorlari kelgusida yanada batafsil izohlanishi mumkin.
