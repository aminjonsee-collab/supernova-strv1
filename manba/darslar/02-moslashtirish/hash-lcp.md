# Hash va ikkilik qidiruv bilan LCP
## Intuitiv g‘oya va ta’rif
Ikki uzun suffiksni taqqoslashda birinchi farqli belgini topish kerak. Boshidagi minglab harflar teng bo‘lsa, ularni alohida ko‘rish qimmat. Oldindan hash qurilganda, ma'lum uzunlikdagi prefikslar tengmi degan savolni tez beramiz. Teng bo‘lsa uzunroq nomzodni, farqli bo‘lsa qisqaroqni tanlaymiz. Ikkilik qidiruv (binary search) ana shu monoton shartdan foydalanadi. LCP (longest common prefix) ikki satrning eng uzun umumiy prefiksi uzunligi. U ikkala satrdan qisqasining uzunligidan oshmaydi. Agar satrlardan biri ikkinchisining prefiksi bo‘lsa, LCP aynan qisqaroq uzunlikka teng.

s dagi i va j suffikslar uchun yuqori uzunlik n−max(i,j). [l,r) va [x,y) intervallarni taqqoslashda esa min(r−l,y−x). E(k) aniq tenglik predikati: ikkala bo‘lakning dastlabki k belgisi teng. E(0) doimo rost. E(k) rost bo‘lsa, undan kichik barcha uzunlik rost; E(k) yolg‘on bo‘lsa, undan katta barcha uzunlik yolg‘on. Hash tengligi ushbu aniq predikatning tez ehtimoliy o‘rnini bosuvchi variantidir. Kolliziya bo‘lmasa monotonlik saqlanadi; kolliziya bo‘lsa xato chiqishi mumkin.
## Psevdokod
```text
lo ← 0; hi ← min(uzunlik1,uzunlik2)+1
while hi−lo>1:
    mid ← (lo+hi)//2
    if get(i,i+mid)=get(j,j+mid): lo ← mid
    else: hi ← mid
return lo
```
## To‘g‘rilik isboti
<details><summary>Monoton predikat va leksikografik natija</summary>
Aniq predikat ostida invariant E(lo)=rost, hi esa yolg‘on yoki uzunlik chegarasidan tashqaridagi sun'iy nuqta. Dastlab lo=0 va hi=limit+1 bu xususiyatni bajaradi. mid ikki chegara orasida bo‘ladi. E(mid) rost bo‘lsa, maksimal yaroqli uzunlik kamida mid; lo ni ko‘taramiz. Aks holda hech qanday k≥mid yaroqli emas, hi ni tushiramiz. Interval qat'iy kichrayadi, hi−lo=1 bo‘lganda orada boshqa butun qiymat qolmaydi, lo maksimal yaroqli uzunlik. Hash tengligi har bir tekshirilgan mid da aniq tenglikka mos bo‘lsa, aynan shu isbot tatbiq etiladi. Kolliziya bo‘lganda E o‘rniga noto‘g‘ri qiymat ishlatilishi mumkin, shuning uchun umumiy deterministik kafolat yo‘q.

Leksikografik taqqoslashda LCP=k bo‘lsin. Agar k=min uzunliklar bo‘lsa, barcha umumiy belgilar teng. Qisqaroq satr kichik, uzunliklar teng bo‘lsa satrlar teng. Aks holda ikkala satrda ham k indeksidagi keyingi belgi mavjud va ular farqli; aynan shu belgilar tartibi butun satr tartibini belgilaydi. Keyingi belgilar ta'sir qilmaydi. Bu xulosa leksikografik tartibning ta'rifidan kelib chiqadi.
</details>
## Murakkablik va variantlar
Hash va darajalar O(n) vaqt hamda xotira. Har mid O(1) arifmetik taqqoslash, interval logarifmik kichrayadi, shuning uchun q ta so‘rov O(n+q log n). Bitta qisqa so‘rovda oddiy taqqoslash tezroq bo‘lishi mumkin; katta va ko‘p so‘rovda tayyorgarlik xarajati o‘zini oqlaydi. Deterministik variantda suffiks massiv, Kasai LCP va interval minimum tuzilmasi orqali O(1) yoki O(log n) so‘rov olinadi, tayyorlash murakkabroq. Satr dinamik bo‘lsa segment daraxtidagi hash bilan har tenglik O(log n) va LCP O(log² n) bo‘ladi; optimalroq maxsus daraxt usullari ham mavjud.

