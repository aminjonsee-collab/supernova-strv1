# Rabin–Karp algoritmi
## Intuitiv g‘oya va ta’rif
Har oynaning barcha belgilarini ko‘rish o‘rniga, uni sonli imzo (hash) bilan ifodalash mumkin. Kutubxonadagi kitob raqami kabi, imzo tez solishtiriladi, ammo ikki turli obyekt bir raqamga ega bo‘lish ehtimoli mavjud. Rabin–Karp har bir m uzunlikdagi oynaning polinomial hashini namuna hashi bilan taqqoslaydi. Teng bo‘lmasa, oyna darhol rad etiladi. Teng bo‘lsa, aniq variantda belgilar qayta tekshiriladi. Shu sabab hash kolliziyasi xato javobga emas, qo‘shimcha vaqtga olib keladi.

Satrni c_0,...,c_{m−1} musbat sonlar bilan ifodalaymiz. H=(c_0 B^{m−1}+...+c_{m−1}) mod M. B asos, M modul. Har bir keyingi oynada chapdagi eng katta darajali hadni chiqaramiz, qolganini B ga ko‘paytiramiz, yangi belgini qo‘shamiz. Bitta oynani qayta hisoblash O(m) bo‘lsa, siljitish O(1) arifmetik amal. Prefiks hash varianti barcha intervallar uchun H[r]−H[l]B^{r−l} formulasidan foydalanadi; ikkala yondashuv bir xil polinomni beradi.
## Psevdokod
```text
power ← B^(m−1) mod M; h ← hash(s[:m]); target ← hash(p)
for i = 0..n−m:
    if h=target va s[i:i+m]=p: i ni yoz
    if i+m<n:
        h ← ((h−code(s[i])*power) * B + code(s[i+m])) mod M
```
## To‘g‘rilik isboti
<details><summary>Hash oynasi va aniq tasdiqlash</summary>
Boshlang‘ich oynaning hashi ta'rif bo‘yicha hisoblanadi. i oynasi uchun invariant h=Σ c_{i+j}B^{m−1−j} mod M. Eng chap had c_i B^{m−1} ni ayirsak, qolgan j=1..m−1 hadlar qoladi. B ga ko‘paytirish ularni keyingi oynaning yuqori darajalariga ko‘chiradi; yangi c_{i+m} doimiy hadni beradi. Natija aynan i+1 oynaning hashi, demak induksiya barcha oynalar uchun ishlaydi. Bir xil belgilar ketma-ketligi har doim bir xil polinom qiymatini beradi, shuning uchun hash farqi aniq moslikni rad etish uchun yetarli. Hash teng bo‘lsa, asl belgilarni tekshirish tenglikning zarur va yetarli shartidir. Demak haqiqiy mosliklar hech qachon yo‘qolmaydi, soxta hash mosliklari esa chiqarilmaydi.
</details>
## Murakkablik
Birinchi hashlar O(m), n−m+1 ta oynani yangilash O(n). h ta hash nomzodining har birida m gacha belgilar tekshirilsa, umumiy vaqt O(n+m+hm). Eng yomon holatda h=n−m+1, masalan matn va namuna faqat a bo‘lsa, barcha moslik haqiqiy va tasdiqlash qimmat. Kolliziyalar bo‘lsa ham h ortadi. Faqat hash asosida javob beradigan ehtimoliy variant O(n+m), lekin noto‘g‘ri tenglik chiqarishi mumkin. Bitta rolling hash O(1) yordamchi xotira, natija ro‘yxati O(k); prefiks hash varianti O(n+m) xotira. Java ko‘paytmani long da bajarib, avval modulo orqali kamaytirishi zarur; manfiy qoldiqni normallashtirish kerak.
## Variantlar va xavf
Ikki modul ishlatilganda ikkala imzo bir vaqtda teng bo‘lishi kerak. Bu ko‘pincha soxta nomzodlarni kamaytiradi, ammo belgilangan asos va modullar uchun nol xavf kafolati bermaydi. Ishonchli aniq javob uchun bevosita tasdiqlashni saqlaymiz. Bitta p uchun KMP ning O(n+m) deterministik kafolati kuchliroq. Rabin–Karp ko‘p teng uzunlikdagi namunalar uchun qulay: har namuna hashini xaritaga joylab, oyna hashini bir marta qidirish mumkin. Bir xil hashga ega bir nechta namunani ro‘yxatda saqlang va har birini tekshiring.

