# Belgilar va kodlash: ASCII, Unicode va UTF-8

## Dars maqsadi va intuitiv g‘oya

Olimpiada masalalarida satr odatda harflar qatori deb qaraladi. Kompyuter esa harfni bevosita tushunmaydi: u xotiradagi sonlar bilan ishlaydi. Xuddi kutubxonada har bir kitobga raqam biriktirilgani kabi, belgilar jadvali ham har bir belgiga son beradi. Bitta raqamni ko‘rganimizda qaysi jadval ishlatilganini bilmasak, uning ma'nosini aniq ayta olmaymiz. Shu sababli kodlashni tushunish satr algoritmlarining birinchi qadami hisoblanadi.

Masalan, `a` harfi bilan `A` harfi tashqi ko‘rinishidan bir oilaga mansub bo‘lsa ham, kompyuter uchun ikki xil qiymat. Kichik harflardan iborat satrda har bir belgi uchun 26 katakli massiv ishlatishimiz mumkin. Bu qaror satrning alifbosi haqida aniq shartga asoslanadi. Agar matnda raqamlar yoki o‘zbekcha belgilar ham uchrasa, indekslashni qayta o‘ylash kerak. Shartni tekshirmasdan tezkor shablonni ko‘chirish ko‘p hollarda noto‘g‘ri javobga olib keladi.

Dars oxirida kod nuqtasi bilan bayt orasidagi farqni tushunasiz, Java va Python satrlarini xavfsiz indekslaysiz, alifboni zich sonlarga akslantirasiz hamda berilgan chegaralarda qaysi sanash strukturasini tanlashni bilasiz. Keyingi darslardagi prefiks funksiyasi, hash va avtomatlar uchun aynan shu modeldan foydalanamiz.

## Qat'iy ta'riflar

Alifbo (alphabet) — masalada ruxsat etilgan belgilar to‘plami. Satr (string) — shu to‘plam elementlaridan tuzilgan chekli tartibli ketma-ketlik. Uzunligi n bo‘lgan satrning birinchi belgisi nol indeksda, oxirgisi n−1 indeksda joylashadi. Bo‘sh satr uzunligi nol bo‘lgan alohida obyekt hisoblanadi. Belgilarning takrorlanishi mumkin, tartibi esa muhim: `ab` va `ba` bir xil alifboga ega, lekin ikki xil satr.

ASCII (American Standard Code for Information Interchange) 128 ta qiymatni belgilaydi. U 0 dan 127 gacha bo‘lgan kodlardan tashkil topgan. `A` ning qiymati 65, `a` ning qiymati 97, `0` ning qiymati 48. Lotin kichik harflari ketma-ket joylashgani tufayli `ord(c) - ord('a')` hisoblash harfni 0 dan 25 gacha bo‘lgan songa aylantiradi. Java tilida `c - 'a'` ifodasi ham shu natijani beradi. Raqam belgisini songa o‘tkazish uchun esa `c - '0'` kerak, `c - 'a'` emas.

Unicode — dunyo yozuv tizimlari va boshqa belgilarga kod nuqtalari (code points) tayinlovchi standart. Kod nuqtasi U+ shaklida o‘n oltilik sanoq sistemasida yozilishi mumkin. Masalan, `A` — U+0041, `é` — U+00E9, `😀` — U+1F600. Unicode kod nuqtasi bilan uni xotirada ifodalash usuli bir xil tushuncha emas. UTF-8 va UTF-16 — kodlash shakllari (encoding), ya'ni sonlarni saqlash qoidalari.

UTF-8 da ASCII belgilari bir bayt bilan ifodalanadi, boshqa Unicode skalyar qiymatlari ikki, uch yoki to‘rt bayt talab qilishi mumkin. Java String indekslari UTF-16 kod birliklari (code units) bo‘yicha yuradi; BMP tashqarisidagi belgi ikkita birlik bilan ifodalanadi. Python 3 str indeksi Unicode kod nuqtasiga mos keladi. Ammo ikkala tilda ham foydalanuvchi bitta ko‘rinadigan belgi deb qabul qilgan grafema (grapheme cluster) bir necha kod nuqtasidan iborat bo‘lishi mumkin.

## Misol 1: son va bayt bir xil emas

`Aé😀` satrini olaylik. Belgilarni qo‘lda kod nuqtasiga o‘tkazamiz. O‘n oltilik qiymatlarda A uchun 41, é uchun E9, emoji uchun 1F600 keladi. UTF-8 baytlari esa boshqa jadvalni hosil qiladi.

