# Palindromlar va markazdan kengaytirish

## Masalaning intuitiv g‘oyasi

Tasavvur qiling, harflardan iborat uzun lenta stol ustida yotibdi. Lentaning bir joyiga ko‘zgu qo‘ysak, uning ikki tomonidagi harflar bir xil tartibda aks etishi mumkin. Ko‘zgu aynan harf ustiga ham, ikkita qo‘shni harf orasiga ham qo‘yiladi. Birinchi holatda toq uzunlikdagi, ikkinchi holatda juft uzunlikdagi simmetrik bo‘laklar hosil bo‘ladi. Palindromlarni izlashning markazdan kengaytirish (expand around center) usuli shu tasavvurga asoslanadi. O‘rtadagi moslik allaqachon ma’lum bo‘lsa, undan kattaroq palindromni tekshirish uchun butun bo‘lakni yana o‘qish kerak emas: faqat ikki yangi chekka belgini tekshirish kifoya. Bu g‘oya keyinchalik Manacher algoritmida yanada kuchli shaklda ishlatiladi.

Masalan, `radar` satrining o‘rtasidagi `d` ni oling. Uning yonidagi ikkita `a` teng. Keyingi ikki tomondagi `r` ham teng. Shu sabab uchta palindromni ketma-ket hosil qildik: `d`, `ada` va `radar`. `abba` satrida esa ikkita `b` orasidagi bo‘shliq markaz bo‘ladi. Ushbu ikki holatni birgalikda hisobga olmaslik ko‘p boshlang‘ich yechimlarda noto‘g‘ri javobga sabab bo‘ladi. Eng yaxshi algoritmni tanlashdan oldin masalada aynan qaysi turdagi obyekt sanalayotganini aniqlash muhim.

## Qat’iy ta’riflar va indekslar

Satr uzunligini `n` deymiz. Indekslar noldan boshlanadi. Yarim ochiq interval (half-open interval) `[l,r)` chap chegarani o‘z ichiga oladi, o‘ng chegarani esa olmaydi. Uning uzunligi `r-l`. Palindrom (palindrome) shunday satrki, uni teskari tartibda o‘qiganda aynan o‘sha satr hosil bo‘ladi. Formal ravishda barcha ruxsat etilgan `k` uchun `s[l+k] = s[r-1-k]` bo‘lishi kerak. Qism satr (substring) uzluksiz interval, qism ketma-ketlik (subsequence) esa ayrim belgilarni tashlab ketishga ruxsat beradi. Masalan, `abcda` ichidagi `aa` qism ketma-ketlik, lekin qism satr emas. Ushbu darsda faqat uzluksiz bo‘laklar bilan ishlaymiz.

Bo‘sh satr va bir belgili satr palindrom hisoblanadi, chunki farqli simmetrik juft mavjud emas. Biroq palindromik qism satrlar soni so‘ralganda, odatda bo‘sh intervallar javobga qo‘shilmaydi. Bitta matnda bir xil yoziladigan bo‘lak turli joylarda uchrashi mumkin. `aaa` satrida uchta `a`, ikkita `aa`, bitta `aaa` bor. Jami olti uchrash, ammo atigi uchta turli palindrom mavjud. Bu farq markazdan kengaytirish bilan Eertree algoritmining vazifalarini bir-biridan ajratadi.

## Sodda yechimdan optimalroq usulga

Dastlab barcha boshlanish va tugash indekslarini tanlab, har bir bo‘lakni ikki ko‘rsatkich bilan tekshirish mumkin. Bunday yechimni kichik testlar uchun mustaqil etalon sifatida saqlash foydali. Bo‘sh bo‘lmagan intervallar soni `n(n+1)/2`. Ularning har biri uzunligiga mutanosib vaqt talab qilishi mumkin. Bir xil harflardan iborat satrda tekshiruvlarning hech biri erta to‘xtamaydi. Shu sabab umumiy vaqt kubik darajaga yetadi. `s[l:r] == s[l:r][::-1]` kabi qisqa Python ifodasi ham nusxa yaratadi va ichki taqqoslashni bepul qilmaydi. Java da ham substring va reverse amallari uzunlikka bog‘liq.

Markazdan kengaytirishda interval tanlash o‘rniga markazni tanlaymiz. Markazni kasr son bilan saqlashga hojat yo‘q. `c` butun soni ikki baravar geometrik markazni bildiradi. U noldan `2n-2` gacha yuradi. Chap va o‘ng boshlang‘ich indekslar mos ravishda `c//2` va `(c+1)//2`. Juft c bo‘lsa ikkala ko‘rsatkich bitta harfga tushadi; toq c bo‘lsa ular yonma-yon bo‘ladi. Har muvaffaqiyatli taqqoslashda bitta yangi palindrom topiladi, keyin chap ko‘rsatkich bittaga kamayib, o‘ng ko‘rsatkich bittaga oshadi. Birinchi mos kelmaslikdan keyin shu markaz bo‘yicha izlash tugaydi.

