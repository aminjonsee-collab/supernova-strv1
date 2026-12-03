# Prefiks funksiya (Prefix Function)
## Intuitiv g‘oya
Satrni chapdan o‘ngga qurayotganingizda oxirida boshi bilan bir xil bo‘lgan bo‘lak mavjudligini kuzating. Masalan, `ababa` ning boshi `aba` va oxiri ham `aba`. Keyingi b qo‘shilsa, bu bo‘lak `abab` ga kengayishi mumkin. Agar boshqa harf kelsa, eski eng uzun mos bo‘lakni butunlay unutish shart emas: uning ichida qisqaroq mos chegara yashiringan bo‘lishi mumkin. Prefiks funksiyasi ana shu zanjirni oldindan hisoblab beradi. Uni to‘g‘ri tushunish KMP ni yodlangan shablondan isbotlangan yechimga aylantiradi.
## Qat’iy ta’riflar
Prefiks satrning boshidan boshlanadi, suffiks oxirida tugaydi. Xos prefiks (proper prefix) butun satrning o‘zi emas. Chegara (border) bir vaqtning o‘zida xos prefiks va suffiks bo‘lgan bo‘lak. Bo‘sh bo‘lak har qanday satr chegarasi hisoblanadi; dastur odatda faqat musbat uzunliklarni chiqaradi. π[i] qiymati s[0..i] prefiksining eng uzun xos chegarasi uzunligi, ya'ni 0≤π[i]≤i. Bir belgili satrda π[0]=0. Massiv indekslari va saqlangan uzunliklar turli tushunchalar: uzunlik j bo‘lsa, uning so‘nggi indeksi j−1.

Agar t uzunlikdagi chegara mavjud bo‘lsa, uning eng uzun xos chegarasi ham asl satr chegarasi. Chunki kichik bo‘lak t uzunlikdagi prefiksning boshida va t uzunlikdagi suffiksning oxirida bir xil. Shuning uchun chegara uzunliklarini π[n−1], π[π[n−1]−1] va hokazo zanjir bilan topamiz. Har bir qaytish musbat qiymatni qat'iy kamaytiradi. Bu zanjir ichma-ich joylashgan nomzodlarni kattadan kichikka beradi, tasodifiy uzunliklarni tekshirish emas.
## Psevdokod
```text
pi ← n ta nol
har i = 1 .. n−1 uchun:
    j ← pi[i−1]
    while j>0 va s[i]≠s[j]: j ← pi[j−1]
    agar s[i]=s[j]: j ← j+1
    pi[i] ← j
```
## To‘g‘rilik isboti
<details><summary>Chegaralar zanjiri va eng uzun nomzod isboti</summary>
Induksiya asosida i=0 da π to‘g‘ri. i>0 uchun j=π[i−1] oldingi prefiksning eng uzun xos chegarasi. Yangi prefiksda musbat uzunlik k chegara bo‘lsa, so‘nggi belgini olib tashlaganda k−1 uzunlikdagi bo‘lak oldingi prefiks chegarasi bo‘ladi. Shuning uchun k≤j+1. Kattaroq nomzod mavjud emas. s[i]=s[j] bo‘lsa, eski chegaraning ikki nusxasi bir xil yangi belgi bilan kengayadi va j+1 eng uzun javobdir.

