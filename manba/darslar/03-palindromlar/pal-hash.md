# Hash bilan palindrom so‘rovlari

## Intuitiv g‘oya: ikki yo‘nalishdagi imzo

Uzun matn ichidagi turli intervallar palindrom ekanini ko‘p marta tekshirish talab qilinsa, har safar butun intervalni teskari o‘qish juda qimmatga tushadi. Polinomial hash (polynomial rolling hash) satrni qisqa sonli imzo bilan ifodalaydi. Bir xil belgilar bir xil tartibda kelsa, ularning imzolari ham teng. Palindrom uchun aynan shu xususiyat kerak: asl interval va uning teskari tartibdagi yozilishi bir xil bo‘lishi lozim. Tasavvur qiling, kutubxonadagi har bir lenta uchun chapdan o‘ngga va o‘ngdan chapga o‘qiladigan ikkita kod yozilgan. Ikkala kod farq qilsa, lenta simmetrik emas. Kodlar teng bo‘lsa esa simmetriya ehtimoli yuqori, lekin kodlar qisqa bo‘lgani uchun turli lentalar ham bir xil kod olishi mumkin. Shu sabab hashni matematik aniq tenglik bilan chalkashtirmaymiz.

Statik satrda Manacher orqali palindrom so‘rovlarini aniq va tez bajarish mumkin. Shunday ekan, nega hashni o‘rganamiz? Chunki hash umumiyroq vosita: ikki turli intervalni taqqoslash, ikkita satr o‘rtasida LCP topish, dinamik satrlarni yangilash va bir xil tuzilma yordamida turli so‘rovlarni bajarishga mos. Masala bir vaqtning o‘zida belgilarni almashtirish va palindrom tekshirishni so‘rasa, oldindan hisoblangan Manacher radiuslari yaroqsiz bo‘lib qolishi mumkin. Hashni segment daraxtda saqlash esa har yangilanish va interval so‘rovini logarifmik vaqtda bajarish imkonini beradi. Bu dars avval statik versiyani mustahkamlaydi, keyin dinamik kengaytmaning formulasini ko‘rsatadi.

## Ta’riflar va prefiks formulalari

Noldan indekslangan `s` satrining uzunligi `n`. `t=reverse(s)` deb olamiz. Har bir belgiga musbat kod `code(c)` beramiz. Asos `B`, modul `M` bo‘lsin. Uzunligi `k` bo‘lgan satr hashini chapdan o‘ngga hisoblaymiz: navbatdagi harf kelganda oldingi qiymatni `B` ga ko‘paytirib yangi kodni qo‘shamiz va modul bo‘yicha kamaytiramiz. Prefikslar uchun `H[0]=0`, `H[i+1]=(H[i]*B+code(s[i])) mod M`. Darajalar massivi `P[0]=1`, `P[i+1]=P[i]*B mod M`. Teskari satr uchun `G` xuddi shu usulda tuziladi. Asos, modul va kodlash har ikkala yo‘nalishda bir xil bo‘lishi kerak.

Yarim ochiq `[l,r)` interval hashini olish uchun `H[r]-H[l]*P[r-l]` ni modul bo‘yicha normallashtiramiz. Prefiksning boshlang‘ich qismi tegishli darajaga siljitilib ayiriladi. Natijada intervalning o‘ziga tegishli koeffitsiyentlar qoladi, ya’ni qiymat uning satrdagi joylashuviga bog‘liq emas. Teskari satrda shu bo‘lakning teskari yozilishi `[n-r,n-l)` intervalida joylashadi. Nega? Asl indeks `j` teskari satrda `n-1-j` indeksga o‘tadi. Asl intervalning oxirgi belgisi `r-1` yangi boshlanish `n-r` ga, asl birinchi belgisi `l` esa yangi oxirgi indeks `n-1-l` ga aylanadi. Yopiq oxirga bir qo‘shsak, yarim ochiq o‘ng chegara `n-l` hosil bo‘ladi. Ikkala interval uzunligi bir xil.

## Psevdokod va murakkablik

```text
H, P = build(s)
G, _ = build(reverse(s))
get(A,l,r):
    return (A[r] - A[l]*P[r-l]) mod M
pal(l,r):
    return get(H,l,r) == get(G,n-r,n-l)
```

