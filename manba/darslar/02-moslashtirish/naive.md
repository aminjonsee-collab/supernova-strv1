# Sodda satr qidiruvi (Naive String Matching)
## Intuitiv g‘oya
Uzun kitobda ma'lum so‘zni izlayotganingizni tasavvur qiling. Shaffof qog‘ozga so‘zni yozib, kitobdagi har bir mumkin bo‘lgan boshlanish ustiga qo‘yishingiz mumkin. Qog‘ozdagi birinchi harf matndagi birinchi harfga, ikkinchisi navbatdagi harfga mos kelishi kerak. Bitta harf farq qilsa, bu boshlanish aniq moslik emas. Qog‘ozni bir katak o‘ngga siljiting va yana tekshiring. Sodda qidiruv aynan shunday: oldingi muvaffaqiyatsizlikdan keyingi siljishga deyarli hech qanday ma'lumot olib o‘tilmaydi.

Bu yondashuvni o‘rganishning maqsadi faqat sekin algoritmni bilish emas. KMP va Z-funksiya nimani tejashini tushunish uchun avval aynan qaysi taqqoslashlar takrorlanishini ko‘rish kerak. Sodda usul tekshiruvchi dastur (oracle) sifatida ham foydali: murakkab algoritmni yozganingizda kichik matnlardagi barcha mosliklarni undan mustaqil hisoblay olasiz. Agar ikkala dastur bir xil xato mantig‘idan foydalanmasa, ularning natijalari farqi tezda muammoni ko‘rsatadi.
## Ta’riflar va chegaralar
Matn s uzunligi n, namuna p uzunligi m, namuna bo‘sh emas. Moslik i indeksi uchun 0 ≤ i ≤ n−m hamda har bir 0 ≤ j < m uchun s[i+j]=p[j]. Qism satr uzluksiz bo‘lishi shart. Qism ketma-ketlik esa ayrim belgilarni tashlab ketishga ruxsat beradi; bu dars ikkinchi masalani yechmaydi. Ikkala satrda harflarning tartibi muhim. Natija indekslar ro‘yxati bo‘lib, takrorlangan ko‘rinishlar alohida pozitsiyalarda sanaladi. Agar m>n bo‘lsa, hech qanday boshlanish yo‘q.

Taqqoslashlar sonini hisoblashda birinchi farqli belgi ham bitta taqqoslash hisoblanadi. Mos bo‘lgan to‘liq oynada m marta taqqoslanadi. Farq topilganda qolgan belgilarni tekshirmaymiz: bitta guvoh teng emasligini isbotlaydi. Bunday erta chiqish haqiqiy vaqtni kamaytiradi, ammo eng yomon holat murakkabligini o‘zgartirmaydi. Hamming masofasi variantida farqlar sonini hisoblaymiz, chunki k ta farqqa ruxsat berilishi mumkin; faqat k+1 farq aniqlanganda erta chiqish qonuniy.
## Psevdokod
```text
ans ← bo‘sh ro‘yxat
har i = 0 .. n−m uchun:
    j ← 0
    while j < m va s[i+j] = p[j]: j ← j+1
    agar j = m: ans ga i ni qo‘sh
return ans
```
## To‘g‘rilik isboti
<details><summary>Ichki va tashqi sikl invariantlari</summary>
Ichki sikl boshida namunaning j uzunlikdagi prefiksi matnning i indeksdan boshlanuvchi j belgisi bilan teng. j=0 uchun tenglik bo‘sh ketma-ketliklar sabab rost. Agar navbatdagi belgilar teng bo‘lsa, invariant j+1 uchun saqlanadi. Agar farq qilsa, to‘liq moslik imkonsiz; agar j=m bo‘lsa, barcha m ta tenglik isbotlangan. Shunday qilib ichki sikl aynan mosliklarni qabul qiladi. Tashqi sikl boshlanishida i dan kichik barcha yaroqli pozitsiyalar tekshirilgan va faqat mos kelganlari ro‘yxatga kiritilgan. Ichki sikl ushbu xususiyatni i uchun ham ta'minlaydi. Oxirgi i=n−m dan so‘ng boshqa pozitsiyada m ta belgi sig‘maydi. Demak javob to‘liq va ortiqcha elementga ega emas.