## Psevdokod va invariant

```text
count = 0
for c = 0 .. 2*n-2:
    l = floor(c/2)
    r = floor((c+1)/2)
    while l >= 0 and r < n and s[l] == s[r]:
        count += 1
        l -= 1
        r += 1
return count
```

Sikl sharti chegarani belgilarga murojaat qilishdan oldin tekshiradi. Invariant (invariant) shundan iboratki, har bir ichki iteratsiya boshida ochiq ichki interval, ya’ni chap va o‘ng ko‘rsatkich orasidagi belgilar palindromdir. Dastlab interval bo‘sh yoki markazning o‘zi bilan bog‘liq. Agar ikkita chekka belgi teng bo‘lsa, ichki simmetriya saqlanib, yangi uzunroq palindrom hosil bo‘ladi. Agar ular teng bo‘lmasa, ichkaridagi moslikdan qat’i nazar tashqi bo‘lak palindrom bo‘lolmaydi. Bu invariantni uzunlik bo‘yicha induksiya bilan ham ko‘rsatish mumkin. Uni tushunish kodni yodlashdan muhimroq, chunki shu fikr orqali ko‘plab interval algoritmlarini mustaqil hosil qilish mumkin.

## To‘g‘rilik isboti

<details><summary>To‘liq matematik isbotni ochish</summary>

Har qanday bo‘sh bo‘lmagan `[L,R)` palindromning ikki baravar markazi `L+R-1` bo‘ladi. Ushbu qiymat markazlar siklidagi butun sonlardan biri. Shu markazdan boshlab `L` va `R-1` chegaralarigacha kengaytirish paytida tekshiriladigan barcha simmetrik juftlar teng, chunki berilgan interval palindrom. Shuning uchun algoritm bu chegaralarga albatta yetib keladi va aynan shu bo‘lakni sanaydi. Bundan to‘liqlik kelib chiqadi: hech bir palindrom tashlab ketilmaydi.

Endi algoritm sanagan intervalni ko‘raylik. Dastlab eng ichki qism palindrom; har bir qadamda teng chekka belgilar qo‘shiladi. Induksiya bo‘yicha har bir sanalgan interval palindrom bo‘ladi. Demak, ortiqcha noto‘g‘ri bo‘lak sanalmaydi. Nihoyat, har bir intervalning markazi yagona va bir markazda chegaralar har safar qat’iy tashqariga siljiydi. Bir xil interval ikki marta uchramaydi. Shu uch xossa — to‘liqlik, to‘g‘rilik va takrorlanmaslik — natija barcha palindromik uchrashlar soniga tengligini isbotlaydi. Eng uzun bo‘lakni qidirishda esa aynan shu to‘plamdan maksimal uzunlik tanlanadi. Teng uzunliklarda kichik boshlanish indeksi tanlansa, eng chapdagi optimal javob topiladi.

</details>

## Murakkablik va eng yomon holat

Markazlar soni chiziqli. Bitta markazdan har ikki tomonga kengayish soni satr uzunligidan oshmaydi. Shuning uchun yuqori chegara `O(n²)`. Bir xil harflar satrida barcha intervallar palindrom bo‘ladi va algoritm ularning har biri uchun bir muvaffaqiyatli iteratsiya bajaradi. Bu pastki chegara ham kvadratik ekanligini ko‘rsatadi. Natijada eng yomon holatdagi vaqt `Θ(n²)` bo‘ladi. Agar satrda ko‘p mos kelmasliklar uchrasa, amalda tezroq tugashi mumkin, lekin tasodifiy satrdagi tezlikni barcha kirishlar uchun kafolat deb bo‘lmaydi. Qo‘shimcha massiv saqlanmaydi: hisoblagich va bir nechta indeks kifoya, yordamchi xotira `O(1)`. Natija satri nusxasi qaytarilsa uning xotirasi alohida hisoblanadi.

Masalan, ikki yuz mingta bir xil harfli satrda natija yigirma milliarddan ortadi. Java da `int` bu miqdorni saqlay olmaydi, shuning uchun hisoblagich `long` bo‘lishi shart. Python butun sonlari avtomatik kattalashadi. Biroq xotira muammosi yo‘qligi vaqt muammosi yo‘q degani emas. Katta satrda faqat son yoki eng uzun palindrom kerak bo‘lsa, Manacher ancha mos keladi. Agar barcha intervallarni alohida chiqarish so‘ralsa, natijaning o‘zi kvadratik bo‘lishi mumkin; hech qanday algoritm bunday chiqishni chiziqli vaqt ichida to‘liq yozib bera olmaydi.

## Variantlar va amaliy kengaytmalar