Bir modul bilan tayyorgarlik chiziqli vaqt va xotira talab qiladi. Har bir so‘rov doimiy vaqtda ikkita interval hashini hisoblaydi. Ikki modul ishlatilsa, formulalar har modul uchun alohida bajariladi. Asimptotik murakkablik o‘zgarmaydi: `O(n+q)` vaqt va `O(n)` yordamchi xotira. Java da qoldiq olish amali manfiy son uchun manfiy natija berishi mumkin; ayirishdan keyin modul qo‘shib normal ko‘rinishga keltirish kerak. Dasturlarda bir milliard atrofidagi modullar tanlanganligi sababli ikkita qoldiqning ko‘paytmasi `long` chegarasiga sig‘adi. Asos va modulni katta qiymatlarga almashtirsangiz, avvalgi Mersenne hash darsidagi modular ko‘paytirish usuliga qaytish zarur. Python da katta butun sonlar avtomatik ishlaydi, ammo ularning amallari ham mutlaqo bepul emas.

## Matematik isbot va ehtimoliy kafolat

<details><summary>Interval formulasining isboti va kolliziya chegarasi</summary>

Prefiks hash ta’rifini yoyib yozsak, `H[r]` birinchi `r` belgi kodlarining kamayuvchi darajalar bilan og‘irlashtirilgan yig‘indisidir. `H[l]` uchun darajalar `l-1` dan nolgacha. Uni `B^(r-l)` ga ko‘paytirganda birinchi `l` belgining darajalari aynan `H[r]` dagi darajalarga tenglashadi. Ayirish shu hadlarni bekor qiladi, qolgan hadlar `s[l:r]` ning hashini beradi. Modul bo‘yicha ko‘paytirish va ayirish kongruentlikni saqlaydi, shuning uchun hisobni har qadamda kamaytirish yakuniy natijani o‘zgartirmaydi.

Teskari indeks formulasi har bir belgi uchun to‘g‘ri bo‘lgani sabab `[n-r,n-l)` aynan asl intervalning teskari yozilishi. Agar interval palindrom bo‘lsa, ikki yozilish teng va barcha hadlar bir xil, hashlar ham teng. Agar hashlar farqli bo‘lsa, yozilishlar teng bo‘la olmaydi. Ammo teskari implikatsiya kafolatlanmaydi: turli polinomlar modul bo‘yicha bir xil qoldiq olishi mumkin. Bunga kolliziya (collision) deyiladi. Tub modulda kodlari farqli ikki teng uzunlikdagi satr uchun hashlar farqi nol bo‘lmagan polinom bo‘ladi, uning darajasi uzunlikdan kichik. Maydon ustidagi nol bo‘lmagan polinomning ildizlari soni darajadan oshmaydi. Agar asos tub modul maydonidan bir xil ehtimolda tasodifiy tanlansa, kolliziya ehtimoli ildizlar sonining tanlovlar soniga nisbatidan oshmaydi. Ikki mustaqil tasodifiy asos va modul ishlatilsa tegishli ehtimollar ko‘paytmasi bilan baholash mumkin. Biroq dasturlardagi qat’iy asoslar uchun bu tasodifiy kafolatni da’vo qilmaymiz; raqib maxsus test tuzishi mumkin. Aniq javob talab etilganda Manacher yoki hashdan keyingi haqiqiy belgi tekshiruvini tanlash kerak.

</details>

## Hash bilan eng uzun palindrom: ikkilik qidiruv

Har bir toq yoki juft markaz atrofida maksimal radiusni topish mumkin. Haqiqiy palindrom predikati radius bo‘yicha monoton: agar radius `k` palindrom bo‘lsa, undan kichik radiuslarning barchasi ham palindrom. Agar bir radiusda nomoslik uchrasa, kattaroq radius uni o‘z ichiga oladi va palindrom bo‘la olmaydi. Shu sabab binary search yordamida eng katta haqiqiy radius topiladi. Markaz `c` ikki baravar indeks bo‘lsin, `l=c//2`, `r=(c+1)//2`. Radius `k>=1` uchun interval `[l-k+1,r+k)`. Maksimal mumkin bo‘lgan radius `min(l+1,n-r)`. Nol radiusni shartli ravishda yaroqli deb belgilab, maksimal chegaradan bir katta qiymatni yaroqsiz sentinel qilamiz. `lo` va `hi` orasida masofa bir bo‘lguncha o‘rta qiymatni tekshiramiz.

