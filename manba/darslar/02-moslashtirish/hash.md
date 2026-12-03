# Polinomial hash (Polynomial Hash)
## Intuitiv g‘oya va ta’rif
Satrni pozitsiyali sanoq sistemasidagi son kabi talqin qilamiz. Harf kodi pozitsiyasiga mos daraja bilan ko‘paytiriladi. Son juda tez kattalashgani uchun uni modul bo‘yicha saqlaymiz. Natijada oldindan hisoblangan ikkita prefiks qiymati yordamida istalgan bo‘lak imzosini olish mumkin. Bu satrning barcha bo‘laklarini qaytadan o‘qimasdan, interval tengligini doimiy vaqtga yaqin xarajat bilan tekshirish imkonini beradi. Hash ma'lumotni qisqartirgani uchun aniqlik masalasi alohida muhim.

H[0]=0, P[0]=1; H[i+1]=(H[i]B+c_i) mod M va P[i+1]=P[i]B mod M. Yarim ochiq [l,r) interval uchun get(l,r)=(H[r]−H[l]P[r−l]) mod M. Uzunligi turli bo‘lgan satrlarni faqat hash orqali tenglash mumkin emas; avval uzunlikni tekshiramiz. Bu darsdagi kodlar kichik lotin harflarining ASCII qiymatlaridan foydalanadi, shuning uchun nol qiymatli harf mavjud emas. O‘quv laboratoriyasida a=1,b=2 kabi kichik kodlar qo‘llanadi, haqiqiy dasturdagi qiymatlar boshqa bo‘lishi mumkin.
## Psevdokod
```text
H[0]=0; P[0]=1
for i=0..n−1: H[i+1]=(H[i]*B+code(s[i])) mod M; P[i+1]=P[i]*B mod M
get(l,r)=(H[r]−H[l]*P[r−l]) mod M
```
## To‘g‘rilik va kolliziya tahlili
<details><summary>Prefiks formulasi va Mersenne kamaytirish</summary>
H[r] polinomining dastlabki l hadi H[l] ning B^{r−l} ga ko‘paytirilgan ko‘rinishi. Uni ayirishda faqat c_l B^{r−l−1}+...+c_{r−1} qoladi. Modul bo‘yicha tenglik amallar bilan saqlanadi, shuning uchun normallashtirilgan imzo pozitsiyadan mustaqil. Teng bo‘laklar bir xil imzo beradi. Teskarisi shart emas: M ta natijaga M dan ortiq satr xaritalansa, Dirichlet prinsipiga ko‘ra ikki satr bir imzoga ega bo‘ladi. Tub M va tasodifiy bir tekis tanlangan B uchun ikki turli teng uzunlikdagi satr polinomlari farqi nol bo‘lmagan, darajasi d dan oshmaydigan polinom bo‘lsa, maydonda ko‘pi bilan d ta ildizga ega. Kolliziya ehtimoli d/M dan oshmaydi (B tanlanadigan to‘plam kichikroq bo‘lsa maxraj o‘sha hajm). Bu dalil qattiq belgilangan B uchun ehtimollik kafolatini bermaydi.

