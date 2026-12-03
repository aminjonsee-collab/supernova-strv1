# FFT va NTT orqali joker belgili moslashtirish
## Intuitiv g‘oya va ta’rif
Namuna p ichidagi savol belgisi har qanday bitta harfga mos keladi. Har siljishda barcha oddiy belgilarni tekshirish O(nm) vaqt. Konvolyutsiya orqali barcha siljishlar uchun bir vaqtning o‘zida sonli xato yig‘indisini hisoblash mumkin. Harflarni a=1,...,z=26 deb kodlaymiz, p dagi joker uchun y=0 va w=0, qolgan joyda y=harf kodi, w=1. i boshlanish uchun E_i=Σ w_j(x_{i+j}−y_j)². Hadlar manfiy emas, shuning uchun E_i=0 aynan barcha oddiy belgilar mos kelganda. Joker joylari yig‘indiga nol hissa qo‘shadi. Bu Hamming masofasining o‘zi emas, ammo nol sharti bir xil aniq moslikni beradi.

Konvolyutsiya (convolution) C[k]=Σ A[t]B[k−t], indekslar massivdan tashqarida bo‘lsa nol. Namuna massivlarini teskari aylantirib, siljishga bog‘liq hadlarni konvolyutsiya orqali olamiz. U=conv(x²,reverse(w)), V=conv(x,reverse(y)), Z=Σ y². Chunki y jokerda nol, w*y=y. E_i=U[i+m−1]−2V[i+m−1]+Z. Faqat ikkita konvolyutsiya zarur. N eng kichik ikki darajasi bo‘lib n+m−1 dan kichik emas, shunda chiziqli konvolyutsiya siklik aralashuvsiz hisoblanadi.
## Psevdokod
```text
x ← matn kodlari; y ← namuna kodlari (joker=0); w ← y!=0
U ← conv(x*x, reverse(w)); V ← conv(x, reverse(y)); Z ← sum(y*y)
for i=0..n−m: if U[i+m−1]−2V[i+m−1]+Z=0: i ni yoz
```
## Matematik isbot
<details><summary>Konvolyutsiya, FFT va modular NTT</summary>
Kvadratni ochamiz: E_i=Σ w_j x_{i+j}² − 2Σ x_{i+j}y_j + Σ y_j². Konvolyutsiyada k=i+m−1 va t=i+j bo‘lsa, ikkinchi indeks k−t=m−1−j, ya'ni teskari namunaning aynan j ga mos joyi. Demak U va V formulalari to‘g‘ri. Barcha hadlar kvadrat va w nol yoki bir, shuning uchun nol xato yig‘indisi barcha shartlarning bajarilishiga ekvivalent.

FFT (Fast Fourier Transform) polinomning N ta birlik ildizidagi qiymatini O(N log N) da topadi. Agar ω primitive N-darajali ildiz bo‘lsa, A(ω^k)=Σ a_j ω^{kj}. Juft va toq j larni ajratamiz: A(ω^k)=A_even(ω^{2k})+ω^k A_odd(ω^{2k}). k+N/2 uchun ikkinchi had ishorasi almashadi, chunki ω^{N/2}=−1. Shu sabab N o‘lchamli hisob ikkita N/2 o‘lchamli hisob va O(N) butterfly amallaridan tuziladi; T(N)=2T(N/2)+O(N)=O(N log N). Polinom ko‘paytmasi qiymatlarda nuqtama-nuqta ko‘paytirish; teskari transform ω^{-1} va N ga bo‘lish orqali koeffitsiyentlarni qaytaradi. Bu ortogonallik Σ ω^{kj} yig‘indisi j nol modulo N bo‘lsa N, aks holda geometrik progressiya sabab nol ekanidan keladi.

Kompleks FFT suzuvchi nuqtali arifmetika ishlatadi, shuning uchun butun koeffitsiyentni eng yaqin butunga yaxlitlash kerak. Xato yarimdan oshsa noto‘g‘ri javob chiqishi mumkin. NTT (Number Theoretic Transform) esa tub M modulidagi maydonda ishlaydi. 998244353=119·2^23+1 va primitive ildiz 3, shuning uchun N≤2^23 ikki darajasi uchun ω=3^((M−1)/N) mos ildiz. Teskari transform modular inverslardan foydalanadi. Har E_i≤625m; m≤100000 bo‘lsa E_i<M. Demak modular nol aynan butun nolni bildiradi, NTT varianti ushbu chegaralarda aniq. Agar m juda katta bo‘lsa, bir nechta modul yoki boshqa chegaralash kerak.
</details>
## Murakkablik va variantlar
Har konvolyutsiya ikkita oldinga va bitta teskari transform talab qiladi. Ikki konvolyutsiya O(N log N) vaqt va O(N) xotira. Python ning kompleks va modular sikllari katta N da sekinlashishi mumkin; Java primitiv double yoki long massivlari bilan odatda kamroq obyekt yaratadi. FFT algoritmi o‘quv namunasi, katta sonli koeffitsiyentlar uchun aniqlik alohida sinov talab qiladi. NTT uchun N modulning ildiz tartibidan oshmasligi kerak. Oddiy bir namuna uchun KMP tezroq, faqat joker yoki siljishlar bo‘yicha yig‘indilar kerak bo‘lganda konvolyutsiya kuchli.