Birinchi dastur palindromlarning barcha uchrashlarini sanaydi. Ikkinchi dastur maksimal uzunlik va boshlanish indeksini saqlaydi. Tenglik qoidasi masalada leksikografik eng kichik bo‘lak talab qilsa, oddiy chapdagi indeks yetarli emas: bo‘laklarning yozilishini ham taqqoslash kerak. Bu taqqoslashning narxi alohida hisoblanadi. Belgilarni almashtirishga ruxsat etilgan masalada markazdan chiqib borayotganda farqli juftlar sonini ham yuritish mumkin. Har xil juft uchun kamida bitta almashtirish zarur; ruxsat etilgan chegara oshganda to‘xtaymiz. Bunda ham eng yomon holat kvadratik qoladi.

Boshqa foydali variant — markaz bo‘yicha barcha palindromik intervallarni keyingi dinamik dasturlashga uzatish. Masalan, `[l,r)` palindrom bo‘lsa, oldingi optimal prefiksga ushbu bo‘lakni qo‘shib yangi prefiksga o‘tamiz. Markazlar tartibi shu amallarni ayrim masalalarda to‘g‘ri tartiblaydi; bu modulning DP darsida isbotlanadi. Qism ketma-ketliklar uchun bu usul yetarli emas: belgilar orasida uzilishlar borligi sababli oddiy geometrik markaz endi barcha tanlovlarni ifodalamaydi. Turli palindromlarni sanashda esa bo‘laklarning matnini set ichiga qo‘shish kichik kirishda to‘g‘ri, lekin nusxa olish va hash xarajatlari tufayli katta kirishda samarali emas.

## Tuzoqlar

- **Faqat harf ustidagi markazlar.** `abba` kabi juft uzunlikdagi palindrom yo‘qoladi. Harf orasidagi markazlar ham alohida tekshirilsin.
- **Chegarani keyin tekshirish.** Python manfiy indeksni satr oxiriga bog‘laydi, Java esa istisno chiqaradi. Avval chegarani, keyin belgini tekshiring.
- **Maksimal radiusni bitta uchrash deb sanash.** Har muvaffaqiyatli kengayish yangi intervaldir, shu sabab barcha kichik radiuslar ham sanaladi.
- **Turli yozilish va uchrashni chalkashtirish.** `aaa` uchun olti uchrash, uchta turli palindrom chiqishi kerak.
- **Javobni har qadamda nusxalash.** Eng uzun bo‘lak uchun indeks va uzunlikni saqlab, satrni faqat yakunda kesib olish kifoya.

## Olimpiada patternlari

- Kichik yoki o‘rta uzunlikdagi satrda barcha simmetrik uzluksiz bo‘laklarni topish: markazdan kengaytirish odatda sodda va xavfsiz.
- Bir nechta eng uzun javobdan chapdagisini tanlash: uzunlik bilan birga boshlanish indeksini yuriting, matnni doim nusxalamang.
- Bitta almashtirishga yoki bir nechta nomoslikka ruxsat berilgan simmetriya: ichki siklga nomoslik hisoblagichini qo‘shish mumkin.
- Juda katta statik satrda radiuslar yoki sonlar kerak bo‘lsa: markaz g‘oyasini saqlang, ammo Manacher orqali takroriy tekshiruvlarni olib tashlang.

## Mustaqil tekshirish strategiyasi

Kichik uzunlikda barcha intervallarni teskari o‘qib mustaqil javob hisoblang. Bu oracle optimallashtirilgan koddan farqli mantiq asosida qurilgan bo‘lishi kerak. Masalan, bitta belgi, ikki teng belgi, ikki turli belgi, navbatlashib kelgan harflar, to‘liq simmetrik va bir xil harflar satrlarini alohida tekshiring. Eng uzun bo‘lak tanlashda teng uzunlikli javoblar mavjud bo‘lgan satr ham foydali. `babad` da `bab` va `aba` ikkalasi uch uzunlikka ega, eng chapdagi javob `bab`. Tasodifiy testlarda alifboni atigi ikki yoki uch belgidan iborat qilish ko‘p simmetrik holatlarni yuzaga keltiradi. Katta sinovda hamma harflarni bir xil tanlash esa vaqt murakkabligini ko‘rsatadi. Bunday testlar kodni faqat namuna uchun emas, turli chegaralarda ishlaydigan umumiy dasturga aylantiradi.

## Qadamma-qadam ishlangan misollar

### Misol 1: Toq markazlar ustma-ust tushadi