Hash tekshiruvining o‘zi kolliziya sabab monotonlikni buzishi mumkin, shuning uchun ikkinchi dastur ehtimoliy algoritm. Kolliziya bo‘lmasa binary search aniq maksimal radiusni topadi. Har bir markaz uchun logarifmik so‘rov, barcha markazlar uchun `O(n log n)` vaqt ketadi. Eng uzun interval indeks va uzunlik orqali saqlanadi. Tenglikda eng chapdagi bo‘lak tanlanadi. Statik eng uzun palindrom uchun Manacher chiziqli va aniq bo‘lgani sabab ko‘pincha yaxshiroq; hash versiyasini o‘rganishning qiymati umumiy monoton predikat bilan ishlash va dinamik tuzilmalarga o‘tishdir.

## Dinamik satrlar uchun kengaytma

Segment daraxt (segment tree) tugunida bo‘lak uzunligi, oldinga hash `F` va orqaga hash `R` saqlanadi. Chap farzand `A`, o‘ng farzand `B` bo‘lsa, birlashtirilgan bo‘lakning oldinga hashi `F_A*P[len_B]+F_B`, orqaga hashi `R_B*P[len_A]+R_A` bo‘ladi. Ikkalasi modul bo‘yicha kamaytiriladi. Bo‘sh tugun uzunligi nol, ikkala hash nol. Birlashtirish tartibi muhim: bu amal assotsiativ, ammo kommutativ emas, ya’ni farzandlarni almashtirib bo‘lmaydi. Barg bitta belgi uchun ikkala yo‘nalishda bir xil kod saqlaydi. Bitta belgi yangilanganda ildizgacha bo‘lgan tugunlar qayta hisoblanadi. Interval so‘rovida bo‘laklar asl tartibda birlashtiriladi. Olingan oldinga va orqaga hashlar teng bo‘lsa ehtimoliy palindrom. Tayyorgarlik chiziqli, yangilanish va so‘rov logarifmik, xotira chiziqli bo‘ladi. Bu g‘oya sakkizinchi modulda batafsil davom ettiriladi.

## Tuzoqlar va olimpiada patternlari

- Teskari intervalni `[n-l,n-r)` deb yozmang: chegaralar almashadi, to‘g‘ri tartib `[n-r,n-l)`.
- Uzunligi turlicha bo‘laklarning hashlarini yolg‘iz taqqoslamang; ayniqsa umumiy substring tengligi masalalarida uzunlik ham tekshiriladi.
- Java da ayirishdan keyin qoldiqni normallashtiring va ko‘paytirishni `long` da bajaring.
- Hash tengligini mutlaq isbot deb qabul qilmang. Kichik modulda kolliziyani ataylab yarating va laboratoriyada kuzating.
- Segment daraxt so‘rovlarida chap va o‘ng yig‘uvchilarni tartib bilan birlashtiring; teskari tartib hash qiymatini o‘zgartiradi.

Ko‘p statik palindrom so‘rovlari kelganda Manacher va ikki hashni taqqoslab tanlang. Palindrom bilan birga umumiy qism satr tengligi yoki LCP so‘ralsa, hash yagona umumiy vosita sifatida qulay. Harf yangilanishlari bor bo‘lsa segment daraxtdagi ikki yo‘nalishli hashni tanlang. Radius bo‘yicha eng katta yaroqli interval izlanganda monoton predikatni avval isbotlab, keyin ikkilik qidiruv qo‘llang. Kichik modulli testlarda, masalan asos uch va modul ikki bo‘lsa, `ab` bilan `ba` bir xil hashga ega, lekin `ab` palindrom emas. Laboratoriya aynan shunday misollarni aniqlash uchun imzo bilan haqiqiy belgi tengligini alohida ko‘rsatadi. Katta modulda sinovlardan o‘tish kolliziya imkonsizligini isbotlamaydi.

## Qadamma-qadam ishlangan misollar

### Misol 1: Haqiqiy palindromning imzolari

Kirish satri: `abacaba`. Interval [1,6), asos 3, modul 101. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| Prefiks | H(s) | H(reverse) | B daraja | Izoh |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 3 | Prefiks 1: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 2 | 5 | 5 | 9 | Prefiks 2: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 3 | 16 | 16 | 27 | Prefiks 3: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 4 | 51 | 51 | 81 | Prefiks 4: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 5 | 53 | 53 | 41 | Prefiks 5: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 6 | 60 | 60 | 22 | Prefiks 6: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 7 | 80 | 80 | 66 | Prefiks 7: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| So‘rov | 19 | 19 | 41 | Teskari interval [1,6). Hash va belgilar teng. |