Agar k ta farqqa ruxsat berilgan namuna qidiruvi bo‘lsa, avval LCP bilan birinchi farqni toping, uni o‘tkazib keyingi LCP ni hisoblang. k+1 marta sakragandan keyin moslikni rad etish mumkin. Har siljish uchun O((k+1)log m) vaqt chiqadi, hash kolliziyasi xavfi saqlanadi. Bu katta m va kichik k uchun sodda O(nm) variantdan yaxshi bo‘lishi mumkin. Bir xil satrni o‘zi bilan taqqoslashda limit darhol javob bo‘lsa ham umumiy binary search ishlaydi.
## Tuzoqlar
- hi=limit+1 sun'iy chegara; uni hash bilan tekshirib satrdan chiqib ketmang.
- mid bo‘yicha ikkala interval bir xil uzunlikda bo‘lishi kerak.
- LCP butun qisqa satrni qamrasa keyingi belgiga murojaat qilmang.
- Hash kolliziyasi binary search predikatini buzishi mumkin.
- Java char taqqoslashda natijani -1,0,1 ga normallashtirish masala talabiga bog‘liq.
## Olimpiada patternlari
- Ko‘p suffiks LCP so‘rovlari: hash yoki suffiks massiv.
- Qism satrlarni nusxalamasdan leksikografik saralash: LCP va keyingi belgi.
- Bir nechta farqqa ruxsat: LCP bilan farqdan sakrash.
- O‘zgaruvchi satrda LCP: dinamik hash tuzilmasi.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `banana`; Birinchi indeks: `1`; Ikkinchi indeks: `3`.

| lo | hi | mid | 1-prefiks | 2-prefiks | H1 | H2 | Yangi lo | Yangi hi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 4 | 2 | an | an | 45 | 45 | 2 | 4 |
| 2 | 4 | 3 | ana | ana | 1396 | 1396 | 3 | 4 |

### Qadamlarning izohi

1. Oraliq (0, 4) ichidan 2 uzunlik tekshirildi. Hashlar 45 va 45 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 2 ga ko‘chadi. Qolgan oraliq kengligi 2.
2. Oraliq (2, 4) ichidan 3 uzunlik tekshirildi. Hashlar 1396 va 1396 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 3 ga ko‘chadi. Qolgan oraliq kengligi 1.

**Yakuniy natija:** `3`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `abababababababababababababababababababababababababababababa`; Birinchi indeks: `0`; Ikkinchi indeks: `2`.

| lo | hi | mid | 1-prefiks | 2-prefiks | H1 | H2 | Yangi lo | Yangi hi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 58 | 29 | ababababababababababababababa | ababababababababababababababa | 470129 | 470129 | 29 | 58 |
| 29 | 58 | 43 | abababababababababababababababababababababa | abababababababababababababababababababababa | 178789 | 178789 | 43 | 58 |
| 43 | 58 | 50 | ababababababababababababababababababababababababab | ababababababababababababababababababababababababab | 987444 | 987444 | 50 | 58 |
| 50 | 58 | 54 | ababababababababababababababababababababababababababab | ababababababababababababababababababababababababababab | 566304 | 566304 | 54 | 58 |
| 54 | 58 | 56 | abababababababababababababababababababababababababababab | abababababababababababababababababababababababababababab | 216545 | 216545 | 56 | 58 |
| 56 | 58 | 57 | ababababababababababababababababababababababababababababa | ababababababababababababababababababababababababababababa | 712878 | 712878 | 57 | 58 |

### Qadamlarning izohi

