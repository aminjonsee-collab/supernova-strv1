# Z-funksiya (Z-function)
## Intuitiv g‘oya va ta’rif
Prefiks funksiyasi har bir indeksda tugaydigan bo‘laklarni o‘rganadi; Z-funksiya esa har bir indeksdan boshlanadigan bo‘lak satrning boshiga qanchalik o‘xshashligini aytadi. Masalan `abacaba` ning to‘rtinchi indeksidan `aba` boshlanadi va satr boshidagi `aba` bilan to‘liq mos. Z[4]=3. Bu qiymatlar matnda namuna qidirishda va satr davrlarini topishda juda qulay. Oldin tekshirilgan uzun oynaning ichida yana bir joyga kelsak, oynaning boshidagi tengliklardan foydalanib bir qancha tekshiruvni tejash mumkin.

Z[i] — s[0:k] va s[i:i+k] teng bo‘ladigan eng katta k. i>0 uchun 0≤Z[i]≤n−i. Bu darsda Z[0]=0 konvensiyasi qabul qilinadi; ayrim kitoblar Z[0]=n oladi. Algoritmdagi [l,r) oyna s[l:r]=s[:r−l] bo‘lgan va shu paytgacha o‘ng chegarasi eng uzoqqa yetgan bo‘lak. r indeksdagi belgi hali oynaga kirmaydi. Agar i<r bo‘lsa, k=i−l pozitsiyasi oynaning ichidagi i ning prefiksdagi aksi. Z[k] avval hisoblangan, chunki l musbat va k<i. Agar i≥r bo‘lsa, hech qanday oldindan ma'lum tenglik yo‘q.
## Psevdokod
```text
z ← n ta nol; l ← 0; r ← 0
har i = 1..n−1 uchun:
    agar i<r: z[i] ← min(r−i,z[i−l])
    while i+z[i]<n va s[z[i]]=s[i+z[i]]: z[i]++
    agar i+z[i]>r: l ← i; r ← i+z[i]
```
## To‘g‘rilik isboti
<details><summary>Oyna ichidagi tengliklar va chegarani kengaytirish</summary>
Invariant: barcha j<i uchun Z[j] to‘g‘ri, [l,r) esa haqiqiy prefiks nusxasi. i<r bo‘lsin. Oyna ichidagi har bir t<r−i uchun s[i+t]=s[i−l+t]. Agar t<Z[i−l] bo‘lsa, ikkinchi belgi s[t] ga teng. Demak min(r−i,Z[i−l]) miqdoridagi tenglikni qayta tekshirmasdan qabul qilish mumkin. Agar Z[i−l]<r−i bo‘lsa, keyingi farq ham oyna ichida, shuning uchun haqiqiy qiymat aynan shu. Aks holda faqat r gacha moslik ma'lum, r dan boshlab yangi taqqoslash kerak. While sikli tasdiqlangan uzunlikdan boshlanib birinchi farq yoki satr tugashigacha kengayadi. i≥r holatida noldan boshlash barcha belgilarni tekshiradi. Har ikki holatda maksimal uzunlik topiladi. Yangilangan [i,i+Z[i]) prefiks nusxasi bo‘lgani uchun invariant saqlanadi.
</details>
## Murakkablik
Z algoritmidagi while ichma-ich bo‘lsa ham O(n). Oyna ichida Z[k] r−i dan kichik bo‘lsa, keyingi taqqoslash darhol muvaffaqiyatsiz; muvaffaqiyatli yangi taqqoslashlar esa o‘ng chegara r ga yetgan joydan tashqariga chiqadi. Har muvaffaqiyatli kengayish r ni bir birlik oldinga olib boradi (amaldagi kod r ni while tugagach yangilaydi). Jami bunday kengayishlar n dan ortiq emas. Bundan tashqari har i da ko‘pi bilan bitta muvaffaqiyatsiz taqqoslash. Xotira O(n) — Z massivi. Sodda Z har bir i uchun boshidan solishtirib O(n²) vaqt olishi mumkin, masalan barcha belgilar bir xil bo‘lganda.
## Variantlar va qidiruv
p+# +s satrini tuzing; # ikkala satr alifbosida uchramasligi kerak. m+1 dan keyingi indeks t uchun Z[t]≥m bo‘lsa, s dagi t−m−1 boshlanish mos. Ajratgich sabab Z[t] odatda m dan osholmaydi, ammo ≥ sharti tushunarli. O(n+m) vaqt va xotira. Z massivining afzalligi shundaki, barcha boshlanishlarda qanchalik uzun mos kelishi bevosita mavjud. Masalan qisman mosliklar uzunligi kerak bo‘lgan masalada faqat to‘liq moslikni sanaydigan KMP variantidan qulayroq bo‘lishi mumkin.

