# Satrlarda ikki ko‘rsatkich va siljuvchi oyna

## Dars maqsadi va intuitiv g‘oya

Kitobdagi bir jumlani shaffof ramka bilan belgilaganingizni tasavvur qiling. Ramkaning o‘ng chetini sursangiz, yangi so‘zlar kiradi; chap chetini sursangiz, eski so‘zlar chiqib ketadi. Har safar butun matnni qaytadan o‘qish o‘rniga, faqat kirgan va chiqqan elementlar haqida hisob yuritasiz. Siljuvchi oyna (sliding window) algoritmi shunday ishlaydi. Ikki ko‘rsatkich (two pointers) usuli esa satr yoki massivning turli joylarini nazorat qiluvchi ikkita indeks yordamida yechim qurishning kengroq oilasidir.

Satrning barcha uzluksiz bo‘laklarini tekshirish uchun boshlanish va tugash indekslarini tanlasak, n(n+1)/2 ta variant paydo bo‘ladi. Har bo‘lakni alohida ko‘rib, undagi belgilar takrorlanishini tekshirsak, vaqt hatto O(n³) ga yetishi mumkin. Lekin ayrim shartlar uchun oynani uzaytirish va qisqartirishning aniq qoidasi mavjud. Biz shunday xususiyatni topganimizda n uzunlikdagi satrni bir yoki ikki marta yurib, optimal javob olamiz. Darsda takrorsiz eng uzun qism satrni, ko‘pi bilan k turli belgili qism satrlarni sanashni va bu usul qachon ishlamasligini o‘rganamiz.

## Qat'iy ta'riflar

Oyna — satrning [l,r] yoki [l,r) oralig‘i. Birinchi ko‘rinishda r ham kiradi, uzunlik r−l+1; ikkinchisida r kirmaydi, uzunlik r−l. Bir dastur ichida ikkita konvensiyani sababsiz aralashtirmang. Darsning asosiy algoritmlarida r joriy qo‘shilgan belgining indeksi, ya'ni yopiq [l,r] interval ishlatiladi. Oyna bo‘sh holatda l=r+1 bo‘lishi mumkin.

Yaroqli oyna (valid window) — masaladagi talabni qanoatlantiradigan interval. Takrorsiz qism satrda barcha belgilar turli bo‘lishi kerak. Ko‘pi bilan k turli harfli masalada esa oynadagi noyob harflar soni k dan oshmasligi kerak. Har ikkala xususiyat qisqartirishga nisbatan yopiq: yaroqli oynadan belgilarni olib tashlasak, u yana yaroqli qoladi. Noto‘g‘ri oynani o‘ngga uzaytirish esa uni o‘z-o‘zidan to‘g‘rilamaydi. Aynan shu monotonlik (monotonicity) chap indeksni faqat o‘ngga yuritishga imkon beradi.

Oynaning holati sanash massivi, lug‘at, oxirgi uchrash indeksi yoki boshqa ma'lumotlar tuzilmasi yordamida ifodalanadi. Shartga moslikni tekshirish uchun butun oynani aylanib chiqmaslik maqsad qilinadi. Masalan, chastota massivi bilan qaysi harf ikki marta uchraganini bilamiz. Oxirgi uchrash indekslari yordamida esa takrorlangan harfning oldingi pozitsiyasidan birdan sakrab o‘tish mumkin.

## Misol 1: takrorsiz eng uzun qism satr

`abbaac` satrini olaylik. Oxirgi uchrashlar dastlab −1. r indeksni chapdan o‘ngga yurgizamiz. Har yangi c uchun l=max(l,last[c]+1) formulasi bilan oynani yangilaymiz. Agar c oldin uchramagan bo‘lsa, last[c]=−1 va chap chegara o‘zgarmaydi.

| r | c | Avvalgi last[c] | Yangi l | Yaroqli oyna | best |
|---:|---|---:|---:|---|---:|
| 0 | a | -1 | 0 | a | 1 |
| 1 | b | -1 | 0 | ab | 2 |
| 2 | b | 1 | 2 | b | 2 |
| 3 | a | 0 | 2 | ba | 2 |
| 4 | a | 3 | 4 | a | 2 |
| 5 | c | -1 | 4 | ac | 2 |