Teng bo‘lmasa, j+1 imkonsiz. Oldingi prefiksning j dan qisqa har qanday chegarasi j uzunlikdagi chegaraning ham chegarasi: u ikki uchda bir xil joylashadi. Induksiya bo‘yicha π[j−1] aynan ularning eng kattasini beradi. Qaytishni takrorlash barcha mumkin bo‘lgan uzunliklarni kamayish tartibida ko‘rib chiqadi. Birinchi kengayadigan nomzod eng uzun bo‘ladi; nol uzunlikdan ham kengayish bo‘lmasa, javob nol. Shunday qilib π[i] to‘g‘ri, induksiya barcha i uchun ishlaydi.
</details>
## Murakkablik
Har tashqi iteratsiyada j ko‘pi bilan birga o‘sadi. Ichki while har ishga tushganda j kamida birga kamayadi. j hech qachon manfiy bo‘lmaydi, shuning uchun butun hisobda kamayishlar soni o‘sishlar sonidan ortiq emas. Bu amortizatsiyalangan tahlil (amortized analysis) bo‘lib, bitta i da bir necha qaytish bo‘lishiga qaramasdan O(n) vaqtni isbotlaydi. n ta qiymat saqlash O(n) xotira oladi. Agar oqimda faqat ayrim yakuniy qiymatlar kerak bo‘lsa ham, qaytishlar eski qiymatlarni talab qilishi mumkin; shuning uchun oddiy shablon butun massivni saqlaydi.

Sodda hisobda har i uchun barcha chegara uzunliklarini ko‘rib, har birini belgilar bo‘yicha tekshirish O(n³) gacha yetadi. Bu kichik testlar uchun aniq oracle, lekin yuz ming belgida yaramaydi. Prefiks algoritmi satrning faqat mavjud belgilarini indekslaydi; u hash kabi kolliziyaga ega emas. Katta alifboda ham harf tengligini doimiy vaqt deb olsak, murakkablik saqlanadi.
## Variantlar va qo‘llanishlar
Butun satrning barcha chegaralarini chiqarish uchun oxirgi π qiymatidan boshlaymiz. Masalan, `aaaaa` ning xos musbat chegaralari bir, ikki, uch, to‘rt; zanjir to‘rtdan birgacha yuradi. O‘sish tartibi talab qilinsa, yig‘ilgan ro‘yxatni teskari aylantirish yetarli; saralash shart emas. Satrning eng kichik davri n−π[n−1]; butun takroriy blok uchun bo‘linishni alohida tekshirish kerak.

Har bir prefiks necha marta uchrashini ham topish mumkin. Avval π qiymatlari bo‘yicha hisoblagich yig‘iladi; uzunliklar kamayish tartibida ularning hisoblari π[len−1] ga uzatiladi. Oxirida har prefiksning o‘zi uchun bittadan qo‘shiladi. G‘oya shuki, uzun chegara uchraganida uning qisqa chegaralari ham uchraydi. Bu daraxt bo‘ylab DP usuliga o‘xshaydi va keyinchalik avtomatlarda ham uchraydi. Yana bir kengaytma — namuna, noyob ajratgich va matnni birlashtirib π hisoblash; qiymat m ga teng bo‘lgan joyda namuna tugagan.
## Tuzoqlar
- π[i] belgining indeksi emas, uzunlik. Qaytishda π[j] emas, π[j−1] ishlatiladi.
- while o‘rniga bitta if ishlatish bir necha darajali chegarani tashlab yuboradi.
- π[0] bir emas, nol; butun satr xos chegara hisoblanmaydi.
- Bo‘sh satrda π[-1] yoki Java indeksiga murojaat qilishdan oldin n ni tekshiring.
- Ajratgichli qidiruvda ajratgich kirish alifbosidan tashqarida bo‘lishi zarur.
## Olimpiada patternlari
- Prefiks ham suffiks bo‘lgan uzunliklar so‘ralsa, π zanjiri tabiiy tanlov.
- Satr davri yoki takroriy blokni topishda n−π[n−1] ni ko‘rib chiqing.
- Uzun matnda bitta namuna izlashda prefiks massivi KMP uchun tayyorgarlik beradi.
- Har bir prefiksning uchrash soni so‘ralsa, chegara zanjirida hisoblarni yuqoriga uzating.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `ababababacabababa`.