M=2^61−1 uchun 2^61≡1 (mod M). x ning quyi 61 biti a va qolgan yuqori biti b bo‘lsa, x=a+2^61 b≡a+b. Yana shu usul bilan qiymat kamayadi, oxirida M ga teng yoki katta bo‘lsa M ayriladi. Java 64 bitli long ko‘paytmasi to‘liq 122 bitni sig‘dirmaydi. Math.multiplyHigh musbat operandlar yuqori 64 bitini beradi, oddiy ko‘paytma quyi 64 bitni. Quyi 61 bit lo&M, keyingi bitlar lo>>>61 va hi<<3. Yig‘indi ikki marta kamaytirilganda long chegarasida qoladi. Python katta butun sonlar sabab oddiy % kifoya.
</details>
## Murakkablik va xavfsiz amallar
H va P massivlari O(n) vaqt va xotirada quriladi. Har so‘rov O(1), q so‘rov O(n+q). Ikki modul doimiy koeffitsiyentni ikki baravar oshiradi. Java 10^9 atrofidagi moduldagi ikkita normallashtirilgan qiymat ko‘paytmasi signed long ga sig‘adi; int ga sig‘maydi. 2^61−1 da yuqoridagi maxsus ko‘paytirish kerak. Python int qiymatlari katta bo‘la oladi, modulni har qadamda olish ularning o‘lchami chegarasini saqlaydi. Murakkablik qat'iy so‘z o‘lchamli arifmetikani nazarda tutadi.
## Variantlar va anti-hash
Ikki moduldagi imzolar juftlik bo‘lib saqlanadi. Ikkala modulda ham teng bo‘lishi soxta mosliklarni kamaytirishi mumkin, ammo mustaqil tasodifiy asoslar ishlatilmasa ehtimollarni shunchaki ko‘paytirish isbotlanmagan. Anti-hash testlar bir xil harflar, uzun takrorlar, navbatma-navbat belgilar, sun'iy kichik modulda topilgan kolliziya va chegaraviy arifmetik qiymatlarni qamrashi kerak. Masalan B=3,M=7, a=1,b=2,c=3 bo‘lsa `aa` hashi 4, `cb` hashi 11 mod 7=4. Teng uzunlik ham kolliziyani yo‘qotmaydi. Shu misolni laboratoriyada ko‘rish mumkin. Real dasturlardagi katta modullarda xuddi shu satrlar kolliziya bermasligi tabiiy.

Teskari satr hashidan palindromni tekshirish, segment daraxtida harf yangilanganda interval hashini olish, LCP uchun ikkilik qidiruv — barchasi bir formulaga tayangan variantlar. Aniq natija talab qilinganda KMP, Z, suffiks massiv kabi deterministik muqobil yoki bevosita tasdiqlash kerak.
## Tuzoqlar
- H[r]−H[l] emas, H[l]B^{r−l} ni ayiring.
- Uzunlikni tekshirmasdan imzolarni tenglashtirmang.
- Java da int ko‘paytmasini keyin long ga aylantirish kech; oldindan long kerak.
- Fixed B uchun kolliziya ehtimolini kafolatlangan raqam deb yozmang.
- Mersenne modulida 122 bit ko‘paytmani oddiy long bilan to‘liq saqlab bo‘lmaydi.
## Olimpiada patternlari
- O‘zgarmas satr va ko‘p tenglik so‘rovlari: prefiks hash.
- Dinamik belgilar: segment daraxti bilan hash birlashtirish.
- Satrning oldinga va teskari imzolari: palindrom so‘rovlari.
- LCP va leksikografik taqqoslash: hash bilan binary search.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `aacbaabaacbaabcb`; Asos: `3`; Modul: `7`; Oyna uzunligi: `2`.

| l | r | Bo‘lak | H[l] | H[r] | P[k] | Hash |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 2 | aa | 0 | 4 | 2 | 4 |
| 1 | 3 | ac | 1 | 1 | 2 | 6 |
| 2 | 4 | cb | 4 | 5 | 2 | 4 |
| 3 | 5 | ba | 1 | 2 | 2 | 0 |
| 4 | 6 | aa | 5 | 0 | 2 | 4 |
| 5 | 7 | ab | 2 | 2 | 2 | 5 |
| 6 | 8 | ba | 0 | 0 | 2 | 0 |
| 7 | 9 | aa | 2 | 1 | 2 | 4 |
| 8 | 10 | ac | 0 | 6 | 2 | 6 |
| 9 | 11 | cb | 1 | 6 | 2 | 4 |
| 10 | 12 | ba | 6 | 5 | 2 | 0 |
| 11 | 13 | aa | 6 | 2 | 2 | 4 |
| 12 | 14 | ab | 5 | 1 | 2 | 5 |
| 13 | 15 | bc | 2 | 6 | 2 | 2 |
| 14 | 16 | cb | 1 | 6 | 2 | 4 |

### Qadamlarning izohi

