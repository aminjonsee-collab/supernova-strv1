# Knuth–Morris–Pratt algoritmi (KMP)
## Intuitiv g‘oya
Sodda qidiruvda uzoq prefiks mos kelib, oxirida bitta farq chiqqanda ham keyingi boshlanishni boshidan tekshiramiz. KMP matnni qaytadan o‘qimasdan shu ma'lumotni saqlaydi. Namuna boshidagi mos bo‘lak oxirida ham namunaning qaysi qismlari uchrashini prefiks funksiyasi aytadi. Agar katta moslikni davom ettirib bo‘lmasa, qisqaroq chegaraga o‘tamiz, lekin matn belgisi o‘rnida qoladi. Bu kitobni qayta ochib o‘qish o‘rniga qaysi uzunlikdagi so‘z hali imkonli ekanligini yozib borishga o‘xshaydi.
## Ta’rif va invariant
Matn s, namuna p, n va m ularning uzunliklari. p bo‘sh emas. π faqat p uchun quriladi. j — hozirgacha o‘qilgan matnning oxiriga teng bo‘lgan p prefiksi uzunligi. To‘liq moslik yozilgandan keyin j eng uzun xos chegara uzunligiga tushiriladi. i matnning joriy indeksi bo‘lib, hech qachon kamaymaydi. Har bosqichda p[j] keyingi kutilayotgan belgi. Agar j=m bo‘lsa bu belgi mavjud emas, shuning uchun darhol javob yozib qaytish kerak. To‘liq moslik i da tugasa, uning boshi i−m+1.

Invariantni ehtiyotkor yozamiz: har yangi belgidan oldin j avval o‘qilgan matnning namuna bilan mos keluvchi eng uzun xos prefiks-suffiks uzunligi (j<m). Bunda avvalgi to‘liq moslik allaqachon yozilgan. Bu ta'rif bir-birini ustma-ust yopadigan mosliklarni to‘g‘ri qayd etishni osonlashtiradi. Agar masala faqat hisobni so‘rasa, boshlanishni chiqarish o‘rniga hisoblagichni oshirish mumkin.
## Psevdokod
```text
pi ← prefix(p); j ← 0
har i = 0 .. n−1 uchun:
    while j>0 va s[i]≠p[j]: j ← pi[j−1]
    agar s[i]=p[j]: j ← j+1
    agar j=m:
        i−m+1 ni yoz
        j ← pi[m−1]
```
## To‘g‘rilik isboti
<details><summary>Oqim invarianti va barcha mosliklar</summary>
Boshlanishda o‘qilgan matn bo‘sh, j=0 to‘g‘ri. Faraz qilaylik, navbatdagi s[i] kelishidan oldin invariant rost. Agar yangi mos prefiks uzunligi k>0 bo‘lsa, k−1 uzunlikdagi namuna prefiksi oldingi matnning suffiksi bo‘lishi kerak. Invariant bo‘yicha k−1≤j. j uzunlikdagi mos prefiksdan qisqaroq har bir mumkin bo‘lgan nomzod uning chegarasidir. π zanjiri bu nomzodlarni kattadan kichikka sanaydi. Birinchi s[i] bilan kengayadigan nomzod eng katta; hech biri kengaymasa, nol holat qoladi.

Agar yangi uzunlik m ga yetsa, oxirgi m ta matn belgisi aynan p ga teng, shuning uchun i−m+1 to‘g‘ri boshlanish. Keyingi belgi uchun eng uzun xos suffiks p ning chegarasi π[m−1]. Boshqa mumkin bo‘lgan qisqaroq mosliklar ham shu chegaralar zanjiridan topiladi. Agar biror moslik i da tugasa, u m uzunlikli suffiks bo‘lgani sabab algoritm m holatiga yetadi va uni yozadi. Har i bir marta ishlanadi, demak hech bir moslik yo‘qolmaydi va qayta sanalmaydi. Induksiya isbotni yakunlaydi.
</details>
## Murakkablik va xotira
π qurish O(m). Matn yurishida j har belgi uchun ko‘pi bilan birga oshadi, while va to‘liq moslikdan keyingi qaytishlar esa j ni pasaytiradi. Manfiy bo‘lmagan potensial j yordamida jami qaytishlar O(n) ekanini ko‘ramiz. Umumiy vaqt O(n+m), yordamchi xotira O(m), k ta javobni ro‘yxatda saqlasak O(m+k). Ajratgich orqali p+# +s satrida π qurish ham O(n+m), ammo butun matn uchun qo‘shimcha massiv oladi. Oqim varianti esa matnni bo‘laklarda kelganda ham j ni saqlab ishlay oladi.

