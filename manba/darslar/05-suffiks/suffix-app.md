# Suffiks massivning amaliy qo‘llanishlari

## Nega tartiblangan suffikslar kuchli vosita?

Tasavvur qiling, katta matndagi barcha qism satrlarni alohida lug‘atga joylashtirish kerak. Har bir boshlanish va tugash indeksi juftligi bir bo‘lak beradi, biroq ba’zi bo‘laklar bir necha marta takrorlanadi. Masalan `banana` da `ana` ikki marta uchraydi. To‘plamga barcha bo‘laklarni kiritish nazariy jihatdan sodda, lekin uzunligi yuz ming bo‘lgan satrda besh milliarddan ko‘proq interval mavjud. Har intervalni alohida satrga aylantirish esa bundan ham qimmat. Suffiks massiv va LCP yordamida takrorlangan bo‘laklarning katta guruhlarini bitta butun son orqali ifodalash mumkin.

Bu darsda oldingi ikki darsdagi tuzilmalardan amaliy masalalar uchun foydalanamiz. Har bir qism satr kamida bitta suffiksning prefiksi. Demak, suffikslarning leksikografik tartibini bilganimizda qism satrlarni to‘liq hosil qilmasdan ham ularni sanash va tartiblash imkoniyati bor. Eng uzun takror, eng uzun umumiy qism satr va namunaning uchrashlari ham bir xil prefiksli suffikslar blokida namoyon bo‘ladi. Darsdagi barcha intervallar nol asosli va o‘ng chegarasi kirmaydigan ko‘rinishda beriladi. Qism satr belgilarining ketma-ket joylashishi shart; qism ketma-ketlik masalalarida bu usulni bevosita ishlatib bo‘lmaydi.

## Turli qism satrlar soni

SA massivi leksikografik o‘sish tartibida, LCP massivi keyingi qo‘shni konvensiyasida bo‘lsin. r-o‘rindagi suffiks boshlanishi i=SA[r], uzunligi n−i. Uning har bir musbat uzunlikdagi prefiksi qism satr. Lekin avval ko‘rilgan suffikslarda uchragan prefikslarni takror sanamaslik kerak. `h=0` agar r=0, aks holda `h=LCP[r−1]`. Yangi prefikslar uzunligi h+1 dan n−i gacha; ularning soni `n−i−h`. Jami javob shu bloklarning yig‘indisi. Suffikslarning uzunliklari 1 dan n gacha bo‘lgani uchun formula soddalashadi: `n(n+1)/2 − sum(LCP)`.

<details><summary>Yangi prefikslar formulasining to‘liq isboti</summary>

r>0 bo‘lsin. Bevosita oldingi suffiks bilan h uzunlikda umumiy prefiks mavjud. Demak joriy suffiksning birinchi h musbat uzunlikdagi prefiksi oldin uchragan. Endi uzunligi h dan katta p prefiks oldingi biror q<r suffiksda mavjud deb faraz qilaylik. Saralangan satrlar interval lemmasi bo‘yicha q va r orasidagi har bir suffiks ham p bilan boshlanishi kerak. Xususan r−1 suffiks p bilan boshlanadi. Bu uning joriy suffiks bilan umumiy prefiksi h dan katta degani, h ning ta’rifiga zid. Shuning uchun h dan katta barcha prefikslar yangi. Joriy suffiks ichidagi turli uzunliklar turli satr beradi. Har bo‘sh bo‘lmagan qism satr kamida bitta suffiksning prefiksi bo‘lgani uchun birinchi uchragan blokda hisoblanadi. Hech biri qolib ketmaydi va hech biri ikki marta sanalmaydi.

Birinchi suffiks uchun avvalgi suffiks mavjud emas, h nol. Bo‘sh satr uchun hech qanday blok yo‘q va yig‘indi nol. Bu formula butun sonlarga asoslangan, hash kolliziyasi yo‘q. SA qurilgach, LCP ni Kasai yordamida O(n) vaqtda, yig‘indini yana O(n) vaqtda topish mumkin. Agar SA taqqoslashli ikkilantirish orqali qurilsa umumiy O(n log² n), radix variantida O(n log n). Yordamchi xotira O(n).