Hamming variantida invariant boshqacha: diff birinchi j belgilar orasidagi farqlar soni. Keyingi taqqoslash bu qiymatni nol yoki birga oshiradi. U hech qachon kamaymaydi, shuning uchun chegaradan oshganda qolgan qismni ko‘rish natijani o‘zgartirmaydi. Aksincha, diff≤k bo‘lib barcha belgilar tekshirilsa, aynan kerakli shart bajariladi. Bu isbot erta to‘xtash qoidasini algoritmdan alohida tekshirishga yordam beradi.
</details>
## Murakkablik va eng yomon holat
Yaroqli boshlanishlar n−m+1 ta. Har birida ko‘pi bilan m ta taqqoslash bo‘ladi. Demak m≤n bo‘lganda aniq yuqori chegara (n−m+1)m; odatda O(nm) deb yoziladi. s faqat a harflaridan iborat, p esa m−1 ta a va oxirida b bo‘lsa, har bir siljishda aynan m ta taqqoslash talab qilinadi, natija esa bo‘sh. Bu yuqori chegara erishiladigan holat. Aksincha, p birinchi harfi s ning hech qaysi harfiga teng bo‘lmasa, har siljishda bir taqqoslash yetadi. Natijani saqlamasak, faqat hisoblagichdan foydalanib yordamchi xotirani doimiy qilish mumkin.

Python kesish amali bilan har oynani ajratib p ga tenglash sodda ko‘rinadi, biroq uzunlikdagi yangi satr yaratish xarajati bor. Java substring ham zamonaviy versiyalarda nusxa yaratishi mumkin. Indeks orqali solishtirish bunday vaqtinchalik obyektlarni chetlab o‘tadi. Kutubxonadagi find yoki indexOf ning aniq ichki algoritmini til standartidan taxmin qilmang; o‘quv tajribasida qo‘lda hisoblangan taqqoslashlar orqali o‘zingizning yechimingizni baholang.
## Variantlar va kengaytmalar
Agar mosliklar soni kerak bo‘lsa, indekslar ro‘yxati o‘rniga hisoblagich yetarli. Faqat birinchi moslik so‘ralsa, tashqi sikl ham erta tugaydi. Bir nechta namunani qidirishda har biri uchun shu algoritmni ishga tushirish mumkin, lekin namunalar jami uzunligi katta bo‘lsa Aho–Corasick kabi usul foydaliroq. Namuna tarkibidagi savol belgisi har qanday harfni anglatadigan variantda tenglik shartiga p[j]=? alternativasi qo‘shiladi. Yulduz belgisini xuddi shu tarzda qo‘shish noto‘g‘ri, chunki u o‘zgaruvchan uzunlikni ifodalashi mumkin.

Hamming masofasi faqat teng uzunlikdagi satrlarni solishtiradi va qo‘shish yoki o‘chirishga ruxsat bermaydi. Bunday amallar kerak bo‘lsa Edit Distance boshqa model. k=0 oddiy qidiruvga qaytadi; k≥m bo‘lsa, barcha sig‘adigan siljishlar yaroqli. Agar masala katta matnda k juda kichik bo‘lgan farqlarni qidirsa, LCP bilan farq joyidan sakrash yoki konvolyutsiya usullarini o‘rganish mumkin.
## Tuzoqlar
- Oxirgi i=n−m pozitsiyasini tashlab ketmang; aynan shu yerda yagona moslik bo‘lishi mumkin.
- Topilganidan keyin i ni m ga oshirmang: `aaaa` ichida `aa` uch marta uchraydi.
- j ni har yangi siljishda noldan boshlang; aks holda tekshirilmagan prefiksni teng deb faraz qilasiz.
- Java shartida avval j<m ni tekshiring; aks holda charAt(m) istisno chiqaradi.
- Hamming masofasini tahrirlash masofasi bilan adashtirmang, teng uzunlik va joylashuv muhim.
## Olimpiada patternlari
- n va m kichik bo‘lsa, barcha siljishlarni tekshirish eng tez yoziladigan aniq yechim.
- Bitta aniq moslik, katta n va m: KMP yoki Z ga o‘tishni o‘ylang.
- Ruxsat etilgan farqlar soni, joker yoki shartli tenglik: sodda tekshiruv keyingi optimal algoritm uchun oracle bo‘ladi.
- Natija sifatida barcha boshlanishlar so‘ralganida ustma-ust mosliklarni saqlash shart.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `abacabababaacaba`; Namuna: `aba`.