KMP taqqoslashlari faqat belgilar tengligini tekshiradi. Shu sabab hash moduliga, tasodifiy asosga yoki kolliziya taxminiga bog‘liq emas. Lekin Java char UTF-16 birliklari, Python str kod nuqtalari bilan ishlaydi; bu darsning dasturlari kichik lotin alifbosi uchun bir xil pozitsiyalarni chiqaradi. Umumiy Unicode masalasida indeks talabi va kod birliklarini alohida aniqlash kerak.
## Variantlar va kengaytmalar
Satr oqimi bir nechta tarmoq paketida kelsa, har paket uchun j ni nolga tushirmaslik kerak. Bitta moslik ikki paketga bo‘linib qolishi mumkin. Hisoblagich global o‘qilgan belgilar sonini saqlasa, indeks ham global bo‘ladi. Barcha uchrashlar emas, faqat birinchi uchrash kerak bo‘lsa, m holatida darhol tugash mumkin. Ustma-ust kelmaydigan uchrashlar talab qilinganda j=0 qilish kabi tanlov shartdagi maqsadga mos ravishda alohida asoslanadi.

Ko‘p matnlar bir namuna bilan tekshirilsa, π bir marta qurilib qayta ishlatiladi. Alifbo kichik va matnlar juda ko‘p bo‘lsa, keyingi darsdagi KMP avtomati har bir belgi uchun o‘tishni oldindan jadvalga qo‘yadi. Ko‘p namunada bitta matn bo‘lsa, har biriga KMP ishlatish jami matn uzunligini namunalar soniga ko‘paytiradi; Trie va Aho–Corasick boshqa yondashuv. Namuna ichida joker bo‘lsa, oddiy π tenglik munosabatini wildcard bilan almashtirish umumiy holda to‘g‘ri emas: moslik tranzitivligi buziladi.
## Tuzoqlar
- π matn uchun emas, namuna uchun hisoblanadi.
- Moslik topilgandan keyin j ni π[m−1] ga tushiring; aks holda `aaaaa` misolida mosliklar yo‘qoladi.
- j=m holatida p[j] ni o‘qishdan oldin holatni qaytaring.
- i ni while ichida kamaytirish KMP ning asosiy afzalligini yo‘qqa chiqaradi.
- Natijani bir asosli indeks so‘rashsa, faqat chiqarishda bir qo‘shing.
## Olimpiada patternlari
- Bitta namuna va uzun matnda barcha aniq mosliklar: KMP.
- Matn oqim bo‘lib kelishi, oldingi qismini saqlamaslik kerak: KMP holati j.
- Bir xil p uchun ko‘plab matnlar: π ni qayta ishlatish.
- Taqiqlangan namunasiz satrlar soni: avtomat va DP, qidiruvning o‘zi yetmaydi.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `ababababacabababa`; Namuna: `ababa`.

| i | Belgi | Eski j | Qaytish | Yangi j | Moslik |
| --- | --- | --- | --- | --- | --- |
| 0 | a | 0 | — | 1 | — |
| 1 | b | 1 | — | 2 | — |
| 2 | a | 2 | — | 3 | — |
| 3 | b | 3 | — | 4 | — |
| 4 | a | 4 | — | 3 | 0 |
| 5 | b | 3 | — | 4 | — |
| 6 | a | 4 | — | 3 | 2 |
| 7 | b | 3 | — | 4 | — |
| 8 | a | 4 | — | 3 | 4 |
| 9 | c | 3 | 3 → 1 → 0 | 0 | — |
| 10 | a | 0 | — | 1 | — |
| 11 | b | 1 | — | 2 | — |
| 12 | a | 2 | — | 3 | — |
| 13 | b | 3 | — | 4 | — |
| 14 | a | 4 | — | 3 | 10 |
| 15 | b | 3 | — | 4 | — |
| 16 | a | 4 | — | 3 | 12 |

### Qadamlarning izohi