| i | Prefiks | Eski j | Qaytishlar | π[i] |
| --- | --- | --- | --- | --- |
| 0 | a | 0 | — | 0 |
| 1 | ab | 0 | — | 0 |
| 2 | aba | 0 | — | 1 |
| 3 | abab | 1 | — | 2 |
| 4 | ababa | 2 | — | 3 |
| 5 | ababab | 3 | — | 4 |
| 6 | abababa | 4 | — | 5 |
| 7 | abababab | 5 | — | 6 |
| 8 | ababababa | 6 | — | 7 |
| 9 | ababababac | 7 | 7 → 5 → 3 → 1 → 0 | 0 |
| 10 | ababababaca | 0 | — | 1 |
| 11 | ababababacab | 1 | — | 2 |
| 12 | ababababacaba | 2 | — | 3 |
| 13 | ababababacabab | 3 | — | 4 |
| 14 | ababababacababa | 4 | — | 5 |
| 15 | ababababacababab | 5 | — | 6 |
| 16 | ababababacabababa | 6 | — | 7 |

### Qadamlarning izohi

1. Bitta belgidan iborat prefiksning o‘zidan qisqa musbat chegarasi yo‘q; shuning uchun birinchi qiymat nol. Bo‘sh chegara ruxsat etiladi, lekin javobga musbat chegara sifatida kirmaydi.
2. Avvalgi eng uzun chegara 0. Oldingi chegara darhol tekshiriladi. Nol chegaradan ham kengayish yo‘q, chunki b va a farqli. Natija 0; xos chegara bo‘sh bo‘ladi.
3. Avvalgi eng uzun chegara 0. Oldingi chegara darhol tekshiriladi. s[2]=s[0]=a, demak uzunlik bittaga o‘sadi. Natija 1; xos chegara a bo‘ladi.
4. Avvalgi eng uzun chegara 1. Oldingi chegara darhol tekshiriladi. s[3]=s[1]=b, demak uzunlik bittaga o‘sadi. Natija 2; xos chegara ab bo‘ladi.
5. Avvalgi eng uzun chegara 2. Oldingi chegara darhol tekshiriladi. s[4]=s[2]=a, demak uzunlik bittaga o‘sadi. Natija 3; xos chegara aba bo‘ladi.
6. Avvalgi eng uzun chegara 3. Oldingi chegara darhol tekshiriladi. s[5]=s[3]=b, demak uzunlik bittaga o‘sadi. Natija 4; xos chegara abab bo‘ladi.
7. Avvalgi eng uzun chegara 4. Oldingi chegara darhol tekshiriladi. s[6]=s[4]=a, demak uzunlik bittaga o‘sadi. Natija 5; xos chegara ababa bo‘ladi.
8. Avvalgi eng uzun chegara 5. Oldingi chegara darhol tekshiriladi. s[7]=s[5]=b, demak uzunlik bittaga o‘sadi. Natija 6; xos chegara ababab bo‘ladi.
9. Avvalgi eng uzun chegara 6. Oldingi chegara darhol tekshiriladi. s[8]=s[6]=a, demak uzunlik bittaga o‘sadi. Natija 7; xos chegara abababa bo‘ladi.
10. Avvalgi eng uzun chegara 7. Kengaya olmagan 7, 5, 3, 1 uzunliklarni chiqarib, 0 chegaraga tushamiz. Nol chegaradan ham kengayish yo‘q, chunki c va a farqli. Natija 0; xos chegara bo‘sh bo‘ladi.
11. Avvalgi eng uzun chegara 0. Oldingi chegara darhol tekshiriladi. s[10]=s[0]=a, demak uzunlik bittaga o‘sadi. Natija 1; xos chegara a bo‘ladi.
12. Avvalgi eng uzun chegara 1. Oldingi chegara darhol tekshiriladi. s[11]=s[1]=b, demak uzunlik bittaga o‘sadi. Natija 2; xos chegara ab bo‘ladi.
13. Avvalgi eng uzun chegara 2. Oldingi chegara darhol tekshiriladi. s[12]=s[2]=a, demak uzunlik bittaga o‘sadi. Natija 3; xos chegara aba bo‘ladi.
14. Avvalgi eng uzun chegara 3. Oldingi chegara darhol tekshiriladi. s[13]=s[3]=b, demak uzunlik bittaga o‘sadi. Natija 4; xos chegara abab bo‘ladi.
15. Avvalgi eng uzun chegara 4. Oldingi chegara darhol tekshiriladi. s[14]=s[4]=a, demak uzunlik bittaga o‘sadi. Natija 5; xos chegara ababa bo‘ladi.
16. Avvalgi eng uzun chegara 5. Oldingi chegara darhol tekshiriladi. s[15]=s[5]=b, demak uzunlik bittaga o‘sadi. Natija 6; xos chegara ababab bo‘ladi.
17. Avvalgi eng uzun chegara 6. Oldingi chegara darhol tekshiriladi. s[16]=s[6]=a, demak uzunlik bittaga o‘sadi. Natija 7; xos chegara abababa bo‘ladi.