Davr p bo‘lishi uchun Z[p]≥n−p, chunki oxirgi n−p belgi boshiga teng bo‘lishi zarur. p=n alohida qabul qilinadi, Z[n] yo‘q. Chegara uzunligi b bo‘lishi uchun Z[n−b]=b. Prefiks va Z massivlari bir-biriga o‘girilishi mumkin, lekin qiymatlarning o‘zini indeks bo‘yicha almashtirish noto‘g‘ri. Har biri moslikning boshqa uchini ifodalaydi.
## Tuzoqlar
- [l,r) va [l,r] formulalarini aralashtirmang: bu yerda r−i, r−i+1 emas.
- Z[0] ni n deb chiqarish masala talabiga zid bo‘lishi mumkin.
- i<r bo‘lmagan holatda eski Z[i−l] ni ishlatmang.
- Yangi oyna faqat i+Z[i]>r bo‘lsa o‘ng chegarani yangilaydi.
- Qidiruvda ajratgich va matn indeksini qaytarishdagi m+1 siljishni unutmang.
## Olimpiada patternlari
- Har i dan boshlangan bo‘lakning prefiksga mos maksimal uzunligi: Z.
- Barcha davr uzunliklari yoki chegaralar: Z orqali shartni tekshiring.
- Namuna va matn qidiruvi: ajratgichli Z, KMP bilan bir xil asimptotika.
- Bir nechta boshlanishlarda bir xil prefiks qisman mosligini bilish: Z massivi tabiiy javob.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `aabcaabxaaazaabcaab`.

| i | Eski oyna | Nusxa | Qo‘shimcha | Z[i] | Yangi oyna |
| --- | --- | --- | --- | --- | --- |
| 1 | [0,0) | 0 | 1 | 1 | [1,2) |
| 2 | [1,2) | 0 | 0 | 0 | [1,2) |
| 3 | [1,2) | 0 | 0 | 0 | [3,3) |
| 4 | [3,3) | 0 | 3 | 3 | [4,7) |
| 5 | [4,7) | 1 | 0 | 1 | [4,7) |
| 6 | [4,7) | 0 | 0 | 0 | [4,7) |
| 7 | [4,7) | 0 | 0 | 0 | [4,7) |
| 8 | [4,7) | 0 | 2 | 2 | [8,10) |
| 9 | [8,10) | 1 | 1 | 2 | [9,11) |
| 10 | [9,11) | 1 | 0 | 1 | [9,11) |
| 11 | [9,11) | 0 | 0 | 0 | [9,11) |
| 12 | [9,11) | 0 | 7 | 7 | [12,19) |
| 13 | [12,19) | 1 | 0 | 1 | [12,19) |
| 14 | [12,19) | 0 | 0 | 0 | [12,19) |
| 15 | [12,19) | 0 | 0 | 0 | [12,19) |
| 16 | [12,19) | 3 | 0 | 3 | [12,19) |
| 17 | [12,19) | 1 | 0 | 1 | [12,19) |
| 18 | [12,19) | 0 | 0 | 0 | [12,19) |

### Qadamlarning izohi

1. Indeks 1 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 1 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. O‘ng chegarani yangiladik.
2. Indeks 2 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
3. Indeks 3 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va c belgilar farqli. O‘ng chegarani yangiladik.
4. Indeks 4 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 3 ta teng belgi qo‘shdi. Keyingi c va x belgilar farqli. O‘ng chegarani yangiladik.
5. Indeks 5 uchun 1 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
6. Indeks 6 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
7. Indeks 7 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va x belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
8. Indeks 8 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 2 ta teng belgi qo‘shdi. Keyingi b va a belgilar farqli. O‘ng chegarani yangiladik.
9. Indeks 9 uchun 1 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 1 ta teng belgi qo‘shdi. Keyingi b va z belgilar farqli. O‘ng chegarani yangiladik.
10. Indeks 10 uchun 1 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va z belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
11. Indeks 11 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va z belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
12. Indeks 12 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 7 ta teng belgi qo‘shdi. Satr oxiriga yetdik. O‘ng chegarani yangiladik.
13. Indeks 13 uchun 1 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
14. Indeks 14 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
15. Indeks 15 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va c belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
16. Indeks 16 uchun 3 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Satr oxiriga yetdik. Oldingi eng o‘ng chegara saqlandi.
17. Indeks 17 uchun 1 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
18. Indeks 18 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.

