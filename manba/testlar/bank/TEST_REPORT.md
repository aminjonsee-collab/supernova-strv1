# SatrLab — 5-bosqich test va manba hisoboti

**Natija:** 481 noyob masala; 45 dars, 680 biriktirish; darsga 10–20 ta. 5 masala faqat umumiy bankda.

## Manbalar va qiyinlik

| Platforma | Masala |
|---|---:|
| AtCoder | 102 |
| CSES | 43 |
| Codeforces | 113 |
| LeetCode | 223 |

Oson 184; o‘rta 160; qiyin 137. CF raqamli rating rasmiy katalogdan; AtCoder hamjamiyat taxmini; LC platforma darajasi katalogdan; CSES va NA holatlarida mahalliy baho.

Tekshirish turlari: {'catalog-index': 324, 'official-task': 44, 'official-index': 113}. ID va nom katalogda yoki rasmiy taskda kuzatilgan; URL ID/sarlavhadan tuzilgan. Har URL ning HTTP holati va LC premium holati individual sinovdan o‘tmagan. API to‘liq yuklanmadi (konteyner tarmoq/DNS cheklovi). Manbalar ro‘yxati `manba/masalalar/README.md` va har yozuvning sources maydonida.

263 dars-biriktirish muqobil yoki bog‘liq mashq sifatida belgilangan. 1 ta dastlabki tahlil: cf-744E. Boshqa tahlillar ham to‘liq editorial yoki judge da sinovdan o‘tgan dastur emas.

## Darsga biriktirilgan mashqlar

| Modul | Dars | Soni |
|---|---|---:|
| Satrlar asoslari | Belgilar va kodlash (`encoding`) | 20 |
| Satrlar asoslari | String, StringBuilder, char[] va str (`strings`) | 20 |
| Satrlar asoslari | Tez kiritish va chiqarish (`fastio`) | 20 |
| Satrlar asoslari | Leksikografik tartib (`lexsort`) | 20 |
| Satrlar asoslari | Ikki ko‘rsatkich va siljuvchi oyna (`window`) | 16 |
| Satrlar asoslari | Prefiks sanash va anagrammalar (`anagram`) | 20 |
| Satrlar asoslari | Qavslar ketma-ketligi (`brackets`) | 20 |
| Satrlarni moslashtirish | Sodda qidiruv (`naive`) | 16 |
| Satrlarni moslashtirish | Prefiks funksiya (`prefix`) | 15 |
| Satrlarni moslashtirish | KMP (`kmp`) | 15 |
| Satrlarni moslashtirish | KMP avtomati (`kmp-automaton`) | 15 |
| Satrlarni moslashtirish | Z-funksiya (`zfunc`) | 15 |
| Satrlarni moslashtirish | Satr davri va Fine–Wilf (`periods`) | 15 |
| Satrlarni moslashtirish | Rabin–Karp (`rabin-karp`) | 13 |
| Satrlarni moslashtirish | Polinomial hash (`hash`) | 15 |
| Satrlarni moslashtirish | Hash va binary search bilan LCP (`hash-lcp`) | 15 |
| Satrlarni moslashtirish | Ikki o‘lchamli hash (`hash-2d`) | 12 |
| Satrlarni moslashtirish | Shift-And (`shift-and`) | 15 |
| Satrlarni moslashtirish | FFT va NTT bilan joker moslashtirish (`fft-wildcard`) | 11 |
| Palindromlar | Palindromlar va markazdan kengaytirish (`center`) | 15 |
| Palindromlar | Manacher algoritmi (`manacher`) | 12 |
| Palindromlar | Palindromik daraxt (Eertree) (`eertree`) | 12 |
| Palindromlar | Palindromlar ustida dinamik dasturlash (`pal-dp`) | 15 |
| Palindromlar | Hash bilan palindrom so‘rovlari (`pal-hash`) | 15 |
| Daraxtlar va avtomatlar | Trie — prefiks daraxti (`trie`) | 15 |
| Daraxtlar va avtomatlar | Trie ustida DP va o‘yinlar (`trie-game`) | 11 |
| Daraxtlar va avtomatlar | Aho–Corasick algoritmi (`aho-corasick`) | 15 |
| Daraxtlar va avtomatlar | Aho–Corasick avtomati ustida DP (`aho-dp`) | 15 |
| Daraxtlar va avtomatlar | Suffiks avtomat — qurish (`sam`) | 15 |
| Daraxtlar va avtomatlar | Suffiks avtomat — qo‘llanishlar (`sam-app`) | 15 |
| Suffiks tuzilmalari | Suffiks massiv — ikkilantirish va radix (`suffix-array`) | 15 |
| Suffiks tuzilmalari | Kasai, LCP va Sparse Table (`kasai`) | 15 |
| Suffiks tuzilmalari | Suffiks massiv — amaliy qo‘llanishlar (`suffix-app`) | 15 |
| Suffiks tuzilmalari | Suffiks daraxti va Ukkonen (`suffix-tree`) | 15 |
| Satr tuzilishi va kombinatorika | Klassik Booth — minimal siklik siljish (`booth`) | 15 |
| Satr tuzilishi va kombinatorika | Lyndon so‘zlari va Duval algoritmi (`duval`) | 15 |
| Satr tuzilishi va kombinatorika | Runs, davrlar va Main–Lorentz (`runs`) | 15 |
| Satrlarda dinamik dasturlash | LCS — eng uzun umumiy qism ketma-ketlik (`lcs`) | 15 |
| Satrlarda dinamik dasturlash | Edit Distance va Hirschberg (`edit-distance`) | 14 |
| Satrlarda dinamik dasturlash | Turli qism ketma-ketliklar soni (`distinct-subseq`) | 10 |
| Satrlarda dinamik dasturlash | Wildcard va Regex moslashtirish DP (`wildcard-regex`) | 15 |
| Satrlarda dinamik dasturlash | Qism ketma-ketlik avtomati (`subseq-automaton`) | 13 |
| Satrlar va ma’lumotlar tuzilmalari | Segment daraxtida ikki modulli hash (`segment-hash`) | 13 |
| Satrlar va ma’lumotlar tuzilmalari | Satrlarda Mo algoritmi (`mo`) | 12 |
| Satrlar va ma’lumotlar tuzilmalari | Rekursiv tushish bilan parsing (`parsing`) | 20 |