1. Oraliq (0, 58) ichidan 29 uzunlik tekshirildi. Hashlar 470129 va 470129 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 29 ga ko‘chadi. Qolgan oraliq kengligi 29.
2. Oraliq (29, 58) ichidan 43 uzunlik tekshirildi. Hashlar 178789 va 178789 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 43 ga ko‘chadi. Qolgan oraliq kengligi 15.
3. Oraliq (43, 58) ichidan 50 uzunlik tekshirildi. Hashlar 987444 va 987444 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 50 ga ko‘chadi. Qolgan oraliq kengligi 8.
4. Oraliq (50, 58) ichidan 54 uzunlik tekshirildi. Hashlar 566304 va 566304 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 54 ga ko‘chadi. Qolgan oraliq kengligi 4.
5. Oraliq (54, 58) ichidan 56 uzunlik tekshirildi. Hashlar 216545 va 216545 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 56 ga ko‘chadi. Qolgan oraliq kengligi 2.
6. Oraliq (56, 58) ichidan 57 uzunlik tekshirildi. Hashlar 712878 va 712878 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 57 ga ko‘chadi. Qolgan oraliq kengligi 1.

**Yakuniy natija:** `57`.


## Misol 3: qo‘lda hisoblash

Matn yoki satr: `aaaaaaaaaaaaaaaaaaaaaaaaaaaaabaaaaaaaaaaaaaaaaaaaaaaaaaaaaac`; Birinchi indeks: `0`; Ikkinchi indeks: `30`.

| lo | hi | mid | 1-prefiks | 2-prefiks | H1 | H2 | Yangi lo | Yangi hi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 31 | 15 | aaaaaaaaaaaaaaa | aaaaaaaaaaaaaaa | 570677 | 570677 | 15 | 31 |
| 15 | 31 | 23 | aaaaaaaaaaaaaaaaaaaaaaa | aaaaaaaaaaaaaaaaaaaaaaa | 818312 | 818312 | 23 | 31 |
| 23 | 31 | 27 | aaaaaaaaaaaaaaaaaaaaaaaaaaa | aaaaaaaaaaaaaaaaaaaaaaaaaaa | 80158 | 80158 | 27 | 31 |
| 27 | 31 | 29 | aaaaaaaaaaaaaaaaaaaaaaaaaaaaa | aaaaaaaaaaaaaaaaaaaaaaaaaaaaa | 31639 | 31639 | 29 | 31 |
| 29 | 31 | 30 | aaaaaaaaaaaaaaaaaaaaaaaaaaaaab | aaaaaaaaaaaaaaaaaaaaaaaaaaaaac | 980811 | 980812 | 29 | 30 |

### Qadamlarning izohi

1. Oraliq (0, 31) ichidan 15 uzunlik tekshirildi. Hashlar 570677 va 570677 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 15 ga ko‘chadi. Qolgan oraliq kengligi 16.
2. Oraliq (15, 31) ichidan 23 uzunlik tekshirildi. Hashlar 818312 va 818312 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 23 ga ko‘chadi. Qolgan oraliq kengligi 8.
3. Oraliq (23, 31) ichidan 27 uzunlik tekshirildi. Hashlar 80158 va 80158 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 27 ga ko‘chadi. Qolgan oraliq kengligi 4.
4. Oraliq (27, 31) ichidan 29 uzunlik tekshirildi. Hashlar 31639 va 31639 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 29 ga ko‘chadi. Qolgan oraliq kengligi 2.
5. Oraliq (29, 31) ichidan 30 uzunlik tekshirildi. Hashlar 980811 va 980812 farqli, shuning uchun bu uzunlik va undan kattalari mos emas. Yuqori chegara 30 ga ko‘chadi. Qolgan oraliq kengligi 1.

**Yakuniy natija:** `29`.


## Misol 4: qo‘lda hisoblash

Matn yoki satr: `abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc`; Birinchi indeks: `0`; Ikkinchi indeks: `1`.

| lo | hi | mid | 1-prefiks | 2-prefiks | H1 | H2 | Yangi lo | Yangi hi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 60 | 30 | abcabcabcabcabcabcabcabcabcabc | bcabcabcabcabcabcabcabcabcabca | 611591 | 535054 | 0 | 30 |
| 0 | 30 | 15 | abcabcabcabcabc | bcabcabcabcabca | 357013 | 947114 | 0 | 15 |
| 0 | 15 | 7 | abcabca | bcabcab | 561512 | 875251 | 0 | 7 |
| 0 | 7 | 3 | abc | bca | 1026 | 2016 | 0 | 3 |
| 0 | 3 | 1 | a | b | 1 | 2 | 0 | 1 |