1. Matnning 0 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 0 belgisi a bilan teng. Yangi j=1, hozir to‘liq moslik yo‘q.
2. Matnning 1 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 1 belgisi b bilan teng. Yangi j=2, hozir to‘liq moslik yo‘q.
3. Matnning 2 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
4. Matnning 3 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi b bilan teng. Yangi j=4, hozir to‘liq moslik yo‘q.
5. Matnning 4 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 4 belgisi a bilan teng. To‘liq moslik 0 da boshlanadi; keyingi qadam uchun j=3 chegarani saqlaymiz.
6. Matnning 5 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi b bilan teng. Yangi j=4, hozir to‘liq moslik yo‘q.
7. Matnning 6 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 4 belgisi a bilan teng. To‘liq moslik 2 da boshlanadi; keyingi qadam uchun j=3 chegarani saqlaymiz.
8. Matnning 7 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi b bilan teng. Yangi j=4, hozir to‘liq moslik yo‘q.
9. Matnning 8 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 4 belgisi a bilan teng. To‘liq moslik 4 da boshlanadi; keyingi qadam uchun j=3 chegarani saqlaymiz.
10. Matnning 9 indeksi o‘qiladi. Mos kelmagan holatlardan 0 chegaraga qaytdik, matn indeksi esa o‘zgarmadi. Namunaning 0 belgisi a bilan mos emas. Yangi j=0, hozir to‘liq moslik yo‘q.
11. Matnning 10 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 0 belgisi a bilan teng. Yangi j=1, hozir to‘liq moslik yo‘q.
12. Matnning 11 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 1 belgisi b bilan teng. Yangi j=2, hozir to‘liq moslik yo‘q.
13. Matnning 12 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
14. Matnning 13 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi b bilan teng. Yangi j=4, hozir to‘liq moslik yo‘q.
15. Matnning 14 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 4 belgisi a bilan teng. To‘liq moslik 10 da boshlanadi; keyingi qadam uchun j=3 chegarani saqlaymiz.
16. Matnning 15 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi b bilan teng. Yangi j=4, hozir to‘liq moslik yo‘q.
17. Matnning 16 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 4 belgisi a bilan teng. To‘liq moslik 12 da boshlanadi; keyingi qadam uchun j=3 chegarani saqlaymiz.