Agar aniq Hamming masofasi kerak bo‘lsa, har alifbo belgisi uchun indikator massivlarini konvolyutsiya qilib teng joylar sonini hisoblash mumkin. σ ta konvolyutsiya O(σN log N), joker pozitsiyalari hisobdan chiqariladi. Matnning o‘zida ham joker bo‘lsa, ikkala maskni formulaga kiritish kerak; hozirgi dastur faqat namunadagi jokerlarni qabul qiladi. NTT da ko‘paytmani Java long ga sig‘dirish va manfiy ayirmani normallashtirish muhim.
## Tuzoqlar
- Namunani teskari aylantirmaslik korrelyatsiyani konvolyutsiya bilan adashtiradi.
- Javob indeksi i+m−1, i emas.
- N kamida n+m−1, aks holda siklik aralashuv yuz beradi.
- FFT yaxlitlashni aniq modular hisob bilan bir xil deb qabul qilmang.
- Jokerga nol kod berilganda w maski ham zarur; faqat y=0 yetarli emas.
## Olimpiada patternlari
- Uzun wildcard namuna: ikkita konvolyutsiya bilan kvadrat xato.
- Barcha siljishlar uchun Hamming masofasi: indikator konvolyutsiyalari.
- Aniq modular javob: NTT va koeffitsiyent chegarasi.
- Qisqa wildcard namuna: Shift-And bilan tezlikni taqqoslang.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `abacabababaacaba`; Namuna: `a?a`.

| i | Koeffitsiyent | Oyna | U | V | Z | E |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 2 | aba | 2 | 2 | 2 | 0 |
| 1 | 3 | bac | 13 | 5 | 2 | 5 |
| 2 | 4 | aca | 2 | 2 | 2 | 0 |
| 3 | 5 | cab | 13 | 5 | 2 | 5 |
| 4 | 6 | aba | 2 | 2 | 2 | 0 |
| 5 | 7 | bab | 8 | 4 | 2 | 2 |
| 6 | 8 | aba | 2 | 2 | 2 | 0 |
| 7 | 9 | bab | 8 | 4 | 2 | 2 |
| 8 | 10 | aba | 2 | 2 | 2 | 0 |
| 9 | 11 | baa | 5 | 3 | 2 | 1 |
| 10 | 12 | aac | 10 | 4 | 2 | 4 |
| 11 | 13 | aca | 2 | 2 | 2 | 0 |
| 12 | 14 | cab | 13 | 5 | 2 | 5 |
| 13 | 15 | aba | 2 | 2 | 2 | 0 |

### Qadamlarning izohi

1. Siljish 0 uchun teskari namuna konvolyutsiyasi 2 koeffitsiyentini olamiz. U=2 matn kvadratlari, V=2 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=0. Barcha oddiy belgilar mos, shu sabab kvadrat xato nol.
2. Siljish 1 uchun teskari namuna konvolyutsiyasi 3 koeffitsiyentini olamiz. U=13 matn kvadratlari, V=5 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=5. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
3. Siljish 2 uchun teskari namuna konvolyutsiyasi 4 koeffitsiyentini olamiz. U=2 matn kvadratlari, V=2 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=0. Barcha oddiy belgilar mos, shu sabab kvadrat xato nol.
4. Siljish 3 uchun teskari namuna konvolyutsiyasi 5 koeffitsiyentini olamiz. U=13 matn kvadratlari, V=5 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=5. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
5. Siljish 4 uchun teskari namuna konvolyutsiyasi 6 koeffitsiyentini olamiz. U=2 matn kvadratlari, V=2 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=0. Barcha oddiy belgilar mos, shu sabab kvadrat xato nol.
6. Siljish 5 uchun teskari namuna konvolyutsiyasi 7 koeffitsiyentini olamiz. U=8 matn kvadratlari, V=4 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=2. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
7. Siljish 6 uchun teskari namuna konvolyutsiyasi 8 koeffitsiyentini olamiz. U=2 matn kvadratlari, V=2 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=0. Barcha oddiy belgilar mos, shu sabab kvadrat xato nol.
8. Siljish 7 uchun teskari namuna konvolyutsiyasi 9 koeffitsiyentini olamiz. U=8 matn kvadratlari, V=4 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=2. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
9. Siljish 8 uchun teskari namuna konvolyutsiyasi 10 koeffitsiyentini olamiz. U=2 matn kvadratlari, V=2 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=0. Barcha oddiy belgilar mos, shu sabab kvadrat xato nol.
10. Siljish 9 uchun teskari namuna konvolyutsiyasi 11 koeffitsiyentini olamiz. U=5 matn kvadratlari, V=3 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=1. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
11. Siljish 10 uchun teskari namuna konvolyutsiyasi 12 koeffitsiyentini olamiz. U=10 matn kvadratlari, V=4 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=4. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
12. Siljish 11 uchun teskari namuna konvolyutsiyasi 13 koeffitsiyentini olamiz. U=2 matn kvadratlari, V=2 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=0. Barcha oddiy belgilar mos, shu sabab kvadrat xato nol.
13. Siljish 12 uchun teskari namuna konvolyutsiyasi 14 koeffitsiyentini olamiz. U=13 matn kvadratlari, V=5 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=5. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
14. Siljish 13 uchun teskari namuna konvolyutsiyasi 15 koeffitsiyentini olamiz. U=2 matn kvadratlari, V=2 mos pozitsiyalar ko‘paytmalari, Z=2 o‘zgarmas namuna kvadratlari. E=0. Barcha oddiy belgilar mos, shu sabab kvadrat xato nol.

