# SatrLab v1.0 — 7-bosqich yakuniy QA hisoboti

**Holat:** reliz fayllari yig‘ildi. Mahalliy algoritm, integratsiya, build va ajratilgan DOM sinovlari muvaffaqiyatli. To‘liq production/browser acceptance shartli: haqiqiy HTTP brauzer navigatsiyasi va tarmoq tekshiruvlari muhit chekloviga uchradi. GitHub Pages’da nashr qilinmagan.

## Muhit va metodika

Python 3.13.5, OpenJDK 21.0.12.1, Node.js 22, Linux, Chromium/Playwright, GNU time. Avvalgi 6-bosqich arxivi asos qilib olindi. Random testlar takrorlanadigan seed bilan, kichik kirishlar mustaqil sodda algoritm/oracle bilan, katta benchmarklar ikki til natijalari bilan solishtirildi. Testlar to‘plamlari bir-birini qisman takrorlaydi; quyidagi raqamlar noyob masalalar soni emas. Kodlar test harnessidagi `solve()` va real CLI formatida ishga tushirildi.

## Algoritmlar

| Modul | Juftlik | Python/Java random ijrolari |
|---|---:|---:|
| Asoslar | 14 | 2800 |
| Moslashtirish | 24 | 4800 |
| Palindromlar | 10 | 2000 |
| Avtomatlar | 12 | 2400 |
| Suffikslar | 8 | 1600 |
| Kombinatorika | 6 | 1200 |
| DP | 10 | 2000 |
| Tuzilmalar | 6 | 1200 |
| Jami | 90 | 18000 |

- 180/180 dars dasturi: har biriga 100 random test, jami 18 000/18 000. 180/180 CLI, katta testlarda 90/90 tillararo moslik.
- Asosiy 48 juftlik alohida: yana 9 600/9 600 random va 96/96 CLI; 84 maxsus test. Umumiy random ijrolar 27 600. Takrorlangan dasturlar ikki marta hisoblangan.
- Kombinatorika: 6 138 exhaustive ijro. Ukkonen: Python 611, Java 611 strukturaviy sinov. Mersenne: BigInteger bilan 10 049 arifmetika taqqoslash. Mo/parser 8 stress tekshiruvi.
- Har bir guruhning batafsil o‘lchovlari, maxsus testlari va statuslari `*-programs.json`, `*-programs.log`, `program-status.txt` fayllarida.

## Xotira va vaqt

90/90 juftlikning kattalashtirilgan katalog kirishi alohida Python va Java CLI jarayoniga uzatildi. 180/180 exit code 0; 90/90 stdout teng. `/usr/bin/time -f %M` peak RSS KiB beradi. Wall time interpreter/JVM start, I/O va jarayon yuklanishini ham o‘z ichiga oladi; oldingi solve() benchmarki bilan aynan bir xil metod emas. Ayrim testlar boshqa QA jarayonlari bilan bir vaqtda ishlagan, vaqt faqat orientir. Python eng yuqori RSS 165136 KiB (~161.27 MiB, SAM kth), Java 93184 KiB (91.00 MiB, Main–Lorentz). Benchmark hajmlari katalogdagi tanlangan kattalik, judge maksimumi emas. To‘liq `memory-results.json`, `memory-benchmarks.csv` va `memory.log`.

PyPy executable topilmadi, shuning uchun PyPy vaqt/xotirasi o‘lchanmadi. Python natijalarini PyPy natijasi deb talqin qilmang.

## Anti-hash

B=911382323, M=1000000007 uchun deterministik seed bilan birthday collision qidiruvi bajarildi:

1. `jxfmjyqoymzh` va `vtkukniieysz`: 30 530 urinishdan keyin teng hash 756470310, satrlar har xil. Bir modulli 2D hash Python/Java: 1, oracle: 0. Ikki modulli 2D hash: 0.
2. `botghvyemeffiypjxjeicrjz`: 21 706 urinishdan keyin topilgan non-palindrome, hash(s)=hash(reverse(s))=289731446. Bir modulli segment hash: YES, oracle: NO. Ikki modulli variant: NO.
3. Shu kolliziya juftligi Rabin–Karp (aniq tekshiruvli), ikki modulli hash va Mersenne variantlarida alohida tekshirildi; bu namunalarda natijalar oracle bilan mos.

`anti-hash-results.json` 16 ijroni qayd etadi: 12 oracle bilan mos, 4 oldindan kutilgan bir modulli false positive. Bu 4 ta real algoritmik chegarani yashirmaymiz. Ta’limiy bir modulli dasturlar o‘zgartirilmagan; `hash-2d.md` va `segment-hash.md` ga QA kontrmisoli qo‘shildi. Ikki modulli variantlar ham deterministik kafolat emas. Mersenne sinovi arifmetika to‘g‘riligi, kolliziyasizlik isboti emas.

## Kontent va JavaScript

| Test | Natija |
|---|---|
| Modullar/darslar | 8/8, 45/45 |
| Nazariy so‘zlar | 72 961, har dars build diapazonida |
| Quiz | 450, 1 800 ta javob-ball kombinatsiyasi |
| Dars kodi | 180/180 manba mosligi |
| Masalalar | 481, 680 ta biriktirish, 10–20 har dars |
| Lug‘at | 153 |
| Qidiruv | 1 468 yozuv, 1 524 tekshiruv |
| Step Player | 20 × 106 = 2 120 tekshiruv va player PASS |
| Dars laboratoriyalari | 45/45, 8 modul test skripti PASS |
| Masalalar banki / progress | 2 588 tekshiruv |
| Service Worker mock | 7/7 |
| Tanlangan rang kontrasti | 12/12 |
| Font installer mock | 4/4 |