r=3 dagi qadamga e'tibor bering. a ilgari nol indeksda turgan, ammo u hozirgi oynadan tashqarida. l ni shunchaki last[a]+1 ga tenglasak, l=1 bo‘lib orqaga qaytadi va `bba` noto‘g‘ri oynasi paydo bo‘ladi. max funksiyasi bu xatoni oldini oladi. Javob 2, mumkin bo‘lgan eng uzun oynalardan biri `ab`.

## Misol 2: ko‘pi bilan k turli harfli qism satrlarni sanash

`abac` satrida k=2 bo‘lsin. Bu safar eng uzun bo‘lakni emas, barcha yaroqli bo‘sh bo‘lmagan qism satrlar sonini so‘raymiz. Har r uchun minimal yaroqli l ni saqlaymiz. Oyna yaroqli bo‘lmaguncha chapdan belgilarni olib tashlaymiz. Oyna yaroqli bo‘lganda, r da tugaydigan barcha boshlanishlar l dan r gacha mos keladi.

| r | Qo‘shilgan belgi | l | Noyob harflar | r da tugaydigan yaroqli son | Jami |
|---:|---|---:|---:|---:|---:|
| 0 | a | 0 | 1 | 1 | 1 |
| 1 | b | 0 | 2 | 2 | 3 |
| 2 | a | 0 | 2 | 3 | 6 |
| 3 | c | 2 | 2 | 2 | 8 |

Oxirgi qadamda `abac` uch turli harfga ega. Chapdan a ni chiqaramiz, ammo a yana mavjudligi sabab noyoblar soni hali uch. b ni ham chiqaramiz, endi `ac` ikki turli harfga ega. Shu r da `ac` va `c` yaroqli. Jami 8 ta. Bu qo‘lda hisoblashda bir xil ko‘rinishdagi qism satrlar turli indekslarda bo‘lsa alohida sanaladi. Noyob qism satrlar soni boshqa masala bo‘lib, suffiks tuzilmalaridan foydalanishi mumkin.

## Psevdokod

```text
cnt[0..25] ← 0
l ← 0, distinct ← 0, ans ← 0
har r = 0..n−1 uchun:
    c ← s[r]
    agar cnt[c] = 0: distinct ← distinct + 1
    cnt[c] ← cnt[c] + 1
    while distinct > k:
        d ← s[l]
        cnt[d] ← cnt[d] − 1
        agar cnt[d] = 0: distinct ← distinct − 1
        l ← l + 1
    ans ← ans + r − l + 1
```

Takrorsiz masalada shu umumiy usuldan foydalanib cnt[c] birdan oshganda oynani qisqartirish mumkin. Biroq faqat yangi belgi eski takrorni yuzaga keltiradi, shuning uchun last massivi yordamida l ni birdan kerakli joyga ko‘chirish sodda. Ko‘pi bilan k turli harfli masalada esa bir necha turdagi belgining sonini saqlash kerak; last formulasini o‘sha ko‘rinishda ishlatish yetarli emas.

## To‘g‘rilik isboti

<details><summary>Minimal chap chegara va sanash formulasining isboti</summary>

Takrorsiz oyna uchun invariant: r−1 da tugaydigan eng uzun takrorsiz qism satr [l,r−1]. Yangi c qo‘shilganda oldingi oynadagi boshqa belgilar orasida takror paydo bo‘lmaydi; faqat c ning oxirgi uchrashi muammo bo‘lishi mumkin. Agar last[c] < l bo‘lsa, u oynadan tashqarida, yangi oyna yaroqli. Agar last[c] ≥ l bo‘lsa, c ning eski uchrashini chiqarish zarur. Buning uchun minimal chap chegara last[c]+1. Max formulasi ikkala holatni qamraydi. Bundan kichik chap indeks yo oldingi takrorni, yo yangi c takrorini o‘z ichiga oladi. Demak har r uchun eng uzun yaroqli oyna topilgan. Barcha r lar bo‘yicha maksimal uzunlik global optimal javobdir.

