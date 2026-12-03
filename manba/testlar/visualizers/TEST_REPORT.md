# SatrLab — 3-bosqich tekshiruv hisoboti

## Bajarilgan
- 20 ta algoritmning interaktiv qadam generatori: 2 000 tasodifiy (100 tadan), 40 namunaviy, 80 chegara holati — jami 2 120 muvaffaqiyatli. Qo‘shimcha 20 noto‘g‘ri kirish rad etildi.
- Oracle tekshiruvlari: sodda qidiruv, barcha prefiks/suffikslar, to‘liq qism satrlar, barcha aylantirishlar, Lyndon faktorizatsiyasini qidirish, LCS uchun barcha qism ketma-ketliklar, tahrirlash masofasi uchun rekursiv oracle. LCS va Edit Distance tiklangan javobi ham tekshirildi.
- Qadamlar strukturasi: grafik qirralari mavjud tugunlarga bog‘langan, matritsa o‘lchami va psevdokod indekslari to‘g‘ri. Bu har bir oraliq algoritmik invariantning formal isboti emas.
- StepPlayer: oldinga/orqaga, chegara, fake-clock autoplay, tezlik, oxirida to‘xtash, bashorat ballari va takroriy javob hisoblanmasligi testlari muvaffaqiyatli.
- 20 ta algoritm uchun o‘quv interfeysi chegarasiga yaqin katta kirishlarda trace generatsiyasi va birinchi namunalarda bashorat savollari tekshirildi. O‘lchovlar `trace-benchmarks.json` faylida; bu real brauzer render tezligi emas.
- HTML/manifest/service-worker kesh fayllari mavjudligi va JS sintaksisi tekshirildi.
- Oldingi arxivdagi barcha `manba/` fayllari baytma-bayt solishtirildi; Java/Python kodlari va avvalgi test natijalari o‘zgartirilmagan. Bu bosqichda avvalgi Java/Python testlari qayta ishga tushirilmagan.

## Bloklangan
Chromium brauzeri mahalliy HTTP sahifasiga kirishni `net::ERR_BLOCKED_BY_ADMINISTRATOR` xatosi bilan blokladi. Administrator siyosati o‘zgartirilmadi. Shuning uchun 20 marshrutning haqiqiy DOM ko‘rinishi, 390px mobil, qorong‘i mavzu, clipboard, JSON import/eksport, PWA oflayn qayta yuklash va konsol xatolari amalda tasdiqlanmagan. `browser.py` skripti bu sinovlarni boshqa muhitda bajarish uchun tayyor. Skrinshotlar hosil qilinmadi.

## Cheklovlar va qarorlar
- Vizualizatorlar kichik lotin a–z va bo‘sh bo‘lmagan satrlar bilan ishlaydi; uzunliklar xotirada barcha qadamlarni saqlash sabab cheklangan. Hash o‘quv uchun B=31, M=1000003; Rabin–Karp hash tengligidan keyin belgilarni aniq tekshiradi. Shift-And 24 bit bilan cheklangan.
- Suffiks massiv vizualizatori taqqoslab saralash (O(n log² n)) variantini, Kasai esa tayyor SA uchun chiziqli LCP qurishni ko‘rsatadi. Minimal siklik siljish ikki nomzodli chiziqli variant (klassik failure-massiv Booth emas).
- Grafiklar SVG va chuqurlik bo‘yicha joylashadi; ko‘p havolalarda ustma-ust tushishi mumkin. Qadamlar ayrim algoritmlarda ichki siklning bir nechta operatsiyasini bitta pedagogik qadamga birlashtiradi.
- Mahalliy tizim shriftlari ishlatilgan; WOFF2, Markdown build, nazariy darslar va Kanban keyingi bosqichlarda. PWA faqat hozirgi frontend fayllarini keshlaydi, `manba/` test/kod fayllari emas. Haqiqiy telefonga o‘rnatish sinovi bajarilmagan.
- Vizualizatorlarning Java/Python kodlari oldingi kutubxonada alohida saqlanadi; ayrim vizualizator IDlari va kod katalogi IDlari keyingi kontent integratsiyasida moslanadi.