| Indeks (kod nuqtasi) | Belgi | O‘nlik kod | UTF-8 baytlari (hex) | UTF-16 birliklari |
|---|---|---:|---|---:|
| 0 | A | 65 | 41 | 1 |
| 1 | é | 233 | C3 A9 | 1 |
| 2 | 😀 | 128512 | F0 9F 98 80 | 2 |
| Jami | | 3 kod nuqtasi | 7 bayt | 4 birlik |

Python `len(s)` qiymati 3, `len(s.encode('utf-8'))` qiymati 7. Java `s.length()` qiymati 4, `s.codePointCount(0, s.length())` qiymati 3. Agar masalada n kod nuqtalari soni sifatida berilgan bo‘lsa, Java dasturida n ni `charAt` bilan yurish noto‘g‘ri bo‘ladi. `s.codePoints().toArray()` yordamida butun sonlar massivi hosil qilib, indekslarni bir xil ma'noga keltirish mumkin.

UTF-8 baytlar ustida to‘g‘ridan to‘g‘ri qidiruv ham ba'zi shartlarda foydali, ammo bayt indeksini kod nuqtasi indeksi sifatida chiqarish mumkin emas. Masalan, é dan keyingi belgining boshlanishi UTF-8 da uchinchi bayt indeksida, kod nuqtalari bo‘yicha esa ikkinchi indeksda bo‘ladi. Masala javobida qaysi birlik so‘ralgani muhim.

## Misol 2: alifboni massivga joylash

`cabaca` satrida harflar sonini hisoblaymiz. Barcha belgilar kichik lotin harflari bo‘lgani uchun 26 ta katak ajratamiz. Jadvalda faqat ishlatilgan uch katakni ko‘rsatamiz. Qolgan qiymatlar doim nol.

| Qadam | Belgi | Indeks | cnt[a] | cnt[b] | cnt[c] |
|---:|---|---:|---:|---:|---:|
| Boshlanish | — | — | 0 | 0 | 0 |
| 0 | c | 2 | 0 | 0 | 1 |
| 1 | a | 0 | 1 | 0 | 1 |
| 2 | b | 1 | 1 | 1 | 1 |
| 3 | a | 0 | 2 | 1 | 1 |
| 4 | c | 2 | 2 | 1 | 2 |
| 5 | a | 0 | 3 | 1 | 2 |

Yakuniy massivning dastlabki uch qiymati 3, 1, 2. Satrni saralamasdan undagi belgilar sonini topdik. Agar keyin `a` necha marta uchragani so‘ralsa, javobni bevosita nol katakdan olamiz. Bu usul har bir so‘rovda satrni qaytadan ko‘rishdan ancha tez.

## Algoritm va psevdokod

Birinchi dastur satrni kod nuqtalariga o‘tkazadi. Ikkinchi dastur kichik lotin alifbosidagi satrning chastotalarini chiqaradi. Ikkalasining umumiy fikri: elementni bir marta ko‘rib, uning raqamli ifodasidan foydalanish.

```text
cnt[0..25] ← 0
har bir c ∈ s uchun:
    k ← code(c) − code('a')
    cnt[k] ← cnt[k] + 1
cnt ni chiqar
```

Masalada alifbo kattaligi o‘zgarmas bo‘lmasa, har bir belgi uchun alohida katak ajratish o‘rniga lug‘at (hash map) ishlatish mumkin. `dict` va `HashMap<Integer,Integer>` faqat uchragan kod nuqtalarini saqlaydi. Kichik alifboda esa oddiy massiv odatda sodda va kam xarajatli bo‘ladi. Zichlashtirish (coordinate compression) yana bir muqobil: barcha turli qiymatlarni saralab, ularga 0 dan boshlab raqam beramiz. Bu usul asl qiymatlar katta bo‘lsa ham, soni kam bo‘lsa foydali.

## To‘g‘rilik isboti

<details><summary>Sanash algoritmining invariant orqali isboti</summary>

Invariant (invariant) deb har iteratsiya boshida yoki oxirida rost bo‘lib qoladigan tasdiqqa aytiladi. Bizning invariantimiz: dastlabki i ta belgi qayta ishlangach, cnt[k] aynan shu prefiksdagi k-belgining uchrash sonini saqlaydi. Boshlang‘ich holatda i=0; prefiks bo‘sh, barcha kataklar nol, demak tasdiq rost. Endi i ta belgi uchun invariant rost deylik. Keyingi belgi c faqat o‘ziga mos katakni birga oshiradi. Boshqa belgilar soni o‘zgarmaydi. Shuning uchun i+1 ta belgi uchun ham invariant saqlanadi. Sikl tugaganda i=n bo‘ladi; barcha kataklar butun satrning to‘g‘ri chastotalaridir.