**Yakuniy natija:** `[0, 1, 0, 0, 3, 1, 0, 0, 2, 2, 1, 0, 7, 1, 0, 0, 3, 1, 0]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `ababababacabababa`.

| i | Eski oyna | Nusxa | Qo‘shimcha | Z[i] | Yangi oyna |
| --- | --- | --- | --- | --- | --- |
| 1 | [0,0) | 0 | 0 | 0 | [1,1) |
| 2 | [1,1) | 0 | 7 | 7 | [2,9) |
| 3 | [2,9) | 0 | 0 | 0 | [2,9) |
| 4 | [2,9) | 5 | 0 | 5 | [2,9) |
| 5 | [2,9) | 0 | 0 | 0 | [2,9) |
| 6 | [2,9) | 3 | 0 | 3 | [2,9) |
| 7 | [2,9) | 0 | 0 | 0 | [2,9) |
| 8 | [2,9) | 1 | 0 | 1 | [2,9) |
| 9 | [2,9) | 0 | 0 | 0 | [2,9) |
| 10 | [2,9) | 0 | 7 | 7 | [10,17) |
| 11 | [10,17) | 0 | 0 | 0 | [10,17) |
| 12 | [10,17) | 5 | 0 | 5 | [10,17) |
| 13 | [10,17) | 0 | 0 | 0 | [10,17) |
| 14 | [10,17) | 3 | 0 | 3 | [10,17) |
| 15 | [10,17) | 0 | 0 | 0 | [10,17) |
| 16 | [10,17) | 1 | 0 | 1 | [10,17) |

### Qadamlarning izohi

1. Indeks 1 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. O‘ng chegarani yangiladik.
2. Indeks 2 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 7 ta teng belgi qo‘shdi. Keyingi b va c belgilar farqli. O‘ng chegarani yangiladik.
3. Indeks 3 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
4. Indeks 4 uchun 5 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi b va c belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
5. Indeks 5 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
6. Indeks 6 uchun 3 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi b va c belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
7. Indeks 7 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
8. Indeks 8 uchun 1 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi b va c belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
9. Indeks 9 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va c belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
10. Indeks 10 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 7 ta teng belgi qo‘shdi. Satr oxiriga yetdik. O‘ng chegarani yangiladik.
11. Indeks 11 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
12. Indeks 12 uchun 5 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Satr oxiriga yetdik. Oldingi eng o‘ng chegara saqlandi.
13. Indeks 13 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
14. Indeks 14 uchun 3 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Satr oxiriga yetdik. Oldingi eng o‘ng chegara saqlandi.
15. Indeks 15 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
16. Indeks 16 uchun 1 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Satr oxiriga yetdik. Oldingi eng o‘ng chegara saqlandi.

**Yakuniy natija:** `[0, 0, 7, 0, 5, 0, 3, 0, 1, 0, 7, 0, 5, 0, 3, 0, 1]`.


## Misol 3: qo‘lda hisoblash

Matn yoki satr: `aaaaaaaaaaaaabaaaa`.

| i | Eski oyna | Nusxa | Qo‘shimcha | Z[i] | Yangi oyna |
| --- | --- | --- | --- | --- | --- |
| 1 | [0,0) | 0 | 12 | 12 | [1,13) |
| 2 | [1,13) | 11 | 0 | 11 | [1,13) |
| 3 | [1,13) | 10 | 0 | 10 | [1,13) |
| 4 | [1,13) | 9 | 0 | 9 | [1,13) |
| 5 | [1,13) | 8 | 0 | 8 | [1,13) |
| 6 | [1,13) | 7 | 0 | 7 | [1,13) |
| 7 | [1,13) | 6 | 0 | 6 | [1,13) |
| 8 | [1,13) | 5 | 0 | 5 | [1,13) |
| 9 | [1,13) | 4 | 0 | 4 | [1,13) |
| 10 | [1,13) | 3 | 0 | 3 | [1,13) |
| 11 | [1,13) | 2 | 0 | 2 | [1,13) |
| 12 | [1,13) | 1 | 0 | 1 | [1,13) |
| 13 | [1,13) | 0 | 0 | 0 | [1,13) |
| 14 | [1,13) | 0 | 4 | 4 | [14,18) |
| 15 | [14,18) | 3 | 0 | 3 | [14,18) |
| 16 | [14,18) | 2 | 0 | 2 | [14,18) |
| 17 | [14,18) | 1 | 0 | 1 | [14,18) |

### Qadamlarning izohi

1. Indeks 1 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 12 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. O‘ng chegarani yangiladik.
2. Indeks 2 uchun 11 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
3. Indeks 3 uchun 10 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
4. Indeks 4 uchun 9 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
5. Indeks 5 uchun 8 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
6. Indeks 6 uchun 7 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
7. Indeks 7 uchun 6 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
8. Indeks 8 uchun 5 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
9. Indeks 9 uchun 4 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
10. Indeks 10 uchun 3 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
11. Indeks 11 uchun 2 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
12. Indeks 12 uchun 1 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
13. Indeks 13 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Keyingi a va b belgilar farqli. Oldingi eng o‘ng chegara saqlandi.
14. Indeks 14 uchun Oldingi oynadan musbat uzunlikli kafolat olinmadi, noldan boshlaymiz. Yangi tekshiruv 4 ta teng belgi qo‘shdi. Satr oxiriga yetdik. O‘ng chegarani yangiladik.
15. Indeks 15 uchun 3 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Satr oxiriga yetdik. Oldingi eng o‘ng chegara saqlandi.
16. Indeks 16 uchun 2 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Satr oxiriga yetdik. Oldingi eng o‘ng chegara saqlandi.
17. Indeks 17 uchun 1 ta belgi eski oyna ichida isbotlangan, ularni qayta taqqoslamaymiz. Yangi tekshiruv 0 ta teng belgi qo‘shdi. Satr oxiriga yetdik. Oldingi eng o‘ng chegara saqlandi.

**Yakuniy natija:** `[0, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, 4, 3, 2, 1]`.