Hashning boshqa ishlatilishi: takrorlanuvchi uzunligi L bo‘lgan qism satrni aniqlash, barcha oynalar hashini set ga qo‘yish. Uzunlik bo‘yicha binary search bilan eng uzun takroriy bo‘lakni izlash mumkin. Bunday algoritmda kolliziya predicate to‘g‘riligiga zarar yetkazadi; deterministik suffiks massiv va LCP muqobil. Rolling hash faqat bitta o‘lchamli oyna uchun eng tejamkor; tasodifiy interval so‘rovlari bo‘lsa prefiks massiv qurish yaxshiroq.
## Tuzoqlar
- Chap belgini chiqarishda daraja m−1, prefiks kesishda esa r−l.
- Java da qoldiq manfiy bo‘lishi mumkin; M qo‘shib normallashtiring.
- m>n bo‘lsa birinchi oynani qurishga urinmang.
- Hash tengligini mutlaq satr tengligi deb qabul qilmang.
- Tasdiqlash qo‘shilganda eng yomon vaqt chiziqli deb yozmang.
## Olimpiada patternlari
- Bir xil uzunlikdagi ko‘p namuna: hash to‘plami va tasdiqlash.
- Har oynani tez solishtirish: rolling hash.
- Bitta p, qat’iy vaqt kafolati: KMP yoki Z.
- Ko‘plab interval so‘rovlari: prefiks hash keyingi dars.

## Nomzodlar sonini oldindan baholash

Masala cheklovida matn ikki yuz ming, namuna yuz ming belgidan iborat bo‘lsa, nafaqat hashni hisoblash, balki tasdiqlash narxini ham alohida hisoblang. Matn va namuna bir xil takroriy harfdan iborat holatda yuz mingdan ortiq haqiqiy moslik bor; har birini belgilar orqali to‘liq tekshirish o‘n milliard atrofida belgi taqqoslashiga olib keladi. Hash kolliziyasi bo‘lmasa ham bu muammo yo‘qolmaydi. Agar faqat bitta namuna berilgan bo‘lsa, deterministik KMP ushbu takrorlardan foydalana oladi va shu sabab yaxshi tanlov. Agar ko‘p teng uzunlikdagi namunalar berilgan bo‘lsa, hash orqali barcha oynalar uchun nomzodlar ro‘yxatini kichraytirish foydali. Bunda bir xil namunalar necha marta berilganini ham alohida sanash talab qilinishi mumkin. Masala natijasida indekslar, namuna identifikatorlari yoki faqat son kerakligi algoritmning chiqish xotirasini o‘zgartiradi. Laboratoriyada kichik modul bilan bir necha kolliziya yuzaga kelishi mumkin, shuning uchun natijadagi aniq moslikni hash nomzodlari soni bilan taqqoslang.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `aacbaabaacbaabcb`; Namuna: `aa`; Asos: `3`; Modul: `7`.

| i | Oyna | Hash | Namuna | Qabul |
| --- | --- | --- | --- | --- |
| 0 | aa | 4 | 4 | Ha |
| 1 | ac | 6 | 4 | Yo‘q |
| 2 | cb | 4 | 4 | Yo‘q |
| 3 | ba | 0 | 4 | Yo‘q |
| 4 | aa | 4 | 4 | Ha |
| 5 | ab | 5 | 4 | Yo‘q |
| 6 | ba | 0 | 4 | Yo‘q |
| 7 | aa | 4 | 4 | Ha |
| 8 | ac | 6 | 4 | Yo‘q |
| 9 | cb | 4 | 4 | Yo‘q |
| 10 | ba | 0 | 4 | Yo‘q |
| 11 | aa | 4 | 4 | Ha |
| 12 | ab | 5 | 4 | Yo‘q |
| 13 | bc | 2 | 4 | Yo‘q |
| 14 | cb | 4 | 4 | Yo‘q |