| i | Oyna | Mos prefiks | Qabul | Taqqoslash |
| --- | --- | --- | --- | --- |
| 0 | aba | 3 | Ha | 3 |
| 1 | bac | 0 | Yo‘q | 1 |
| 2 | aca | 1 | Yo‘q | 2 |
| 3 | cab | 0 | Yo‘q | 1 |
| 4 | aba | 3 | Ha | 3 |
| 5 | bab | 0 | Yo‘q | 1 |
| 6 | aba | 3 | Ha | 3 |
| 7 | bab | 0 | Yo‘q | 1 |
| 8 | aba | 3 | Ha | 3 |
| 9 | baa | 0 | Yo‘q | 1 |
| 10 | aac | 1 | Yo‘q | 2 |
| 11 | aca | 1 | Yo‘q | 2 |
| 12 | cab | 0 | Yo‘q | 1 |
| 13 | aba | 3 | Ha | 3 |

### Qadamlarning izohi

1. Boshlanish 0: namunaning barcha 3 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 0 indeksini javobga qo‘shamiz.
2. Boshlanish 1: dastlabki 0 ta belgi teng, lekin matndagi 1 indeksda b va namunadagi 0 indeksda a farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
3. Boshlanish 2: dastlabki 1 ta belgi teng, lekin matndagi 3 indeksda c va namunadagi 1 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
4. Boshlanish 3: dastlabki 0 ta belgi teng, lekin matndagi 3 indeksda c va namunadagi 0 indeksda a farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
5. Boshlanish 4: namunaning barcha 3 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 4 indeksini javobga qo‘shamiz.
6. Boshlanish 5: dastlabki 0 ta belgi teng, lekin matndagi 5 indeksda b va namunadagi 0 indeksda a farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
7. Boshlanish 6: namunaning barcha 3 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 6 indeksini javobga qo‘shamiz.
8. Boshlanish 7: dastlabki 0 ta belgi teng, lekin matndagi 7 indeksda b va namunadagi 0 indeksda a farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
9. Boshlanish 8: namunaning barcha 3 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 8 indeksini javobga qo‘shamiz.
10. Boshlanish 9: dastlabki 0 ta belgi teng, lekin matndagi 9 indeksda b va namunadagi 0 indeksda a farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
11. Boshlanish 10: dastlabki 1 ta belgi teng, lekin matndagi 11 indeksda a va namunadagi 1 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
12. Boshlanish 11: dastlabki 1 ta belgi teng, lekin matndagi 12 indeksda c va namunadagi 1 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
13. Boshlanish 12: dastlabki 0 ta belgi teng, lekin matndagi 12 indeksda c va namunadagi 0 indeksda a farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
14. Boshlanish 13: namunaning barcha 3 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 13 indeksini javobga qo‘shamiz.