</details>

## Birinchi qo‘lda misol: banana

| r | i | suffiks | oldingi bilan h | yangi prefikslar | soni |
|---|---|---|---|---|---|
| 0 | 5 | a | 0 | a | 1 |
| 1 | 3 | ana | 1 | an, ana | 2 |
| 2 | 1 | anana | 3 | anan, anana | 2 |
| 3 | 0 | banana | 0 | b, ba, ban, bana, banan, banana | 6 |
| 4 | 4 | na | 0 | n, na | 2 |
| 5 | 2 | nana | 2 | nan, nana | 2 |

Jami 15. Barcha interval soni 6·7/2=21. Qo‘shni LCP yig‘indisi 1+3+0+0+2=6. Ayirma 15 bo‘lib, jadval natijasi bilan teng. Muhim jihati shuki, kodda yangi prefikslar ro‘yxatini yaratmaymiz: har qator uchun faqat h va uzunlik ayirmasini hisoblaymiz. Masalan bir xil harflardan tashkil topgan `aaaaa` da 15 interval mavjud bo‘lsa ham atigi beshta turli bo‘lak bor. Har yangi suffiks avvalgisidan bitta uzun bo‘ladi va h eski suffiks uzunligiga teng, shuning uchun har blok hissasi bir.

## Leksikografik k-chi turli qism satr

Yuqoridagi bloklar faqat sanash uchun emas, tartiblash uchun ham yaroqli. Har blok ichidagi prefikslar uzunligi bo‘yicha o‘sadi, qisqa prefiks uzunidan oldin keladi. Turli bloklar orasida ham leksikografik tartib saqlanadi. Masalan r<q bo‘lsin. r blokidagi x prefiks va q blokidagi y yangi prefiksni solishtiramiz. Agar y x dan kichik bo‘lsa, u SA[q] ning prefiksi bo‘lgani sabab SA[q] < SA[r] bo‘lishi yoki y SA[r] ning ham prefiksi bo‘lishi kerak. Birinchisi saralashga zid; ikkinchisi y yangi ekaniga zid. Aniqroq aytganda, x va y birinchi farqli belgida farqlansa, bu ikki suffiksning ham birinchi farqli belgisi bo‘ladi. Agar y x ning xos prefiksi bo‘lsa, u oldingi suffiksda uchraydi. Qolgan holat x y ning prefiksi, bunda x kichik. Shunday qilib bloklar kerakli tartibda.

k bir asosli tartib raqami. Blok hajmi b bo‘lsa va k>b bo‘lsa, butun blokni tashlab k dan b ni ayiramiz. Aks holda joriy suffiksning h+k uzunlikdagi prefiksi javob. Barcha bloklar tugab qolsa k mavjud emas. Java da k `long` bo‘lishi kerak, chunki maksimal turli bo‘laklar soni n(n+1)/2. Natija uzunligi n dan oshmaydi, shuning uchun faqat k blok ichiga tushganidan keyin int ga o‘girish xavfsiz.

```text
for r = 0 .. n-1:
    i = SA[r]
    h = LCP[r-1] agar r>0, aks holda 0
    b = n-i-h
    if k <= b: return s[i:i+h+k]
    k -= b
return NONE
```

## Ikkinchi qo‘lda misol: k=8

`banana` ning sakkizinchi bo‘lagini topamiz. Dastlab k sakkiz. Birinchi uchta blok jami beshta bo‘lakni qamraydi.

| suffiks | h | b | kiruvchi k | amal |
|---|---|---|---|---|
| a | 0 | 1 | 8 | tashla, k=7 |
| ana | 1 | 2 | 7 | tashla, k=5 |
| anana | 3 | 2 | 5 | tashla, k=3 |
| banana | 0 | 6 | 3 | uzunlik 3, ban |