Kirish satri: `ababa`. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| Markaz × 2 | l | r | Bo‘lak | Jami | Izoh |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | a | 1 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [0,1) palindrom. |
| 0 | -1 | 1 | — | 1 | Chegaraga yetdik. |
| 1 | 0 | 1 | — | 1 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 2 | 1 | 1 | b | 2 | Chekka belgilar b va b teng; ichki bo‘lak avval tekshirilgan. [1,2) palindrom. |
| 2 | 0 | 2 | aba | 3 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [0,3) palindrom. |
| 2 | -1 | 3 | — | 3 | Chegaraga yetdik. |
| 3 | 1 | 2 | — | 3 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 4 | 2 | 2 | a | 4 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [2,3) palindrom. |
| 4 | 1 | 3 | bab | 5 | Chekka belgilar b va b teng; ichki bo‘lak avval tekshirilgan. [1,4) palindrom. |
| 4 | 0 | 4 | ababa | 6 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [0,5) palindrom. |
| 4 | -1 | 5 | — | 6 | Chegaraga yetdik. |
| 5 | 2 | 3 | — | 6 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 6 | 3 | 3 | b | 7 | Chekka belgilar b va b teng; ichki bo‘lak avval tekshirilgan. [3,4) palindrom. |
| 6 | 2 | 4 | aba | 8 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [2,5) palindrom. |
| 6 | 1 | 5 | — | 8 | Chegaraga yetdik. |
| 7 | 3 | 4 | — | 8 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 8 | 4 | 4 | a | 9 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [4,5) palindrom. |
| 8 | 3 | 5 | — | 9 | Chegaraga yetdik. |

**Natija:** 9. Bu satrda markazlar ikki baravar indekslar bilan raqamlanadi. Nol markazda faqat birinchi harf, ikki markazda bitta b va uning atrofidagi aba topiladi. To‘rt markazda a, bab va ababa ketma-ket paydo bo‘ladi. Oltinchi markaz ikkinchi aba ni hosil qiladi. Sakkizinchi markazda so‘nggi a qoladi. Juft uzunlikli markazlar yonidagi harflar farqli bo‘lgani sabab hech qanday uchrash bermaydi. Natijada beshta bir belgili, uchta uch belgili va bitta besh belgili palindrom bor. Bir xil yozilgan aba ikki marta sanalishi kerak.

### Misol 2: Juft markaz va tashqi chegaralar

Kirish satri: `aabbaa`. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| Markaz × 2 | l | r | Bo‘lak | Jami | Izoh |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | a | 1 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [0,1) palindrom. |
| 0 | -1 | 1 | — | 1 | Chegaraga yetdik. |
| 1 | 0 | 1 | aa | 2 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [0,2) palindrom. |
| 1 | -1 | 2 | — | 2 | Chegaraga yetdik. |
| 2 | 1 | 1 | a | 3 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [1,2) palindrom. |
| 2 | 0 | 2 | — | 3 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 3 | 1 | 2 | — | 3 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 4 | 2 | 2 | b | 4 | Chekka belgilar b va b teng; ichki bo‘lak avval tekshirilgan. [2,3) palindrom. |
| 4 | 1 | 3 | — | 4 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 5 | 2 | 3 | bb | 5 | Chekka belgilar b va b teng; ichki bo‘lak avval tekshirilgan. [2,4) palindrom. |
| 5 | 1 | 4 | abba | 6 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [1,5) palindrom. |
| 5 | 0 | 5 | aabbaa | 7 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [0,6) palindrom. |
| 5 | -1 | 6 | — | 7 | Chegaraga yetdik. |
| 6 | 3 | 3 | b | 8 | Chekka belgilar b va b teng; ichki bo‘lak avval tekshirilgan. [3,4) palindrom. |
| 6 | 2 | 4 | — | 8 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 7 | 3 | 4 | — | 8 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 8 | 4 | 4 | a | 9 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [4,5) palindrom. |
| 8 | 3 | 5 | — | 9 | Chekka belgilar farqli; shu markazda kattaroq palindrom bo‘la olmaydi. |
| 9 | 4 | 5 | aa | 10 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [4,6) palindrom. |
| 9 | 3 | 6 | — | 10 | Chegaraga yetdik. |
| 10 | 5 | 5 | a | 11 | Chekka belgilar a va a teng; ichki bo‘lak avval tekshirilgan. [5,6) palindrom. |
| 10 | 4 | 6 | — | 11 | Chegaraga yetdik. |

**Natija:** 11. Bu safar aynan o‘rtadagi ikki b orasidan kengayish bb, abba va aabbaa intervallarini beradi. Chapdagi ikkita a orasida aa va o‘ngdagi ikkita a orasida yana aa topiladi. Harf ustidagi markazlar kamida bitta bo‘lak hosil qiladi, lekin katta toq palindromlar yo‘q. O‘rta markazda tashqi chegaraga yetilganda chap ko‘rsatkich manfiy, o‘ng ko‘rsatkich uzunlikka teng bo‘ladi. Shu qadamda satr indeksini o‘qimaslik lozim. Jadvalda to‘xtash qatori yangi uchrashni anglatmaydi; faqat oldingi jami qiymatni saqlaydi.