**Yakuniy natija:** `[0, 4, 6, 8, 13]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `aaaaaaaaaaaaaab`; Namuna: `aaaab`.

| i | Oyna | Mos prefiks | Qabul | Taqqoslash |
| --- | --- | --- | --- | --- |
| 0 | aaaaa | 4 | Yo‘q | 5 |
| 1 | aaaaa | 4 | Yo‘q | 5 |
| 2 | aaaaa | 4 | Yo‘q | 5 |
| 3 | aaaaa | 4 | Yo‘q | 5 |
| 4 | aaaaa | 4 | Yo‘q | 5 |
| 5 | aaaaa | 4 | Yo‘q | 5 |
| 6 | aaaaa | 4 | Yo‘q | 5 |
| 7 | aaaaa | 4 | Yo‘q | 5 |
| 8 | aaaaa | 4 | Yo‘q | 5 |
| 9 | aaaaa | 4 | Yo‘q | 5 |
| 10 | aaaab | 5 | Ha | 5 |

### Qadamlarning izohi

1. Boshlanish 0: dastlabki 4 ta belgi teng, lekin matndagi 4 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
2. Boshlanish 1: dastlabki 4 ta belgi teng, lekin matndagi 5 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
3. Boshlanish 2: dastlabki 4 ta belgi teng, lekin matndagi 6 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
4. Boshlanish 3: dastlabki 4 ta belgi teng, lekin matndagi 7 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
5. Boshlanish 4: dastlabki 4 ta belgi teng, lekin matndagi 8 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
6. Boshlanish 5: dastlabki 4 ta belgi teng, lekin matndagi 9 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
7. Boshlanish 6: dastlabki 4 ta belgi teng, lekin matndagi 10 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
8. Boshlanish 7: dastlabki 4 ta belgi teng, lekin matndagi 11 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
9. Boshlanish 8: dastlabki 4 ta belgi teng, lekin matndagi 12 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
10. Boshlanish 9: dastlabki 4 ta belgi teng, lekin matndagi 13 indeksda a va namunadagi 4 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
11. Boshlanish 10: namunaning barcha 5 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 10 indeksini javobga qo‘shamiz.

**Yakuniy natija:** `[10]`.


## Misol 3: qo‘lda hisoblash

Matn yoki satr: `abcabcabcabcabc`; Namuna: `bca`.

| i | Oyna | Mos prefiks | Qabul | Taqqoslash |
| --- | --- | --- | --- | --- |
| 0 | abc | 0 | Yo‘q | 1 |
| 1 | bca | 3 | Ha | 3 |
| 2 | cab | 0 | Yo‘q | 1 |
| 3 | abc | 0 | Yo‘q | 1 |
| 4 | bca | 3 | Ha | 3 |
| 5 | cab | 0 | Yo‘q | 1 |
| 6 | abc | 0 | Yo‘q | 1 |
| 7 | bca | 3 | Ha | 3 |
| 8 | cab | 0 | Yo‘q | 1 |
| 9 | abc | 0 | Yo‘q | 1 |
| 10 | bca | 3 | Ha | 3 |
| 11 | cab | 0 | Yo‘q | 1 |
| 12 | abc | 0 | Yo‘q | 1 |

### Qadamlarning izohi

1. Boshlanish 0: dastlabki 0 ta belgi teng, lekin matndagi 0 indeksda a va namunadagi 0 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
2. Boshlanish 1: namunaning barcha 3 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 1 indeksini javobga qo‘shamiz.
3. Boshlanish 2: dastlabki 0 ta belgi teng, lekin matndagi 2 indeksda c va namunadagi 0 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
4. Boshlanish 3: dastlabki 0 ta belgi teng, lekin matndagi 3 indeksda a va namunadagi 0 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
5. Boshlanish 4: namunaning barcha 3 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 4 indeksini javobga qo‘shamiz.
6. Boshlanish 5: dastlabki 0 ta belgi teng, lekin matndagi 5 indeksda c va namunadagi 0 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
7. Boshlanish 6: dastlabki 0 ta belgi teng, lekin matndagi 6 indeksda a va namunadagi 0 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
8. Boshlanish 7: namunaning barcha 3 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 7 indeksini javobga qo‘shamiz.
9. Boshlanish 8: dastlabki 0 ta belgi teng, lekin matndagi 8 indeksda c va namunadagi 0 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
10. Boshlanish 9: dastlabki 0 ta belgi teng, lekin matndagi 9 indeksda a va namunadagi 0 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
11. Boshlanish 10: namunaning barcha 3 belgisi mos. Keyingi siljishda bu natijaga tayanmaymiz, chunki ustma-ust kelgan boshqa moslik ham mumkin. 10 indeksini javobga qo‘shamiz.
12. Boshlanish 11: dastlabki 0 ta belgi teng, lekin matndagi 11 indeksda c va namunadagi 0 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.
13. Boshlanish 12: dastlabki 0 ta belgi teng, lekin matndagi 12 indeksda a va namunadagi 0 indeksda b farq qiladi. Keyingi belgilar qanday bo‘lishidan qat’i nazar bu oyna mos emas.

**Yakuniy natija:** `[1, 4, 7, 10]`.