Ko‘pi bilan k turli harfli oynada invariant: cnt haqiqiy oynaning chastotalarini, distinct esa musbat chastotalar sonini saqlaydi. Qo‘shish yoki olib tashlashda faqat bitta katak o‘zgaradi. Nolga o‘tish yoki noldan chiqish noyoblar sonini mos ravishda o‘zgartiradi. While sikli shartni tiklaydi va birinchi yaroqli chegarada to‘xtaydi. Avvalgi l dan chapdagi boshlanishlar oldingi r uchun ham noto‘g‘ri edi; yangi belgi qo‘shilishi turli harflar sonini kamaytirmaydi. Shu sabab hech qaysi oldingi boshlanish qayta yaroqli bo‘lib qolmaydi.

Natijada aynan l..r boshlanishlari r da tugaydigan yaroqli bo‘laklarni beradi. Ular soni r−l+1. Har bir bo‘sh bo‘lmagan qism satr yagona o‘ng chegaraga ega, shuning uchun bu sonlarni barcha r bo‘yicha qo‘shish hech narsani ikki marta sanamaydi va hech narsani tashlab ketmaydi. k=0 bo‘lsa oyna bo‘sh bo‘lguncha qisqaradi, r−l+1 nol chiqadi.

</details>

## Murakkablik tahlili

r n marta oldinga yuradi. l ichki while siklida ko‘p marta siljishi mumkin, lekin butun bajarilish davomida u ham n dan ortiq oshmaydi. Shu sabab ichma-ich while va for mavjud bo‘lsa ham, jami qadamlar O(n). Har bir belgi bir marta oynaga kiradi, ko‘pi bilan bir marta chiqadi. Massivli chastota yangilanishlari O(1), demak umumiy vaqt O(n), yordamchi xotira O(sigma), kichik lotin alifbosida O(1).

Qism satrlar sonini hisoblashda natija n(n+1)/2 gacha yetishi mumkin. n=200000 bo‘lganda bu 20000100000, Java int chegarasidan katta. Shuning uchun javob long bo‘lishi shart. Python int bunday qiymatni saqlay oladi. Eng uzun qism satr uzunligi esa n dan oshmaydi; n int ga sig‘adigan shartda int yetarli. Ikki masalaning javob turlari farq qilishiga e'tibor bering.

## Variantlar va kengaytmalar

Uzunligi aniq m bo‘lgan oynada chap chegara erkin tanlanmaydi: r≥m−1 bo‘lganda l=r−m+1. Har yangi belgini qo‘shib, m pozitsiya oldingi belgini chiqaramiz. Anagramma qidirish, uzunligi m bo‘lgan qism satrda harflar soni yoki hash qiymatini yangilash shu modelga kiradi. Oyna uzunligi doim bir xil bo‘lgani uchun alohida while sikli shart emas.

Aynan k turli harfli qism satrlar sonini hisoblash uchun `atMost(k) − atMost(k−1)` formulasi ishlaydi. Chunki ko‘pi bilan k to‘plami ko‘pi bilan k−1 to‘plamini va aynan k bo‘lgan bo‘laklarni o‘z ichiga oladi. k=0 holatini alohida aniqlang: bo‘sh bo‘lmagan qism satrlar orasida aynan nol turli belgili bo‘lak yo‘q. atMost manfiy argument uchun nol qaytarilishi mumkin.

Eng qisqa qamrovchi oyna masalasida talab teskari: masalan, har bir kerakli harf kamida ma'lum miqdorda bo‘lsin. O‘ngga kengaytiramiz, shart bajarilganda chapdan qisqartirib, har bir yaroqli uzunlikni minimumga solishtiramiz. Bu yerda while shartining ma'nosi oldingi masaladagidan boshqa. Har doim yaroqlilikni va optimallashtirish yo‘nalishini alohida yozib oling.

Hamma interval shartlari monoton emas. Masalan, belgilarni sonlar bilan almashtirib, manfiy qiymatlar ham qatnashadigan yig‘indi chegarasini olaylik. Noto‘g‘ri oyna keyingi manfiy element qo‘shilganda yaroqli bo‘lib qolishi mumkin. Shuning uchun oddiy chapdan qisqartirish ayrim optimal javoblarni yo‘qotadi. Bunday masalada prefiks yig‘indi, hash map yoki tartibli ma'lumotlar tuzilmasi kerak bo‘lishi mumkin.