**Natija:** YES. Asl satrning birinchi indeksidan oltinchi chegaragacha bacab olinadi. Uzunlik besh. Teskari satrda boshlanish yettidan oltini ayirganda bir, tugash yettidan birni ayirganda olti bo‘ladi. Harflar qiymati b=2, a=1, c=3, a=1, b=2. Og‘irliklangan yig‘indi 2×81+1×27+3×9+1×3+2=221; modul 101 bo‘yicha 19. Ikkala yo‘nalish bir xil yozilgani uchun ikkala hash ham 19. Bo‘lakni prefiks jadvalidan ayirib hisoblasak ham aynan shu qiymat kelib chiqadi. Bu misolda hash tengligi haqiqiy tenglik bilan mos.

### Misol 2: Kichik moduldagi kolliziya

Kirish satri: `abacbbabba`. Interval [0,2), asos 3, modul 2. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| Prefiks | H(s) | H(reverse) | B daraja | Izoh |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | Prefiks 1: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 2 | 1 | 1 | 1 | Prefiks 2: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 3 | 0 | 1 | 1 | Prefiks 3: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 4 | 1 | 0 | 1 | Prefiks 4: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 5 | 1 | 0 | 1 | Prefiks 5: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 6 | 1 | 0 | 1 | Prefiks 6: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 7 | 0 | 1 | 1 | Prefiks 7: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 8 | 0 | 0 | 1 | Prefiks 8: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 9 | 0 | 0 | 1 | Prefiks 9: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| 10 | 1 | 1 | 1 | Prefiks 10: avvalgi hashni asosga ko‘paytirib, yangi belgi qiymatini qo‘shamiz. |
| So‘rov | 1 | 1 | 1 | Teskari interval [8,10). Hash teng, belgilar farqli — kolliziya! |

**Natija:** NO. Asl interval ab, uning teskari yozilishi ba. Satr uzunligi o‘n, demak teskari interval [8,10). a kodi bir, b kodi ikki, asos uch bo‘lganda ab imzosi besh, ba imzosi yetti. Ikkisini ikkiga bo‘lgandagi qoldiq bir. Shuning uchun bitta hashni tekshiradigan algoritm noto‘g‘ri ha deb javob berishi mumkin. Laboratoriya haqiqiy belgilarni ham tekshiradi va kolliziya haqida xabar beradi. Jadvaldagi modulni yuz birga almashtirib qayta hisoblasangiz, besh va yetti har xil qoldiq bo‘lishini ko‘rasiz. Bu kichik tajriba hashlarning mutlaq tenglik emasligini aniq namoyish qiladi.

## Sinovlar va algoritm tanlash mashqi

Ikki hash modulidan foydalanuvchi dastur uchun kichik satrlarning barcha intervallarini bevosita teskari o‘qib javoblar ro‘yxatini tuzing. Shu ro‘yxatni dastur natijasi bilan solishtiring. Bo‘sh interval, butun satr, satrning birinchi va oxirgi belgisi, juft uzunlik, toq uzunlik va ko‘p takrorli satrlar alohida sinovga kirishi kerak. Radius qidiruvi uchun barcha palindromik intervallarni topib, maksimal uzunlik hamda tenglikda chapdagi boshlanish indeksini tekshiring. Ataylab kichik modul tanlangan laboratoriya testini ham bajaring: hash teng, lekin asl satrlar farqli bo‘lgan holat aniqlanishi lozim. Hashning arifmetik formulasi to‘g‘ri ishlashi bilan barcha kirishda kolliziya bo‘lmasligi ikki boshqa talabdir. Birinchi talabni mustaqil polinom hisoblash bilan tekshirish mumkin, ikkinchisi esa cheklangan imzolar uchun umumiy kafolat emas. Statik satrning barcha interval so‘rovlari uchun ikkala dastur bilan birga Manacher yechimini ham sinab ko‘ring. Ushbu taqqoslash turli algoritmlarning javobi bir xil, ichki yondashuvi esa boshqa ekanini ko‘rsatadi.