1. H[2]=4 dan H[0]=0 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 4. Ushbu imzo hozirgacha bu jadvalda uchramadi.
2. H[3]=1 dan H[1]=1 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 6. Ushbu imzo hozirgacha bu jadvalda uchramadi.
3. H[4]=5 dan H[2]=4 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 4. Oldingi aa oynasi ham shu imzoni olgan, lekin belgilar farqli: kolliziya aniq ko‘rindi.
4. H[5]=2 dan H[3]=1 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 0. Ushbu imzo hozirgacha bu jadvalda uchramadi.
5. H[6]=0 dan H[4]=5 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 4. Oldingi cb oynasi ham shu imzoni olgan, lekin belgilar farqli: kolliziya aniq ko‘rindi.
6. H[7]=2 dan H[5]=2 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 5. Ushbu imzo hozirgacha bu jadvalda uchramadi.
7. H[8]=0 dan H[6]=0 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 0. Oldingi teng imzo aynan shu satrga tegishli.
8. H[9]=1 dan H[7]=2 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 4. Oldingi teng imzo aynan shu satrga tegishli.
9. H[10]=6 dan H[8]=0 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 6. Oldingi teng imzo aynan shu satrga tegishli.
10. H[11]=6 dan H[9]=1 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 4. Oldingi aa oynasi ham shu imzoni olgan, lekin belgilar farqli: kolliziya aniq ko‘rindi.
11. H[12]=5 dan H[10]=6 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 0. Oldingi teng imzo aynan shu satrga tegishli.
12. H[13]=2 dan H[11]=6 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 4. Oldingi cb oynasi ham shu imzoni olgan, lekin belgilar farqli: kolliziya aniq ko‘rindi.
13. H[14]=1 dan H[12]=5 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 5. Oldingi teng imzo aynan shu satrga tegishli.
14. H[15]=6 dan H[13]=2 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 2. Ushbu imzo hozirgacha bu jadvalda uchramadi.
15. H[16]=6 dan H[14]=1 ning B^2=2 ga ko‘paytmasini ayiramiz. Modul 7 bo‘yicha normallashgan imzo 4. Oldingi aa oynasi ham shu imzoni olgan, lekin belgilar farqli: kolliziya aniq ko‘rindi.