## Tuzoqlar

- **Tuzoq 1:** Yopiq va yarim ochiq interval uzunliklari farq qiladi. r−l va r−l+1 ni aralashtirmang.
- **Tuzoq 2:** last massividan foydalanishda chap chegarani max orqali yangilang; `abba` muhim qarshi misol.
- **Tuzoq 3:** Noyob belgilar sonini har olib tashlashda kamaytirmang. Faqat chastota nolga tushganda kamayadi.
- **Tuzoq 4:** `if` bilan faqat bitta belgi chiqarish ko‘pincha yetarli emas; yaroqli holat tiklanguncha while ishlating.
- **Tuzoq 5:** Barcha qism satrlar soni Java int ga sig‘masligi mumkin; long ishlating.

## Olimpiada patternlari

- Eng uzun uzluksiz bo‘lak va takrorlar yoki turli belgilar chegarasi: o‘zgaruvchi uzunlikdagi oyna.
- Har bir uzunligi m bo‘lgan bo‘lakni tekshirish: o‘zgarmas uzunlikdagi oyna.
- Ko‘pi bilan yoki aynan k turli qiymatli bo‘laklar soni: atMost formulasi.
- Eng qisqa bo‘lak barcha kerakli qiymatlarni qamrasin: shart bajarilganda oynani qisqartirish.

## Mustaqil tahlil

`abcabcbb`, `bbbb`, `pwwkew` satrlarini jadvalda yuriting. Har birida l hech qachon kamaymasligini tekshiring. Ikkinchi masala uchun `aaaa`, k=1 da barcha n(n+1)/2 bo‘lak yaroqli. k=0 da nol. `abcd`, k=1 da faqat bitta belgilik bo‘laklar yaroqli. Shu testlar algoritmning chegaralarini yaxshi qamrab oladi.

Tasodifiy kichik satrlar uchun barcha l va r ni aylanib, `set(s[l:r+1])` yordamida sodda oracle yozing. Keyin tez algoritm natijasi bilan solishtiring. Agar xato chiqsa, joriy r, l va cnt qiymatlarini yozing. Faqat yakuniy javobni kuzatish o‘rniga invariantni tekshirish xatoning aynan qayerda yuz berganini ko‘rsatadi. Keyingi darsda aynan shu chastota ma'lumotini prefiks va anagramma so‘rovlarida ishlatamiz.

## Monotonlikni tekshirish uchun qarshi misol qurish

Algoritmni yozishdan oldin yaroqsiz oynaning xususiyatini tekshirib ko‘ring. Masalan, raqamlar satri ostida qiymatlar yig‘indisi eng ko‘pi bilan besh bo‘lishi kerak. Barcha qiymatlar musbat yoki nol bo‘lsa, yangi element qo‘shish yig‘indini kamaytirmaydi; shu sabab chapdan olib tashlash mantiqan asosli. Endi qiymatlar 6, −3, 1 bo‘lsin. Birinchi qiymat kelganda yig‘indi olti, shart buzildi. Uni darhol chiqarib yuborgan algoritm keyingi manfiy qiymat kelganda butun [0,2] bo‘lagi yaroqli bo‘lishini ko‘rmaydi. Bu misolda oyna yondashuvini ko‘r-ko‘rona qo‘llash noto‘g‘ri. Shartni o‘qiganingizda ikki savol bering: yaroqli bo‘lakning istalgan qismi ham yaroqlimi va yaroqsiz bo‘lakka element qo‘shish uni tuzata oladimi? Takrorsizlik va ko‘pi bilan k turli harfli masalada birinchi javob ha, ikkinchisi yo‘q. Biroq minimal qamrovchi oynada yaroqlilik kengaytirishga nisbatan saqlanadi. Shuning uchun bu turda shart bajarilgandan keyin qisqartirish boshqa invariant bilan ishlaydi. O‘zingiz uchun shunday qarshi misol izlash noto‘g‘ri greedy qarorni kod yozishdan avval aniqlashga yordam beradi.