### Qadamlarning izohi

1. Hashlar 4 ga teng. Asl belgilarni ham solishtirdik: aa aynan aa. Shuning uchun 0 haqiqiy boshlanish, uni javobga qo‘shamiz.
2. Oyna ac hashi 6, namunaniki 4. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
3. Hashlar 4 ga teng, ammo cb va aa turli satrlar. Bu kolliziya; qo‘shimcha aniq tekshiruv noto‘g‘ri moslikni chiqarib tashlaydi.
4. Oyna ba hashi 0, namunaniki 4. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
5. Hashlar 4 ga teng. Asl belgilarni ham solishtirdik: aa aynan aa. Shuning uchun 4 haqiqiy boshlanish, uni javobga qo‘shamiz.
6. Oyna ab hashi 5, namunaniki 4. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
7. Oyna ba hashi 0, namunaniki 4. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
8. Hashlar 4 ga teng. Asl belgilarni ham solishtirdik: aa aynan aa. Shuning uchun 7 haqiqiy boshlanish, uni javobga qo‘shamiz.
9. Oyna ac hashi 6, namunaniki 4. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
10. Hashlar 4 ga teng, ammo cb va aa turli satrlar. Bu kolliziya; qo‘shimcha aniq tekshiruv noto‘g‘ri moslikni chiqarib tashlaydi.
11. Oyna ba hashi 0, namunaniki 4. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
12. Hashlar 4 ga teng. Asl belgilarni ham solishtirdik: aa aynan aa. Shuning uchun 11 haqiqiy boshlanish, uni javobga qo‘shamiz.
13. Oyna ab hashi 5, namunaniki 4. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
14. Oyna bc hashi 2, namunaniki 4. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
15. Hashlar 4 ga teng, ammo cb va aa turli satrlar. Bu kolliziya; qo‘shimcha aniq tekshiruv noto‘g‘ri moslikni chiqarib tashlaydi.