## Avtomatik testlar

| Sinov | Natija |
|---|---|
| Bank schema, ID, URL domeni, maydonlar | 481/481 yozuv + 1 umumiy |
| Dars biriktirishlari | 45/45 |
| Filtrlar | 54/54 |
| Status random yurishlari | 2 000/2 000 |
| Progress, import sanitizatsiya, sana va statistika | 7/7 |
| Jami Node bank testi | 2 588/2 588 |
| Chromium alohida DOM | 12/12 |
| Chromium app DOM (test-storage va Blob) | 6/6 |
| Avvalgi 20 vizualizator | 2 120/2 120 + Step Player |
| Avvalgi 8 modul JS regressiyasi | Barchasi o‘tdi (regression.log) |
| Build | 45 dars, 153 atama, 481 masala, 24 kesh yo‘li |
| Takroriy build | 7 fayl SHA256 bo‘yicha bir xil |
| Statik HTML/manifest/kesh | PASS |
| HTTP Chromium | BLOKLANGAN: ERR_BLOCKED_BY_ADMINISTRATOR |

Alohida Chromium DOM testi lokal skript va CSS ni xotirada yukladi. Pointer drag-and-drop, 390px mobil select, dark skrinshot, 45 dars, filtrlar, tahlil, tarix, takrorlash va grafiklar o‘tdi. App DOM sinovida haqiqiy app.js hash marshruti, test storage, eksport Blob mazmuni, fayl importi va eski format sinovdan o‘tdi. Haqiqiy localStorage saqlanish/reload, diskka eksport va PWA offline HTTP navigatsiyasi bloklanganligi uchun to‘liq tekshirilmagan. Mobil skrinshot DOM sinovi natijasi, to‘liq sayt navigatsiyasi emas.

Avvalgi Java/Python dasturlari bu bosqichda o‘zgartirilmagan va qayta ishga tushirilmagan.

## Fayllar saqlanishi

Avvalgi 672 fayl: 664 aynan bir xil, 8 integratsiya uchun yangilandi, 0 o‘chirilgan. Yangilanganlar: `README.md`, `assets/js/app.js`, `assets/js/content.js`, `assets/js/lessons.js`, `index.html`, `manba/build.py`, `manba/masalalar/README.md`, `sw.js`.

## Ishga tushirish

```bash
python -m http.server 8000
# http://localhost:8000/#/masalalar
python manba/build.py
node manba/testlar/bank/test_bank.js
python manba/testlar/bank/browser_dom.py
python manba/testlar/bank/app_dom.py
python manba/testlar/bank/browser.py
```

Import mavjud progressni almashtiradi; avval eksport qilib zaxiralang. localStorage kvotasi brauzerga bog‘liq. 6-bosqichdagi global qidiruv, yakuniy dizayn, shriftlar, algoritm tanlash va shablon sahifalari hali yakunlanmagan.
