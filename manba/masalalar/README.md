# Masalalar banki — 5-bosqich

`manbalar/*.tsv` — manba kataloglaridan tanlangan yozuvlar. Har qator `ID|nom|daraja|dars teglari|ishora|yechim g‘oyasi`. Tahlillar o‘zbek tilida yozilgan; masalalarning to‘liq sharti va tahririyat kodi ko‘chirilmagan. `python manba/build.py` ushbu ro‘yxatlardan `cf.json`, `ac.json`, `cses.json`, `lc.json` va `content.js` ni tarmoqsiz qayta yig‘adi.

## Manbalar va chegaralar

- Codeforces: https://codeforces.com/problemset?tags=strings,implementation va https://codeforces.com/problemset?tags=string%20suffix%20structures , alohida task sahifalari. Raqamli rating platforma katalogidan, mavjud bo‘lmaganda mahalliy baho.
- AtCoder: https://atcoder-tags.herokuapp.com/tag_search/String , hamjamiyatning difficulty taxmini. `NA` uchun mahalliy o‘rta baho. Template Matching rasmiy taskdan.
- CSES: https://cses.fi/problemset/ va 43 task sahifasi. Oson/o‘rta/qiyin — mahalliy o‘quv bahosi.
- LeetCode: https://www.stealthinterview.ai/leetcode/tags/string va `string-matching`, `trie`, `rolling-hash` kataloglari, https://walkccc.me/LeetCode/topics/special-topics/game-theory/ hamda https://leetcode.doocs.org/en/ qo‘shimcha yozuvlari. Platforma darajalari kataloglardan olingan; ma’lum premium yozuvlar tanlanmagan.

To‘g‘ridan-to‘g‘ri API yuklash konteyner tarmog‘i sabab muvaffaqiyatsiz bo‘ldi. ID va nomlar ochiq indekslarda yoki rasmiy sahifalarda tekshirildi. Har bir rasmiy URL alohida HTTP status va premium nazoratidan o‘tkazilmagan. `sources` maydonida katalog yoki task havolalari, `verification` maydonida tekshirish turi bor. `analysisType: preliminary` bo‘lgan yozuv dastlabki yo‘nalish, tasdiqlangan to‘liq editorial emas. Boshqa qisqa tahlillar ham judge orqali ishga tushirilgan yechimlar emas.

`candidateLessons` — o‘quv teglari; `lessonIds` — tanlangan 10–20 mashqlik dars ro‘yxatlari. `relatedPractice` — muqobil yoki ko‘chma mashq: aynan dars algoritmi majburiy emas (masalan, 2D prefiks yig‘indi, massivlardagi Mo va umumiy o‘yin DP). Besh bank yozuvi dars limitlari sabab faqat umumiy bankda qoladi. Har darsda biriktirishlar noyob; platforma/ID bo‘yicha butun bank noyob. Bir masalaning bir nechta darsga tegishliligi mumkin.