**Yakuniy natija:** `[0, 4, 7, 11]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `ababababacabababa`; Namuna: `aba`; Asos: `31`; Modul: `1000003`.

| i | Oyna | Hash | Namuna | Qabul |
| --- | --- | --- | --- | --- |
| 0 | aba | 1024 | 1024 | Ha |
| 1 | bab | 1955 | 1024 | Yo‘q |
| 2 | aba | 1024 | 1024 | Ha |
| 3 | bab | 1955 | 1024 | Yo‘q |
| 4 | aba | 1024 | 1024 | Ha |
| 5 | bab | 1955 | 1024 | Yo‘q |
| 6 | aba | 1024 | 1024 | Ha |
| 7 | bac | 1956 | 1024 | Yo‘q |
| 8 | aca | 1055 | 1024 | Yo‘q |
| 9 | cab | 2916 | 1024 | Yo‘q |
| 10 | aba | 1024 | 1024 | Ha |
| 11 | bab | 1955 | 1024 | Yo‘q |
| 12 | aba | 1024 | 1024 | Ha |
| 13 | bab | 1955 | 1024 | Yo‘q |
| 14 | aba | 1024 | 1024 | Ha |

### Qadamlarning izohi

1. Hashlar 1024 ga teng. Asl belgilarni ham solishtirdik: aba aynan aba. Shuning uchun 0 haqiqiy boshlanish, uni javobga qo‘shamiz.
2. Oyna bab hashi 1955, namunaniki 1024. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
3. Hashlar 1024 ga teng. Asl belgilarni ham solishtirdik: aba aynan aba. Shuning uchun 2 haqiqiy boshlanish, uni javobga qo‘shamiz.
4. Oyna bab hashi 1955, namunaniki 1024. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
5. Hashlar 1024 ga teng. Asl belgilarni ham solishtirdik: aba aynan aba. Shuning uchun 4 haqiqiy boshlanish, uni javobga qo‘shamiz.
6. Oyna bab hashi 1955, namunaniki 1024. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
7. Hashlar 1024 ga teng. Asl belgilarni ham solishtirdik: aba aynan aba. Shuning uchun 6 haqiqiy boshlanish, uni javobga qo‘shamiz.
8. Oyna bac hashi 1956, namunaniki 1024. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
9. Oyna aca hashi 1055, namunaniki 1024. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
10. Oyna cab hashi 2916, namunaniki 1024. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
11. Hashlar 1024 ga teng. Asl belgilarni ham solishtirdik: aba aynan aba. Shuning uchun 10 haqiqiy boshlanish, uni javobga qo‘shamiz.
12. Oyna bab hashi 1955, namunaniki 1024. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
13. Hashlar 1024 ga teng. Asl belgilarni ham solishtirdik: aba aynan aba. Shuning uchun 12 haqiqiy boshlanish, uni javobga qo‘shamiz.
14. Oyna bab hashi 1955, namunaniki 1024. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
15. Hashlar 1024 ga teng. Asl belgilarni ham solishtirdik: aba aynan aba. Shuning uchun 14 haqiqiy boshlanish, uni javobga qo‘shamiz.

**Yakuniy natija:** `[0, 2, 4, 6, 10, 12, 14]`.


## Misol 3: qo‘lda hisoblash

Matn yoki satr: `aaaaaaaabaaaaaab`; Namuna: `aaab`; Asos: `3`; Modul: `11`.

| i | Oyna | Hash | Namuna | Qabul |
| --- | --- | --- | --- | --- |
| 0 | aaaa | 7 | 8 | Yo‘q |
| 1 | aaaa | 7 | 8 | Yo‘q |
| 2 | aaaa | 7 | 8 | Yo‘q |
| 3 | aaaa | 7 | 8 | Yo‘q |
| 4 | aaaa | 7 | 8 | Yo‘q |
| 5 | aaab | 8 | 8 | Ha |
| 6 | aaba | 10 | 8 | Yo‘q |
| 7 | abaa | 5 | 8 | Yo‘q |
| 8 | baaa | 1 | 8 | Yo‘q |
| 9 | aaaa | 7 | 8 | Yo‘q |
| 10 | aaaa | 7 | 8 | Yo‘q |
| 11 | aaaa | 7 | 8 | Yo‘q |
| 12 | aaab | 8 | 8 | Ha |

### Qadamlarning izohi

1. Oyna aaaa hashi 7, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
2. Oyna aaaa hashi 7, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
3. Oyna aaaa hashi 7, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
4. Oyna aaaa hashi 7, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
5. Oyna aaaa hashi 7, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
6. Hashlar 8 ga teng. Asl belgilarni ham solishtirdik: aaab aynan aaab. Shuning uchun 5 haqiqiy boshlanish, uni javobga qo‘shamiz.
7. Oyna aaba hashi 10, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
8. Oyna abaa hashi 5, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
9. Oyna baaa hashi 1, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
10. Oyna aaaa hashi 7, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
11. Oyna aaaa hashi 7, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
12. Oyna aaaa hashi 7, namunaniki 8. Imzolar farq qilgani sabab belgilarni alohida tekshirish shart emas; teng satrlar doimo teng imzo beradi.
13. Hashlar 8 ga teng. Asl belgilarni ham solishtirdik: aaab aynan aaab. Shuning uchun 12 haqiqiy boshlanish, uni javobga qo‘shamiz.

**Yakuniy natija:** `[5, 12]`.