### Qadamlarning izohi

1. Oraliq (0, 60) ichidan 30 uzunlik tekshirildi. Hashlar 611591 va 535054 farqli, shuning uchun bu uzunlik va undan kattalari mos emas. Yuqori chegara 30 ga ko‘chadi. Qolgan oraliq kengligi 30.
2. Oraliq (0, 30) ichidan 15 uzunlik tekshirildi. Hashlar 357013 va 947114 farqli, shuning uchun bu uzunlik va undan kattalari mos emas. Yuqori chegara 15 ga ko‘chadi. Qolgan oraliq kengligi 15.
3. Oraliq (0, 15) ichidan 7 uzunlik tekshirildi. Hashlar 561512 va 875251 farqli, shuning uchun bu uzunlik va undan kattalari mos emas. Yuqori chegara 7 ga ko‘chadi. Qolgan oraliq kengligi 7.
4. Oraliq (0, 7) ichidan 3 uzunlik tekshirildi. Hashlar 1026 va 2016 farqli, shuning uchun bu uzunlik va undan kattalari mos emas. Yuqori chegara 3 ga ko‘chadi. Qolgan oraliq kengligi 3.
5. Oraliq (0, 3) ichidan 1 uzunlik tekshirildi. Hashlar 1 va 2 farqli, shuning uchun bu uzunlik va undan kattalari mos emas. Yuqori chegara 1 ga ko‘chadi. Qolgan oraliq kengligi 1.

**Yakuniy natija:** `0`.


## Misol 5: qo‘lda hisoblash

Matn yoki satr: `abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc`; Birinchi indeks: `3`; Ikkinchi indeks: `6`.

| lo | hi | mid | 1-prefiks | 2-prefiks | H1 | H2 | Yangi lo | Yangi hi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 55 | 27 | abcabcabcabcabcabcabcabcabc | abcabcabcabcabcabcabcabcabc | 354726 | 354726 | 27 | 55 |
| 27 | 55 | 41 | abcabcabcabcabcabcabcabcabcabcabcabcabcab | abcabcabcabcabcabcabcabcabcabcabcabcabcab | 921867 | 921867 | 41 | 55 |
| 41 | 55 | 48 | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | 49961 | 49961 | 48 | 55 |
| 48 | 55 | 51 | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | 384713 | 384713 | 51 | 55 |
| 51 | 55 | 53 | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab | 708119 | 708119 | 53 | 55 |
| 53 | 55 | 54 | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | 951629 | 951629 | 54 | 55 |

### Qadamlarning izohi

1. Oraliq (0, 55) ichidan 27 uzunlik tekshirildi. Hashlar 354726 va 354726 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 27 ga ko‘chadi. Qolgan oraliq kengligi 28.
2. Oraliq (27, 55) ichidan 41 uzunlik tekshirildi. Hashlar 921867 va 921867 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 41 ga ko‘chadi. Qolgan oraliq kengligi 14.
3. Oraliq (41, 55) ichidan 48 uzunlik tekshirildi. Hashlar 49961 va 49961 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 48 ga ko‘chadi. Qolgan oraliq kengligi 7.
4. Oraliq (48, 55) ichidan 51 uzunlik tekshirildi. Hashlar 384713 va 384713 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 51 ga ko‘chadi. Qolgan oraliq kengligi 4.
5. Oraliq (51, 55) ichidan 53 uzunlik tekshirildi. Hashlar 708119 va 708119 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 53 ga ko‘chadi. Qolgan oraliq kengligi 2.
6. Oraliq (53, 55) ichidan 54 uzunlik tekshirildi. Hashlar 951629 va 951629 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 54 ga ko‘chadi. Qolgan oraliq kengligi 1.

**Yakuniy natija:** `54`.


## Misol 6: qo‘lda hisoblash

Matn yoki satr: `abacababacababacababacababacababacababacababacababacaba`; Birinchi indeks: `0`; Ikkinchi indeks: `12`.