Akslantirishning to‘g‘riligi ham muhim: ASCII dagi a–z qiymatlari uzluksiz, shuning uchun ayirma 0..25 oraliqda va turli harflarga turli indekslar beradi. Agar shartda boshqa belgi mavjud bo‘lsa, shu isbotning asosiy farazi buziladi. Bunday holda massivli algoritmni o‘sha ko‘rinishda qo‘llash mumkin emas.

</details>

## Murakkablik tahlili

n ni qayta ishlanadigan belgilar soni, sigma ni alifbo o‘lchami deb olaylik. Massiv ajratish O(sigma), satrni ko‘rib chiqish O(n), natijani chiqarish O(sigma) vaqt oladi. Umumiy vaqt O(n+sigma), yordamchi xotira O(sigma). Alifbo 26 bo‘lsa, bular O(n) va O(1) ga soddalashadi. Kirish satrining o‘zi va chiqariladigan javob alohida hisoblanishi mumkin. Kod nuqtalari dasturi esa n ta qiymat chiqarishi sababli natijani saqlash uchun O(n) joy oladi.

HashMap amallari odatda kutilgan O(1) bo‘ladi, lekin hash jadvalining ishlash sharoitlari va kolliziyalari hisobga olinishi kerak. Tartibli daraxt ishlatilsa, k ta turli belgi uchun har yangilash O(log k). Saralash bilan siqish n ta qiymatni tartiblashda O(n log n) vaqt sarflashi mumkin. Tanlovni faqat asimptotik bahoga emas, masaladagi xotira chegarasiga ham asoslang.

## Variantlar va kengaytmalar

Unicode matnida bir xil ko‘rinadigan yozuvlar turli kod nuqtalari ketma-ketligiga ega bo‘lishi mumkin. Masalan, oldindan birlashtirilgan é va e harfiga birikuvchi urg‘u qo‘shilgan variant ko‘rinishdan o‘xshash. Normalizatsiya (normalization) shunday ketma-ketliklarni ma'lum standart shaklga keltirishi mumkin. Ammo olimpiada masalasi kod nuqtalarini aynan solishtirishni talab qilsa, normalizatsiya qilish javobni o‘zgartiradi. Faqat shart ruxsat bergan transformatsiyalarni bajaring.

Katta va kichik harfni teng hisoblash ham alohida talab. ASCII holatida `A..Z` ni `a..z` ga o‘tkazish oson. Unicode case folding esa ayrim hollarda uzunlikni ham o‘zgartirishi mumkin. Python `casefold()` va Java dagi registr o‘zgartirish usullari bir xil vazifani har doim bir xil natija bilan bajarmaydi. Olimpiadada ko‘pincha aniq ASCII shartlari beriladi; shunda oddiy kod foydali va isbot oson.

Masalada belgilar aslida katta butun sonlar bo‘lsa ham, satr algoritmlarining ko‘pi tenglikka asoslanadi. Prefiks funksiya yoki Z-funksiya uchun sonlarni siqish shart emas, chunki faqat teng yoki teng emasligini bilish kifoya. Trie uchun esa indeksli o‘tishlar jadvalini yaratishda siqish foyda beradi. Leksikografik tartib kerak bo‘lsa, akslantirish tartibni saqlashi ham zarur.

## Tuzoq: ko‘p uchraydigan xatolar

- **Tuzoq 1:** `ord('7')` 7 emas, 55. Raqam belgisidan son olish uchun `ord(c)-ord('0')` ishlating. Avval belgi raqam ekanini shartdan yoki tekshiruvdan biling.
- **Tuzoq 2:** Python massivining manfiy indeksi xato bermasligi mumkin. `A` uchun `ord(c)-97` manfiy; ayrim manfiy indekslar massiv oxiriga murojaat qilib, yashirin noto‘g‘ri javob beradi.
- **Tuzoq 3:** Java `char` har doim to‘liq Unicode belgisi emas. Emoji uchun `codePoints()` kerak bo‘lishi mumkin.
- **Tuzoq 4:** UTF-8 matnining bayt uzunligini belgilar soni deb qabul qilmang. Indeks birligini dastur boshida belgilab oling.
- **Tuzoq 5:** `strip()` bosh yoki oxirdagi bo‘shliqni ham yo‘qotadi. Bo‘shliq alifboga kirsa, faqat qator yakunini olib tashlang.