**Yakuniy natija:** `[0, 2, 4, 6, 8, 11, 13]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `azbzaabzzabzaaaz`; Namuna: `z?b`.

| i | Koeffitsiyent | Oyna | U | V | Z | E |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 2 | azb | 5 | 30 | 680 | 625 |
| 1 | 3 | zbz | 1352 | 728 | 680 | 576 |
| 2 | 4 | bza | 5 | 54 | 680 | 577 |
| 3 | 5 | zaa | 677 | 678 | 680 | 1 |
| 4 | 6 | aab | 5 | 30 | 680 | 625 |
| 5 | 7 | abz | 677 | 78 | 680 | 1201 |
| 6 | 8 | bzz | 680 | 104 | 680 | 1152 |
| 7 | 9 | zza | 677 | 678 | 680 | 1 |
| 8 | 10 | zab | 680 | 680 | 680 | 0 |
| 9 | 11 | abz | 677 | 78 | 680 | 1201 |
| 10 | 12 | bza | 5 | 54 | 680 | 577 |
| 11 | 13 | zaa | 677 | 678 | 680 | 1 |
| 12 | 14 | aaa | 2 | 28 | 680 | 626 |
| 13 | 15 | aaz | 677 | 78 | 680 | 1201 |

### Qadamlarning izohi

1. Siljish 0 uchun teskari namuna konvolyutsiyasi 2 koeffitsiyentini olamiz. U=5 matn kvadratlari, V=30 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=625. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
2. Siljish 1 uchun teskari namuna konvolyutsiyasi 3 koeffitsiyentini olamiz. U=1352 matn kvadratlari, V=728 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=576. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
3. Siljish 2 uchun teskari namuna konvolyutsiyasi 4 koeffitsiyentini olamiz. U=5 matn kvadratlari, V=54 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=577. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
4. Siljish 3 uchun teskari namuna konvolyutsiyasi 5 koeffitsiyentini olamiz. U=677 matn kvadratlari, V=678 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=1. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
5. Siljish 4 uchun teskari namuna konvolyutsiyasi 6 koeffitsiyentini olamiz. U=5 matn kvadratlari, V=30 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=625. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
6. Siljish 5 uchun teskari namuna konvolyutsiyasi 7 koeffitsiyentini olamiz. U=677 matn kvadratlari, V=78 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=1201. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
7. Siljish 6 uchun teskari namuna konvolyutsiyasi 8 koeffitsiyentini olamiz. U=680 matn kvadratlari, V=104 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=1152. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
8. Siljish 7 uchun teskari namuna konvolyutsiyasi 9 koeffitsiyentini olamiz. U=677 matn kvadratlari, V=678 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=1. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
9. Siljish 8 uchun teskari namuna konvolyutsiyasi 10 koeffitsiyentini olamiz. U=680 matn kvadratlari, V=680 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=0. Barcha oddiy belgilar mos, shu sabab kvadrat xato nol.
10. Siljish 9 uchun teskari namuna konvolyutsiyasi 11 koeffitsiyentini olamiz. U=677 matn kvadratlari, V=78 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=1201. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
11. Siljish 10 uchun teskari namuna konvolyutsiyasi 12 koeffitsiyentini olamiz. U=5 matn kvadratlari, V=54 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=577. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
12. Siljish 11 uchun teskari namuna konvolyutsiyasi 13 koeffitsiyentini olamiz. U=677 matn kvadratlari, V=678 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=1. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
13. Siljish 12 uchun teskari namuna konvolyutsiyasi 14 koeffitsiyentini olamiz. U=2 matn kvadratlari, V=28 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=626. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.
14. Siljish 13 uchun teskari namuna konvolyutsiyasi 15 koeffitsiyentini olamiz. U=677 matn kvadratlari, V=78 mos pozitsiyalar ko‘paytmalari, Z=680 o‘zgarmas namuna kvadratlari. E=1201. Kamida bir oddiy belgi farqli; jokerlar yig‘indiga kirmaydi.

**Yakuniy natija:** `[8]`.