| lo | hi | mid | 1-prefiks | 2-prefiks | H1 | H2 | Yangi lo | Yangi hi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 44 | 22 | abacababacababacababac | abacababacababacababac | 425131 | 425131 | 22 | 44 |
| 22 | 44 | 33 | abacababacababacababacababacababa | abacababacababacababacababacababa | 662150 | 662150 | 33 | 44 |
| 33 | 44 | 38 | abacababacababacababacababacababacabab | abacababacababacababacababacababacabab | 266745 | 266745 | 38 | 44 |
| 38 | 44 | 41 | abacababacababacababacababacababacababaca | abacababacababacababacababacababacababaca | 577512 | 577512 | 41 | 44 |
| 41 | 44 | 42 | abacababacababacababacababacababacababacab | abacababacababacababacababacababacababacab | 902823 | 902823 | 42 | 44 |
| 42 | 44 | 43 | abacababacababacababacababacababacababacaba | abacababacababacababacababacababacababacaba | 987433 | 987433 | 43 | 44 |

### Qadamlarning izohi

1. Oraliq (0, 44) ichidan 22 uzunlik tekshirildi. Hashlar 425131 va 425131 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 22 ga ko‘chadi. Qolgan oraliq kengligi 22.
2. Oraliq (22, 44) ichidan 33 uzunlik tekshirildi. Hashlar 662150 va 662150 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 33 ga ko‘chadi. Qolgan oraliq kengligi 11.
3. Oraliq (33, 44) ichidan 38 uzunlik tekshirildi. Hashlar 266745 va 266745 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 38 ga ko‘chadi. Qolgan oraliq kengligi 6.
4. Oraliq (38, 44) ichidan 41 uzunlik tekshirildi. Hashlar 577512 va 577512 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 41 ga ko‘chadi. Qolgan oraliq kengligi 3.
5. Oraliq (41, 44) ichidan 42 uzunlik tekshirildi. Hashlar 902823 va 902823 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 42 ga ko‘chadi. Qolgan oraliq kengligi 2.
6. Oraliq (42, 44) ichidan 43 uzunlik tekshirildi. Hashlar 987433 va 987433 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 43 ga ko‘chadi. Qolgan oraliq kengligi 1.

**Yakuniy natija:** `43`.


## Misol 7: qo‘lda hisoblash

Matn yoki satr: `abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc`; Birinchi indeks: `0`; Ikkinchi indeks: `0`.

| lo | hi | mid | 1-prefiks | 2-prefiks | H1 | H2 | Yangi lo | Yangi hi |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 61 | 30 | abcabcabcabcabcabcabcabcabcabc | abcabcabcabcabcabcabcabcabcabc | 611591 | 611591 | 30 | 61 |
| 30 | 61 | 45 | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | 70023 | 70023 | 45 | 61 |
| 45 | 61 | 53 | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab | 708119 | 708119 | 53 | 61 |
| 53 | 61 | 57 | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | 895518 | 895518 | 57 | 61 |
| 57 | 61 | 59 | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcab | 590251 | 590251 | 59 | 61 |
| 59 | 61 | 60 | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | abcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabcabc | 297730 | 297730 | 60 | 61 |

### Qadamlarning izohi

1. Oraliq (0, 61) ichidan 30 uzunlik tekshirildi. Hashlar 611591 va 611591 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 30 ga ko‘chadi. Qolgan oraliq kengligi 31.
2. Oraliq (30, 61) ichidan 45 uzunlik tekshirildi. Hashlar 70023 va 70023 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 45 ga ko‘chadi. Qolgan oraliq kengligi 16.
3. Oraliq (45, 61) ichidan 53 uzunlik tekshirildi. Hashlar 708119 va 708119 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 53 ga ko‘chadi. Qolgan oraliq kengligi 8.
4. Oraliq (53, 61) ichidan 57 uzunlik tekshirildi. Hashlar 895518 va 895518 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 57 ga ko‘chadi. Qolgan oraliq kengligi 4.
5. Oraliq (57, 61) ichidan 59 uzunlik tekshirildi. Hashlar 590251 va 590251 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 59 ga ko‘chadi. Qolgan oraliq kengligi 2.
6. Oraliq (59, 61) ichidan 60 uzunlik tekshirildi. Hashlar 297730 va 297730 teng, shuning uchun kolliziya bo‘lmasa javob kamida mid. Pastki chegara 60 ga ko‘chadi. Qolgan oraliq kengligi 1.

**Yakuniy natija:** `60`.