**Yakuniy natija:** `[0, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `aaaaabaaaaacaaaaa`.

| i | Prefiks | Eski j | Qaytishlar | π[i] |
| --- | --- | --- | --- | --- |
| 0 | a | 0 | — | 0 |
| 1 | aa | 0 | — | 1 |
| 2 | aaa | 1 | — | 2 |
| 3 | aaaa | 2 | — | 3 |
| 4 | aaaaa | 3 | — | 4 |
| 5 | aaaaab | 4 | 4 → 3 → 2 → 1 → 0 | 0 |
| 6 | aaaaaba | 0 | — | 1 |
| 7 | aaaaabaa | 1 | — | 2 |
| 8 | aaaaabaaa | 2 | — | 3 |
| 9 | aaaaabaaaa | 3 | — | 4 |
| 10 | aaaaabaaaaa | 4 | — | 5 |
| 11 | aaaaabaaaaac | 5 | 5 → 4 → 3 → 2 → 1 → 0 | 0 |
| 12 | aaaaabaaaaaca | 0 | — | 1 |
| 13 | aaaaabaaaaacaa | 1 | — | 2 |
| 14 | aaaaabaaaaacaaa | 2 | — | 3 |
| 15 | aaaaabaaaaacaaaa | 3 | — | 4 |
| 16 | aaaaabaaaaacaaaaa | 4 | — | 5 |

### Qadamlarning izohi

1. Bitta belgidan iborat prefiksning o‘zidan qisqa musbat chegarasi yo‘q; shuning uchun birinchi qiymat nol. Bo‘sh chegara ruxsat etiladi, lekin javobga musbat chegara sifatida kirmaydi.
2. Avvalgi eng uzun chegara 0. Oldingi chegara darhol tekshiriladi. s[1]=s[0]=a, demak uzunlik bittaga o‘sadi. Natija 1; xos chegara a bo‘ladi.
3. Avvalgi eng uzun chegara 1. Oldingi chegara darhol tekshiriladi. s[2]=s[1]=a, demak uzunlik bittaga o‘sadi. Natija 2; xos chegara aa bo‘ladi.
4. Avvalgi eng uzun chegara 2. Oldingi chegara darhol tekshiriladi. s[3]=s[2]=a, demak uzunlik bittaga o‘sadi. Natija 3; xos chegara aaa bo‘ladi.
5. Avvalgi eng uzun chegara 3. Oldingi chegara darhol tekshiriladi. s[4]=s[3]=a, demak uzunlik bittaga o‘sadi. Natija 4; xos chegara aaaa bo‘ladi.
6. Avvalgi eng uzun chegara 4. Kengaya olmagan 4, 3, 2, 1 uzunliklarni chiqarib, 0 chegaraga tushamiz. Nol chegaradan ham kengayish yo‘q, chunki b va a farqli. Natija 0; xos chegara bo‘sh bo‘ladi.
7. Avvalgi eng uzun chegara 0. Oldingi chegara darhol tekshiriladi. s[6]=s[0]=a, demak uzunlik bittaga o‘sadi. Natija 1; xos chegara a bo‘ladi.
8. Avvalgi eng uzun chegara 1. Oldingi chegara darhol tekshiriladi. s[7]=s[1]=a, demak uzunlik bittaga o‘sadi. Natija 2; xos chegara aa bo‘ladi.
9. Avvalgi eng uzun chegara 2. Oldingi chegara darhol tekshiriladi. s[8]=s[2]=a, demak uzunlik bittaga o‘sadi. Natija 3; xos chegara aaa bo‘ladi.
10. Avvalgi eng uzun chegara 3. Oldingi chegara darhol tekshiriladi. s[9]=s[3]=a, demak uzunlik bittaga o‘sadi. Natija 4; xos chegara aaaa bo‘ladi.
11. Avvalgi eng uzun chegara 4. Oldingi chegara darhol tekshiriladi. s[10]=s[4]=a, demak uzunlik bittaga o‘sadi. Natija 5; xos chegara aaaaa bo‘ladi.
12. Avvalgi eng uzun chegara 5. Kengaya olmagan 5, 4, 3, 2, 1 uzunliklarni chiqarib, 0 chegaraga tushamiz. Nol chegaradan ham kengayish yo‘q, chunki c va a farqli. Natija 0; xos chegara bo‘sh bo‘ladi.
13. Avvalgi eng uzun chegara 0. Oldingi chegara darhol tekshiriladi. s[12]=s[0]=a, demak uzunlik bittaga o‘sadi. Natija 1; xos chegara a bo‘ladi.
14. Avvalgi eng uzun chegara 1. Oldingi chegara darhol tekshiriladi. s[13]=s[1]=a, demak uzunlik bittaga o‘sadi. Natija 2; xos chegara aa bo‘ladi.
15. Avvalgi eng uzun chegara 2. Oldingi chegara darhol tekshiriladi. s[14]=s[2]=a, demak uzunlik bittaga o‘sadi. Natija 3; xos chegara aaa bo‘ladi.
16. Avvalgi eng uzun chegara 3. Oldingi chegara darhol tekshiriladi. s[15]=s[3]=a, demak uzunlik bittaga o‘sadi. Natija 4; xos chegara aaaa bo‘ladi.
17. Avvalgi eng uzun chegara 4. Oldingi chegara darhol tekshiriladi. s[16]=s[4]=a, demak uzunlik bittaga o‘sadi. Natija 5; xos chegara aaaaa bo‘ladi.

**Yakuniy natija:** `[0, 1, 2, 3, 4, 0, 1, 2, 3, 4, 5, 0, 1, 2, 3, 4, 5]`.


## Misol 3: qo‘lda hisoblash

Matn yoki satr: `abcababcabcababc`.

| i | Prefiks | Eski j | Qaytishlar | π[i] |
| --- | --- | --- | --- | --- |
| 0 | a | 0 | — | 0 |
| 1 | ab | 0 | — | 0 |
| 2 | abc | 0 | — | 0 |
| 3 | abca | 0 | — | 1 |
| 4 | abcab | 1 | — | 2 |
| 5 | abcaba | 2 | 2 → 0 | 1 |
| 6 | abcabab | 1 | — | 2 |
| 7 | abcababc | 2 | — | 3 |
| 8 | abcababca | 3 | — | 4 |
| 9 | abcababcab | 4 | — | 5 |
| 10 | abcababcabc | 5 | 5 → 2 | 3 |
| 11 | abcababcabca | 3 | — | 4 |
| 12 | abcababcabcab | 4 | — | 5 |
| 13 | abcababcabcaba | 5 | — | 6 |
| 14 | abcababcabcabab | 6 | — | 7 |
| 15 | abcababcabcababc | 7 | — | 8 |

### Qadamlarning izohi

1. Bitta belgidan iborat prefiksning o‘zidan qisqa musbat chegarasi yo‘q; shuning uchun birinchi qiymat nol. Bo‘sh chegara ruxsat etiladi, lekin javobga musbat chegara sifatida kirmaydi.
2. Avvalgi eng uzun chegara 0. Oldingi chegara darhol tekshiriladi. Nol chegaradan ham kengayish yo‘q, chunki b va a farqli. Natija 0; xos chegara bo‘sh bo‘ladi.
3. Avvalgi eng uzun chegara 0. Oldingi chegara darhol tekshiriladi. Nol chegaradan ham kengayish yo‘q, chunki c va a farqli. Natija 0; xos chegara bo‘sh bo‘ladi.
4. Avvalgi eng uzun chegara 0. Oldingi chegara darhol tekshiriladi. s[3]=s[0]=a, demak uzunlik bittaga o‘sadi. Natija 1; xos chegara a bo‘ladi.
5. Avvalgi eng uzun chegara 1. Oldingi chegara darhol tekshiriladi. s[4]=s[1]=b, demak uzunlik bittaga o‘sadi. Natija 2; xos chegara ab bo‘ladi.
6. Avvalgi eng uzun chegara 2. Kengaya olmagan 2 uzunliklarni chiqarib, 0 chegaraga tushamiz. s[5]=s[0]=a, demak uzunlik bittaga o‘sadi. Natija 1; xos chegara a bo‘ladi.
7. Avvalgi eng uzun chegara 1. Oldingi chegara darhol tekshiriladi. s[6]=s[1]=b, demak uzunlik bittaga o‘sadi. Natija 2; xos chegara ab bo‘ladi.
8. Avvalgi eng uzun chegara 2. Oldingi chegara darhol tekshiriladi. s[7]=s[2]=c, demak uzunlik bittaga o‘sadi. Natija 3; xos chegara abc bo‘ladi.
9. Avvalgi eng uzun chegara 3. Oldingi chegara darhol tekshiriladi. s[8]=s[3]=a, demak uzunlik bittaga o‘sadi. Natija 4; xos chegara abca bo‘ladi.
10. Avvalgi eng uzun chegara 4. Oldingi chegara darhol tekshiriladi. s[9]=s[4]=b, demak uzunlik bittaga o‘sadi. Natija 5; xos chegara abcab bo‘ladi.
11. Avvalgi eng uzun chegara 5. Kengaya olmagan 5 uzunliklarni chiqarib, 2 chegaraga tushamiz. s[10]=s[2]=c, demak uzunlik bittaga o‘sadi. Natija 3; xos chegara abc bo‘ladi.
12. Avvalgi eng uzun chegara 3. Oldingi chegara darhol tekshiriladi. s[11]=s[3]=a, demak uzunlik bittaga o‘sadi. Natija 4; xos chegara abca bo‘ladi.
13. Avvalgi eng uzun chegara 4. Oldingi chegara darhol tekshiriladi. s[12]=s[4]=b, demak uzunlik bittaga o‘sadi. Natija 5; xos chegara abcab bo‘ladi.
14. Avvalgi eng uzun chegara 5. Oldingi chegara darhol tekshiriladi. s[13]=s[5]=a, demak uzunlik bittaga o‘sadi. Natija 6; xos chegara abcaba bo‘ladi.
15. Avvalgi eng uzun chegara 6. Oldingi chegara darhol tekshiriladi. s[14]=s[6]=b, demak uzunlik bittaga o‘sadi. Natija 7; xos chegara abcabab bo‘ladi.
16. Avvalgi eng uzun chegara 7. Oldingi chegara darhol tekshiriladi. s[15]=s[7]=c, demak uzunlik bittaga o‘sadi. Natija 8; xos chegara abcababc bo‘ladi.

**Yakuniy natija:** `[0, 0, 0, 1, 2, 1, 2, 3, 4, 5, 3, 4, 5, 6, 7, 8]`.