Natija `ban`. k=5 bo‘lsa `anana`, k=15 bo‘lsa `nana`, k=16 bo‘lsa NONE. Ushbu chegaralar testlarda xato indeksni tez aniqlashga yordam beradi. Agar juda ko‘p k so‘rovlari bo‘lsa, bloklarning prefiks yig‘indisini saqlash va kerakli blokni binary search bilan topish mumkin. Har so‘rov O(log n) vaqt oladi, javob belgilarini chiqarish esa alohida O(|javob|). Bitta so‘rov uchun chiziqli yurish yetarli, chunki SA qurilishi baribir qimmatroq.

## Eng uzun takrorlanadigan qism satr

Bir xil bo‘lak kamida ikki joyda uchrasa, ikkita suffiks shu bo‘lak bilan boshlanadi. Interval lemmasi ularning orasidagi qo‘shni LCP lardan hech bo‘lmasa bittasi shu uzunlikka yetishini ko‘rsatadi. Aksincha har bir qo‘shni LCP haqiqiy ikki uchrashni ifodalaydi. Shuning uchun javob `max(LCP)`. `banana` uchun maksimal qiymat uch, `ana` ikki joyda uchraydi. Uchrashlarning ustma-ust tushishi ruxsat etilgan. Masala ustma-ust tushmasin desa, faqat LCP maksimumi yetarli emas: boshlanish indekslarining masofasi kamida bo‘lak uzunligicha bo‘lishi ham talab qilinadi. Masalan `aaaaa` da eng uzun takror to‘rt, lekin ustma-ust tushmaydigan eng uzun takror ikki.

Kamida k marta uchraydigan bo‘lak kerak bo‘lsa, k ta ketma-ket suffiks oynasidagi k−1 ta LCP minimumini topamiz. Barcha oynalar orasidagi maksimal minimum javob. Buni monoton deque orqali O(n) vaqtda bajarish mumkin. k=1 uchun butun satr javob, k>n uchun bo‘sh javob yoki masala belgilagan maxsus qiymat. Agar ustma-ust tushmaslik kabi qo‘shimcha shartlar bo‘lsa, suffiks boshlanishlarini ham kuzatish zarur. Masalan k=2 da L uzunlikka mos LCP blokidagi eng katta va eng kichik boshlanish farqini tekshirib, L bo‘yicha ikkilik qidirish mumkin.

## Ikki satrning eng uzun umumiy qism satri

s va t ni bitta noyob ajratgich bilan birlashtiring: `u=s+'#'+t`. Ajratgich ikkala satrda ham uchramasligi kerak. SA va LCP ni u uchun hisoblaymiz. Har suffiks boshlanishi qaysi asl satrga tegishli ekanini belgilaymiz; ajratgichdan boshlangan suffiks alohida turga ega. Turli rangli qo‘shni suffikslar orasidagi maksimal LCP ikkala satrda uchraydigan eng uzun qism satr uzunligi. `s=ababa`, `t=babac` bo‘lsa javob `baba`, uzunligi to‘rt. Agar s yoki t bo‘sh bo‘lsa javob nol. Ajratgich noyob bo‘lgani uchun ikki turli manbali suffiksning umumiy prefiksi uning ustidan o‘ta olmaydi.

<details><summary>Ikki manbali qo‘shnilar isboti</summary>

Ikkala satrda uchraydigan x bo‘lakning ikki suffiksi orasida saralangan tartib bo‘yicha butun interval x bilan boshlanadi. x bo‘sh bo‘lmasa ajratgichdan boshlangan suffiks bu intervalda bo‘lmaydi. Intervalda kamida bitta s manbali va kamida bitta t manbali suffiks bor; demak interval ichida rang almashadigan qo‘shni juft mavjud. Ularning umumiy prefiksi kamida |x|. Shuning uchun turli rangli juftlar orasidagi maksimum optimal uzunlikdan kichik emas. Har bunday juftning umumiy prefiksi ikkala asl satrda ham uchraydi, shuning uchun maksimum optimal uzunlikdan katta emas. Tenglik isbotlandi. Qism satrning o‘zini tiklash uchun maksimal juftdagi boshlanish va LCP uzunligini saqlaymiz.