**Yakuniy natija:** `[4, 6, 4, 0, 4, 5, 0, 4, 6, 4, 0, 4, 5, 2, 4]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `abacabababaacaba`; Asos: `31`; Modul: `1000003`; Oyna uzunligi: `3`.

| l | r | Bo‘lak | H[l] | H[r] | P[k] | Hash |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 3 | aba | 0 | 1024 | 29791 | 1024 |
| 1 | 4 | bac | 1 | 31747 | 29791 | 1956 |
| 2 | 5 | aca | 33 | 984158 | 29791 | 1055 |
| 3 | 6 | cab | 1024 | 508810 | 29791 | 2916 |
| 4 | 7 | aba | 31747 | 773066 | 29791 | 1024 |
| 5 | 8 | bab | 984158 | 964979 | 29791 | 1955 |
| 6 | 9 | aba | 508810 | 914263 | 29791 | 1024 |
| 7 | 10 | bab | 773066 | 342071 | 29791 | 1955 |
| 8 | 11 | aba | 964979 | 604172 | 29791 | 1024 |
| 9 | 12 | baa | 914263 | 729279 | 29791 | 1954 |
| 10 | 13 | aac | 342071 | 607586 | 29791 | 995 |
| 11 | 14 | aca | 604172 | 835113 | 29791 | 1055 |
| 12 | 15 | cab | 729279 | 888430 | 29791 | 2916 |
| 13 | 16 | aba | 607586 | 541250 | 29791 | 1024 |

### Qadamlarning izohi

1. H[3]=1024 dan H[0]=0 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1024. Ushbu imzo hozirgacha bu jadvalda uchramadi.
2. H[4]=31747 dan H[1]=1 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1956. Ushbu imzo hozirgacha bu jadvalda uchramadi.
3. H[5]=984158 dan H[2]=33 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1055. Ushbu imzo hozirgacha bu jadvalda uchramadi.
4. H[6]=508810 dan H[3]=1024 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 2916. Ushbu imzo hozirgacha bu jadvalda uchramadi.
5. H[7]=773066 dan H[4]=31747 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1024. Oldingi teng imzo aynan shu satrga tegishli.
6. H[8]=964979 dan H[5]=984158 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1955. Ushbu imzo hozirgacha bu jadvalda uchramadi.
7. H[9]=914263 dan H[6]=508810 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1024. Oldingi teng imzo aynan shu satrga tegishli.
8. H[10]=342071 dan H[7]=773066 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1955. Oldingi teng imzo aynan shu satrga tegishli.
9. H[11]=604172 dan H[8]=964979 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1024. Oldingi teng imzo aynan shu satrga tegishli.
10. H[12]=729279 dan H[9]=914263 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1954. Ushbu imzo hozirgacha bu jadvalda uchramadi.
11. H[13]=607586 dan H[10]=342071 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 995. Ushbu imzo hozirgacha bu jadvalda uchramadi.
12. H[14]=835113 dan H[11]=604172 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1055. Oldingi teng imzo aynan shu satrga tegishli.
13. H[15]=888430 dan H[12]=729279 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 2916. Oldingi teng imzo aynan shu satrga tegishli.
14. H[16]=541250 dan H[13]=607586 ning B^3=29791 ga ko‘paytmasini ayiramiz. Modul 1000003 bo‘yicha normallashgan imzo 1024. Oldingi teng imzo aynan shu satrga tegishli.

**Yakuniy natija:** `[1024, 1956, 1055, 2916, 1024, 1955, 1024, 1955, 1024, 1954, 995, 1055, 2916, 1024]`.


## Misol 3: qo‘lda hisoblash

Matn yoki satr: `aaaaabaaaaacaaaaa`; Asos: `5`; Modul: `97`; Oyna uzunligi: `4`.

| l | r | Bo‘lak | H[l] | H[r] | P[k] | Hash |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 4 | aaaa | 0 | 59 | 43 | 59 |
| 1 | 5 | aaaa | 1 | 5 | 43 | 59 |
| 2 | 6 | aaab | 6 | 27 | 43 | 60 |
| 3 | 7 | aaba | 31 | 39 | 43 | 64 |
| 4 | 8 | abaa | 59 | 2 | 43 | 84 |
| 5 | 9 | baaa | 5 | 11 | 43 | 87 |
| 6 | 10 | aaaa | 27 | 56 | 43 | 59 |
| 7 | 11 | aaaa | 39 | 87 | 43 | 59 |
| 8 | 12 | aaac | 2 | 50 | 43 | 61 |
| 9 | 13 | aaca | 11 | 57 | 43 | 69 |
| 10 | 14 | acaa | 56 | 92 | 43 | 12 |
| 11 | 15 | caaa | 87 | 73 | 43 | 18 |
| 12 | 16 | aaaa | 50 | 75 | 43 | 59 |
| 13 | 17 | aaaa | 57 | 85 | 43 | 59 |

### Qadamlarning izohi

1. H[4]=59 dan H[0]=0 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 59. Ushbu imzo hozirgacha bu jadvalda uchramadi.
2. H[5]=5 dan H[1]=1 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 59. Oldingi teng imzo aynan shu satrga tegishli.
3. H[6]=27 dan H[2]=6 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 60. Ushbu imzo hozirgacha bu jadvalda uchramadi.
4. H[7]=39 dan H[3]=31 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 64. Ushbu imzo hozirgacha bu jadvalda uchramadi.
5. H[8]=2 dan H[4]=59 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 84. Ushbu imzo hozirgacha bu jadvalda uchramadi.
6. H[9]=11 dan H[5]=5 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 87. Ushbu imzo hozirgacha bu jadvalda uchramadi.
7. H[10]=56 dan H[6]=27 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 59. Oldingi teng imzo aynan shu satrga tegishli.
8. H[11]=87 dan H[7]=39 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 59. Oldingi teng imzo aynan shu satrga tegishli.
9. H[12]=50 dan H[8]=2 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 61. Ushbu imzo hozirgacha bu jadvalda uchramadi.
10. H[13]=57 dan H[9]=11 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 69. Ushbu imzo hozirgacha bu jadvalda uchramadi.
11. H[14]=92 dan H[10]=56 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 12. Ushbu imzo hozirgacha bu jadvalda uchramadi.
12. H[15]=73 dan H[11]=87 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 18. Ushbu imzo hozirgacha bu jadvalda uchramadi.
13. H[16]=75 dan H[12]=50 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 59. Oldingi teng imzo aynan shu satrga tegishli.
14. H[17]=85 dan H[13]=57 ning B^4=43 ga ko‘paytmasini ayiramiz. Modul 97 bo‘yicha normallashgan imzo 59. Oldingi teng imzo aynan shu satrga tegishli.

**Yakuniy natija:** `[59, 59, 60, 64, 84, 87, 59, 59, 61, 69, 12, 18, 59, 59]`.