**Yakuniy natija:** `[0, 2, 4, 10, 12]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `aaaaabaaabaaaaaab`; Namuna: `aaab`.

| i | Belgi | Eski j | Qaytish | Yangi j | Moslik |
| --- | --- | --- | --- | --- | --- |
| 0 | a | 0 | — | 1 | — |
| 1 | a | 1 | — | 2 | — |
| 2 | a | 2 | — | 3 | — |
| 3 | a | 3 | 3 → 2 | 3 | — |
| 4 | a | 3 | 3 → 2 | 3 | — |
| 5 | b | 3 | — | 0 | 2 |
| 6 | a | 0 | — | 1 | — |
| 7 | a | 1 | — | 2 | — |
| 8 | a | 2 | — | 3 | — |
| 9 | b | 3 | — | 0 | 6 |
| 10 | a | 0 | — | 1 | — |
| 11 | a | 1 | — | 2 | — |
| 12 | a | 2 | — | 3 | — |
| 13 | a | 3 | 3 → 2 | 3 | — |
| 14 | a | 3 | 3 → 2 | 3 | — |
| 15 | a | 3 | 3 → 2 | 3 | — |
| 16 | b | 3 | — | 0 | 13 |

### Qadamlarning izohi

1. Matnning 0 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 0 belgisi a bilan teng. Yangi j=1, hozir to‘liq moslik yo‘q.
2. Matnning 1 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 1 belgisi a bilan teng. Yangi j=2, hozir to‘liq moslik yo‘q.
3. Matnning 2 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
4. Matnning 3 indeksi o‘qiladi. Mos kelmagan holatlardan 2 chegaraga qaytdik, matn indeksi esa o‘zgarmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
5. Matnning 4 indeksi o‘qiladi. Mos kelmagan holatlardan 2 chegaraga qaytdik, matn indeksi esa o‘zgarmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
6. Matnning 5 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi b bilan teng. To‘liq moslik 2 da boshlanadi; keyingi qadam uchun j=0 chegarani saqlaymiz.
7. Matnning 6 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 0 belgisi a bilan teng. Yangi j=1, hozir to‘liq moslik yo‘q.
8. Matnning 7 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 1 belgisi a bilan teng. Yangi j=2, hozir to‘liq moslik yo‘q.
9. Matnning 8 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
10. Matnning 9 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi b bilan teng. To‘liq moslik 6 da boshlanadi; keyingi qadam uchun j=0 chegarani saqlaymiz.
11. Matnning 10 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 0 belgisi a bilan teng. Yangi j=1, hozir to‘liq moslik yo‘q.
12. Matnning 11 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 1 belgisi a bilan teng. Yangi j=2, hozir to‘liq moslik yo‘q.
13. Matnning 12 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
14. Matnning 13 indeksi o‘qiladi. Mos kelmagan holatlardan 2 chegaraga qaytdik, matn indeksi esa o‘zgarmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
15. Matnning 14 indeksi o‘qiladi. Mos kelmagan holatlardan 2 chegaraga qaytdik, matn indeksi esa o‘zgarmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
16. Matnning 15 indeksi o‘qiladi. Mos kelmagan holatlardan 2 chegaraga qaytdik, matn indeksi esa o‘zgarmadi. Namunaning 2 belgisi a bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
17. Matnning 16 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi b bilan teng. To‘liq moslik 13 da boshlanadi; keyingi qadam uchun j=0 chegarani saqlaymiz.

**Yakuniy natija:** `[2, 6, 13]`.


## Misol 3: qo‘lda hisoblash

Matn yoki satr: `abcabcababcabcab`; Namuna: `abcab`.

| i | Belgi | Eski j | Qaytish | Yangi j | Moslik |
| --- | --- | --- | --- | --- | --- |
| 0 | a | 0 | — | 1 | — |
| 1 | b | 1 | — | 2 | — |
| 2 | c | 2 | — | 3 | — |
| 3 | a | 3 | — | 4 | — |
| 4 | b | 4 | — | 2 | 0 |
| 5 | c | 2 | — | 3 | — |
| 6 | a | 3 | — | 4 | — |
| 7 | b | 4 | — | 2 | 3 |
| 8 | a | 2 | 2 → 0 | 1 | — |
| 9 | b | 1 | — | 2 | — |
| 10 | c | 2 | — | 3 | — |
| 11 | a | 3 | — | 4 | — |
| 12 | b | 4 | — | 2 | 8 |
| 13 | c | 2 | — | 3 | — |
| 14 | a | 3 | — | 4 | — |
| 15 | b | 4 | — | 2 | 11 |

### Qadamlarning izohi

1. Matnning 0 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 0 belgisi a bilan teng. Yangi j=1, hozir to‘liq moslik yo‘q.
2. Matnning 1 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 1 belgisi b bilan teng. Yangi j=2, hozir to‘liq moslik yo‘q.
3. Matnning 2 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 2 belgisi c bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
4. Matnning 3 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi a bilan teng. Yangi j=4, hozir to‘liq moslik yo‘q.
5. Matnning 4 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 4 belgisi b bilan teng. To‘liq moslik 0 da boshlanadi; keyingi qadam uchun j=2 chegarani saqlaymiz.
6. Matnning 5 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 2 belgisi c bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
7. Matnning 6 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi a bilan teng. Yangi j=4, hozir to‘liq moslik yo‘q.
8. Matnning 7 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 4 belgisi b bilan teng. To‘liq moslik 3 da boshlanadi; keyingi qadam uchun j=2 chegarani saqlaymiz.
9. Matnning 8 indeksi o‘qiladi. Mos kelmagan holatlardan 0 chegaraga qaytdik, matn indeksi esa o‘zgarmadi. Namunaning 0 belgisi a bilan teng. Yangi j=1, hozir to‘liq moslik yo‘q.
10. Matnning 9 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 1 belgisi b bilan teng. Yangi j=2, hozir to‘liq moslik yo‘q.
11. Matnning 10 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 2 belgisi c bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
12. Matnning 11 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi a bilan teng. Yangi j=4, hozir to‘liq moslik yo‘q.
13. Matnning 12 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 4 belgisi b bilan teng. To‘liq moslik 8 da boshlanadi; keyingi qadam uchun j=2 chegarani saqlaymiz.
14. Matnning 13 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 2 belgisi c bilan teng. Yangi j=3, hozir to‘liq moslik yo‘q.
15. Matnning 14 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 3 belgisi a bilan teng. Yangi j=4, hozir to‘liq moslik yo‘q.
16. Matnning 15 indeksi o‘qiladi. Chegaraga qaytish talab qilinmadi. Namunaning 4 belgisi b bilan teng. To‘liq moslik 11 da boshlanadi; keyingi qadam uchun j=2 chegarani saqlaymiz.

**Yakuniy natija:** `[0, 3, 8, 11]`.