</details>

Ko‘p satrlar uchun har biriga alohida noyob ajratgich va rang berish mumkin. Barcha ranglar mavjud bo‘lgan eng kichik oynalarni siljuvchi oyna bilan kuzatish, LCP minimumini deque orqali olish kengaytmasi bor. Har rangdan bittadan suffiksning mavjudligi barcha asl satrlarda umumiy prefiks borligini anglatadi. Ajratgichlar tartibi natija uchun yagona bo‘lishi muhim, albatta kichik harflardan tashqari qiymatlarga ehtiyoj tug‘iladi. Suffiks avtomat ham ikki satr masalasida chiziqli alternativ: birinchisidan SAM qurib, ikkinchisini o‘tkazamiz. SA yondashuvi esa leksikografik tartib va bir nechta boshqa so‘rovlar ham kerak bo‘lganda foydali.

## Namuna qidirish va chegara formulasi

Suffiks massivda namuna bilan boshlanuvchi barcha suffikslar bitta intervalda yotadi. Binary search uchun taqqoslash funksiyasi suffiksni namuna uzunligigacha ko‘radi. Agar namuna butunlay mos tushsa, taqqoslash nol; suffiks oldin tugasa, kichik; farqli belgida tartib aniqlanadi. Birinchi chegarada cmp>=0 bo‘ladigan, ikkinchisida cmp>0 bo‘ladigan eng kichik o‘rin topiladi. Ayirma uchrashlar soni. Har taqqoslash m gacha, ikkita qidiruv jami O(m log n). Uchrash indekslarini asl tartibda chiqarish talab qilinsa, olingan SA indekslarini yana saralash kerak; leksikografik tartib matndagi tartibga teng emas.

## Tuzoqlar va olimpiada patternlari

- **TUZOQ:** Java da n(n+1) ko‘paytmasi int da bajarilmasin; `1L*n*(n+1)/2` yozing.
- **TUZOQ:** yangi blok uzunligi uchun keyingi emas, oldingi suffiks bilan LCP ishlating.
- **TUZOQ:** k bir asosli, substring o‘ng chegarasi esa kirmaydi; h+k uzunlikni saqlang.
- **TUZOQ:** eng uzun takrorda ustma-ust kelish shartini alohida o‘qing.
- **TUZOQ:** umumiy qism satr va umumiy qism ketma-ketlikni adashtirmang.

“Turli bo‘laklar soni”, “k-chi leksikografik bo‘lak”, “kamida k marta takrorlangan bo‘lak”, “bir necha matndagi umumiy bo‘lak” kabi shartlar SA va LCP uchun tabiiy pattern. Bitta satrda noyob bo‘laklar soniga SAM ham ishlaydi; leksikografik so‘rovlar uchun SAM DAG DP bilan ham yechish mumkin. Har ikki usulni bilish foydali, ammo kod uzunligi, xotira va masalaning qo‘shimcha talablariga qarab tanlang.

## Mustaqil mashq

`abab` uchun barcha turli bo‘laklarni qo‘lda yozib, SA bloklaridan olingan tartib bilan solishtiring. `abc` uchun takror uzunligi nol ekanini tekshiring. `aaaa` uchun har bir k ni sinang. Kichik tasodifiy satrlarda mustaqil etalon barcha `s[i:j]` bo‘laklaridan set hosil qilib, sort orqali k-chi bo‘lakni topishi mumkin. Katta sinovda esa aynan takroriy satrlar va kam takrorlanadigan satrlar farqli blok hajmlarini yuzaga chiqaradi. Laboratoriyada k ni o‘zgartirib, bloklar jami va k-chi natija qanday o‘zgarishini kuzating. Eng muhimi, bo‘laklarning o‘zini yaratmasdan, ularning sonidan foydalanib sakrash g‘oyasini boshqa olimpiada masalalariga ko‘chira olishdir.