Test savollari strukturasi/ball mexanizmi sinovdan o‘tdi, barcha 450 savol mazmuni ekspert tomonidan alohida qayta audit qilinmagan. Laboratoriya va UI sinovlarida oldingi hisobotlarning to‘plamlari qayta bajarildi; aniq guruhlar `frontend-status.txt` va `*-test_content.log` da. `catalog-results.json` dagi 180 manba tekshiruvi kodlarning to‘liq generatsiyaga mosligini tekshiradi.

## Aniqlangan va tuzatilgan holatlar

- Saqlangan yaroqsiz seans, kasr indeks, noma’lum tezlik yoki eski progress shakli boshqa yozuvlarni buzishi mumkin edi. `assets/js/app.js` da individual seanslarni normalizatsiya qilish va envelope tekshiruvi mustahkamlandi.
- Yaroqsiz sana va progress importida ayrim qiymatlar tozalandi; buzilgan bitta seans boshqa yaroqli dars va masala progressini yo‘qotmaydi. `assets/js/lessons.js` moslashtirildi.
- 5 ta yangi storage DOM tekshiruvi muvaffaqiyatli. 19 ta umumiy DOM guruh testi ham fixlardan keyin qayta o‘tdi. `pageerror` topilmadi. Bu test-storage, clipboard handler va Blob simulyatsiyasi; haqiqiy brauzer storage kvotasi/disk export/clipboard emas.

## Brauzer, PWA va accessibility

- Ajratilgan haqiqiy Chromium DOM: desktop roadmap, 45 dars, 20 viz, qidiruv fokus va Esc, 390px mobil dark, mundarija, Kanban drag/drop va mobil select, shablonlar, import/eksport handleri, 404 va JS xatolari: 19 guruh PASS. Storage regressiyasi 5 guruh PASS. Skrinshotlar reliz papkasida. Bu HTTP navigatsiyasiz DOM harness.
- Real mahalliy HTTP serverda 28 yo‘l (27 kesh yo‘li + worker), GitHub Pages subpath shaklida, 200 status va bayt tengligi bilan o‘tdi. Manifest, JS sintaksisi, barcha runtime yo‘llar va takroriy build tekshirildi.
- To‘liq Playwright HTTP sinovi ikki marta `net::ERR_BLOCKED_BY_ADMINISTRATOR` bilan navigatsiyadan oldin to‘xtadi. Real PWA install, service worker haqiqiy registratsiyasi, offline reload, real localStorage/clipboard/download va HTTPS deploy tasdiqlanmagan. Mock worker natijasi bularning o‘rnini bosmaydi.
- Lighthouse o‘rnatilmagan, DNS tarmoq cheklovi mavjud. Performance yoki Accessibility balli uydirilmagan. Tanlangan rang kontrast minimumi 5.08:1; keyboard/fokus qisman sinovdan o‘tdi. To‘liq WCAG va screen reader auditi bajarilmadi.
- WOFF2 installer mock muvaffaqiyatli; haqiqiy paket yuklash DNS xatosi bilan to‘xtadi (`font-network.log`). Binar shrift yo‘q, tizim shriftlari fallback.

## Masalalar havolalari

Katalog 481 yozuv: 113 Codeforces, 102 AtCoder, 43 CSES, 223 LeetCode. Yakuniy individual web sahifa title/ID qayta tekshiruvi: barcha 43 CSES (`https://cses.fi/problemset/` va individual task sahifalari), `https://codeforces.com/problemset/problem/126/B`, `https://atcoder.jp/contests/abc331/tasks/abc331_f`, `https://leetcode.com/problems/longest-duplicate-substring/` — jami 46. Qolgan 435 yozuv uchun oldingi katalog dalili saqlandi, individual recheck pending. `link-review.json` da har yozuvning holati ko‘rsatilgan. `check_links.py` real HTTP auditni qayta bajarish uchun. Bu muhitda to‘rtta host DNS aniqlanmadi; avtomatik 481 URL HTTP so‘rovi DNS preflight sabab o‘tkazilmadi. `link-http-results.json` da BLOCKED. Bu 481 link buzilgan degani emas. Premium bo‘yicha LC 1044 statement ko‘rinadi, qolgan LC yozuvlari individual tasdiqlanmagan. Yechim tahlillari judge testidan o‘tgan to‘liq yechimlar emas.

## Reliz qabul mezoni

Mahalliy core regressiya PASS. Real HTTP brauzer/PWA, Lighthouse, PyPy, barcha tashqi linklar, font download va hosted GitHub Actions natijalari OPEN/BLOCKED. GitHub Pages fayllari statik deploy uchun tayyor; production acceptance yuqoridagi sinovlar nashr muhitida bajarilgandan keyin yopiladi. README’da aniq nashr va qayta sinov yo‘riqnomasi mavjud. Avvalgi barcha fayllar saqlandi; yangilangan fayllar va yangi fayllar `preservation.json` da.

6-bosqichdagi 725 faylning 718 tasi aynan bir xil, 7 tasi yangilandi, 74 yangi fayl, o‘chirilgan fayl 0.