## Olimpiada patternlari

- Shartda faqat `a` dan `z` gacha bo‘lgan harflar berilgan va harflar necha marta uchrashi so‘ralgan: 26 katakli massiv.
- Belgilar katta kod yoki ixtiyoriy butun son bo‘lib, noyoblari kam bo‘lsa: lug‘at yoki koordinatalarni siqish.
- Satrning o‘zi emas, harf tarkibi muhim bo‘lsa: chastota vektori, anagramma yoki bit niqobi.
- Satr indekslari, kod qiymatlari yoki turli til belgilarini solishtirish so‘ralsa: avval kod nuqtasi, kod birligi yoki bayt modelini aniqlash.

## Mustaqil tahlil va amaliy topshiriqlar

Bir varaqda 26 katak chizing va `banana` so‘zini sanab chiqing. Har qadamda avvalgi yig‘indi bilan yangi yig‘indining farqi birga teng bo‘lishini tekshiring. Oxirida barcha chastotalar yig‘indisi satr uzunligiga teng bo‘lishi kerak. Bu invariant test yozishda ham foydali: agar yig‘indi n dan farq qilsa, biror belgini tashlab ketgansiz yoki ikki marta sanagansiz. Ammo yig‘indi to‘g‘ri chiqishi barcha kataklar to‘g‘ri ekanini o‘zi kafolatlamaydi; alohida qiymatlarni ham solishtiring.

Keyin `aaaa`, `zyx`, bo‘sh satr va barcha 26 harfdan iborat satrda dasturingizni sinang. Bo‘sh satr uchun kirishda haqiqiy bo‘sh qator bo‘lishi kerak. Umuman kirish berilmasa, u boshqa holat; dastur formati buzilgan bo‘ladi. Katta satrni generatsiya qilib, natija yig‘indisini tekshiring. Harfni kod nuqtasiga aylantiruvchi dasturda A, bo‘shliq, é va emoji ishtirokidagi satrni ishlating. Java va Python javoblari kod nuqtalari bo‘yicha bir xil chiqishi kerak.

Nihoyat o‘zingizga savol bering: agar alifbo 26 emas, millionta raqamdan iborat bo‘lsa, lekin n faqat 100 bo‘lsa, million katakli massiv ajratish ma'qulmi? Bu yerda kichik lug‘at yetarli. Aksincha n million bo‘lib, alifbo 26 bo‘lsa, massiv tez va qulay. Bu fikrlash keyingi murakkab algoritmlarda ham takrorlanadi: masalan, Trie ning har tugunida 26 o‘tish ajratish xotirani ko‘paytiradi, lug‘at esa faqat mavjud qirralarni saqlaydi.

Darsning asosiy xulosasi shuki, algoritm yozishdan oldin elementlarning ifodasini aniqlash kerak. Keyingi mavzuda satrni saqlash va o‘zgartirish narxini chuqurroq o‘rganamiz.

## Xotira modeli bilan bog‘liq qo‘shimcha mashq

Bir millionta ASCII belgi o‘qiladigan masalada dastur faqat har bir harf chastotasini chiqarishi kerak deb faraz qilaylik. Siz butun matnni saqlab keyin sanashingiz yoki oqimdagi belgilarni bo‘laklab o‘qib, natijani darhol yangilashingiz mumkin. Birinchi yo‘l sodda: indekslar kerak bo‘lsa, satr doim qo‘lingizda. Ikkinchi yo‘l xotira bo‘yicha samaraliroq, chunki qayta ishlangan ma'lumot endi kerak emas. Lekin UTF-8 matnini bo‘laklab o‘qiganda bayt chegarasi belgi chegarasiga mos kelmasligi mumkin. Shu sababli matnli buferlangan o‘quvchi yoki to‘g‘ri oqimli dekoder ishlatish zarur. ASCII shartida bu muammo yo‘q, chunki bir belgi bir baytga mos keladi. Bu ikki masalani bir xil kod bilan yechish mumkin deb taxmin qilishdan avval kirish formatini va chiqishning ma'nosini yozib oling. Tezlik uchun baytlar ustida ishlashni tanlasangiz, indeks va chastota modeli o‘zgarmaganini isbotlang. Natijada optimallashtirish tasodifiy taxminga emas, masala shartidagi kafolatga asoslanadi.
