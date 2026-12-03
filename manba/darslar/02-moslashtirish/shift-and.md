# Bitset bilan Shift-And
## Intuitiv g‘oya va ta’rif
Bir vaqtning o‘zida bir nechta mumkin bo‘lgan namuna boshlanishlarini kuzatish kerak bo‘lsa, ularning har biriga alohida o‘zgaruvchi ajratish o‘rniga bitlardan foydalanamiz. Chiroqlar panelini tasavvur qiling: bit j yoniq bo‘lsa, namunaning j+1 uzunlikdagi prefiksi hozirgi matn belgisi bilan tugaydi. Keyingi harf kelganda barcha yoniq chiroqlar bir katak siljiydi; mos harf bo‘lmagan pozitsiyalar o‘chadi. Bitta bit amali bir nechta holatni parallel yangilaydi.

p uzunligi m>0. mask[c] ning j biti p[j]=c bo‘lsa bir, aks holda nol. D bit to‘plamida j biti p[:j+1] joriy matn suffiksi bo‘lganda bir. D dastlab nol. D=((D<<1)|1)&mask[c]. Siljish oldingi uzunliklarni bittaga uzaytiradi; OR 1 yangi bir belgilik boshlanishni yoqadi; AND esa aynan navbatdagi harfga mos holatlarni saqlaydi. m−1 bit yoqilganida to‘liq moslik topilgan. Savol belgisi har qanday bitta harfga mos bo‘lsa, uning biti barcha mask larga qo‘shiladi.
## Psevdokod
```text
mask[c] ← 0
for j=0..m−1: mask[p[j]] |= 1<<j
D ← 0
for i=0..n−1:
    D ← ((D<<1)|1) & mask[s[i]]
    if D & (1<<(m−1)): i−m+1 ni yoz
```
## To‘g‘rilik isboti
<details><summary>Bit invariantining induksiyasi</summary>
Boshlanishda matn bo‘sh, musbat uzunlikdagi prefiks mos emas, D=0 to‘g‘ri. Yangi c kelganda j=0 holatida bir belgilik moslik aynan p[0]=c bo‘lganda mavjud. OR 1 ushbu nomzodni yaratadi va mask[ c ] ning nolinchi biti uni tasdiqlaydi. j>0 uchun j+1 uzunlikdagi yangi moslik mavjud bo‘lishi uchun oldingi matn oxirida j uzunlikdagi prefiks mos bo‘lishi va p[j]=c bajarilishi zarur ham yetarli. Oldingi D ning j−1 biti siljish orqali j bitga ko‘chadi, AND ikkinchi shartni tekshiradi. Shunday qilib har bit aynan kerakli mantiqiy qiymat. Oxirgi bit to‘liq p ga mos, demak chiqarilgan barcha indekslar to‘g‘ri. Joker masklarga qo‘shilganda tenglik predikati p[j]=c yoki p[j]=? bo‘ladi; isbot o‘zgarishsiz ishlaydi.
</details>
## Murakkablik va uzun bitset
Agar m bitta mashina so‘ziga sig‘sa, har matn belgisi uchun siljish va AND doimiy vaqt. Masklar O(m+σ), qidiruv O(n), xotira O(σ) so‘z va natija. Java long 64 bit, bu darsning birinchi shabloni m≤63 deb cheklaydi, shunda ishora biti haqida chalkashlik kam. Ikkinchi shablonda W=64, w=ceil(m/W) ta so‘zdan iborat massiv ishlatiladi. Past so‘zdagi yuqori bit keyingi so‘zga carry sifatida o'tadi. `old>>>63` unsigned shift orqali aynan nol yoki bir olinadi. Har qadam barcha w so‘zni yangilaydi: O(nw) vaqt, masklar O(σw) xotira. Python katta int siljishi va AND qiymat uzunligiga bog‘liq; m katta bo‘lsa doimiy vaqt deb hisoblamang. Maskni bitma-bit qurishning ham katta butun son xarajati bor, sodda yuqori chegara O(mw).
## Variantlar
Shift-Or qarama-qarshi bit konvensiyasi bilan bir xil g‘oyani ishlatadi. Uni Shift-And formulasiga aralashtirmang. Jokerli moslashtirishda barcha harf masklarida mos bitni qo‘shish KMP dagi tranzitivlik muammosini chetlab o‘tadi, chunki barcha yaroqli uzunliklar alohida saqlanadi. Hamming masofasi uchun D_0,D_1,...,D_k kabi bir nechta bit qatlamlari orqali ruxsat etilgan farqlar hisobini yuritish mumkin; har qatlam mos o'tish yoki oldingi qatlamdan bitta xato bilan o'tishni oladi. Tahrirlash masofasida qo‘shish va o‘chirish ham alohida o‘tishlar talab qiladi, oddiy formula yetmaydi.

Agar namuna uzunligi yuz ming bo‘lsa, n*m/W ham katta bo‘lishi mumkin. Bitta aniq namuna uchun KMP chiziqli va ko‘pincha yaxshiroq. Kichik wildcard namuna uchun Shift-And sodda, uzun wildcard namuna uchun konvolyutsiya usuli maqsadga muvofiq. Bitlarni ekranda katta bitdan kichikka yozsak, chapdagi eng katta bit to‘liq uzunlikka mos, ammo namuna belgilarining tartibi noldan boshlab past bitlarda joylashadi.
## Tuzoqlar
- OR 1 ni unutish yangi boshlanishlar paydo bo‘lmasligiga olib keladi.
- m−1 bit o‘rniga m bitni tekshirish noto‘g‘ri.
- Java `1<<j` int, `1L<<j` long; 64 ga siljish maskalanadi, shuning uchun so‘zlarga bo‘ling.
- Carry ni AND dan keyingi qiymatdan emas, eski D so‘zidan oling.
- Python katta int uchun bit amallari narxi m ga bog‘liq.
## Olimpiada patternlari
- Qisqa namuna, aniq moslik: Shift-And.
- Joker bitta istalgan belgini bildirsa: wildcard mask.
- Bir nechta xatoga ruxsat: bit qatlamlari.
- Juda uzun wildcard namuna: FFT yoki NTT bilan taqqoslang.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `abacabababaacaba`; Namuna: `a?a`.

| i | c | D eski | Siljitish | Mask | D yangi | Qabul |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | a | 000 | 001 | 111 | 001 | Yo‘q |
| 1 | b | 001 | 011 | 010 | 010 | Yo‘q |
| 2 | a | 010 | 101 | 111 | 101 | Ha |
| 3 | c | 101 | 1011 | 010 | 010 | Yo‘q |
| 4 | a | 010 | 101 | 111 | 101 | Ha |
| 5 | b | 101 | 1011 | 010 | 010 | Yo‘q |
| 6 | a | 010 | 101 | 111 | 101 | Ha |
| 7 | b | 101 | 1011 | 010 | 010 | Yo‘q |
| 8 | a | 010 | 101 | 111 | 101 | Ha |
| 9 | b | 101 | 1011 | 010 | 010 | Yo‘q |
| 10 | a | 010 | 101 | 111 | 101 | Ha |
| 11 | a | 101 | 1011 | 111 | 011 | Yo‘q |
| 12 | c | 011 | 111 | 010 | 010 | Yo‘q |
| 13 | a | 010 | 101 | 111 | 101 | Ha |
| 14 | b | 101 | 1011 | 010 | 010 | Yo‘q |
| 15 | a | 010 | 101 | 111 | 101 | Ha |

### Qadamlarning izohi

1. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1. Oxirgi bit nol, to‘liq namuna tugamadi.
2. Belgi b kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 010 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 2. Oxirgi bit nol, to‘liq namuna tugamadi.
3. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 3. Oxirgi bit yoniq, moslik 0 indeksda.
4. Belgi c kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 010 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 2. Oxirgi bit nol, to‘liq namuna tugamadi.
5. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 3. Oxirgi bit yoniq, moslik 2 indeksda.
6. Belgi b kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 010 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 2. Oxirgi bit nol, to‘liq namuna tugamadi.
7. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 3. Oxirgi bit yoniq, moslik 4 indeksda.
8. Belgi b kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 010 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 2. Oxirgi bit nol, to‘liq namuna tugamadi.
9. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 3. Oxirgi bit yoniq, moslik 6 indeksda.
10. Belgi b kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 010 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 2. Oxirgi bit nol, to‘liq namuna tugamadi.
11. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 3. Oxirgi bit yoniq, moslik 8 indeksda.
12. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2. Oxirgi bit nol, to‘liq namuna tugamadi.
13. Belgi c kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 010 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 2. Oxirgi bit nol, to‘liq namuna tugamadi.
14. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 3. Oxirgi bit yoniq, moslik 11 indeksda.
15. Belgi b kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 010 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 2. Oxirgi bit nol, to‘liq namuna tugamadi.
16. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 3. Oxirgi bit yoniq, moslik 13 indeksda.

**Yakuniy natija:** `[0, 2, 4, 6, 8, 11, 13]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `aaaaabaaabaaaaaab`; Namuna: `aaab`.

| i | c | D eski | Siljitish | Mask | D yangi | Qabul |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | a | 0000 | 0001 | 0111 | 0001 | Yo‘q |
| 1 | a | 0001 | 0011 | 0111 | 0011 | Yo‘q |
| 2 | a | 0011 | 0111 | 0111 | 0111 | Yo‘q |
| 3 | a | 0111 | 1111 | 0111 | 0111 | Yo‘q |
| 4 | a | 0111 | 1111 | 0111 | 0111 | Yo‘q |
| 5 | b | 0111 | 1111 | 1000 | 1000 | Ha |
| 6 | a | 1000 | 10001 | 0111 | 0001 | Yo‘q |
| 7 | a | 0001 | 0011 | 0111 | 0011 | Yo‘q |
| 8 | a | 0011 | 0111 | 0111 | 0111 | Yo‘q |
| 9 | b | 0111 | 1111 | 1000 | 1000 | Ha |
| 10 | a | 1000 | 10001 | 0111 | 0001 | Yo‘q |
| 11 | a | 0001 | 0011 | 0111 | 0011 | Yo‘q |
| 12 | a | 0011 | 0111 | 0111 | 0111 | Yo‘q |
| 13 | a | 0111 | 1111 | 0111 | 0111 | Yo‘q |
| 14 | a | 0111 | 1111 | 0111 | 0111 | Yo‘q |
| 15 | a | 0111 | 1111 | 0111 | 0111 | Yo‘q |
| 16 | b | 0111 | 1111 | 1000 | 1000 | Ha |

### Qadamlarning izohi

1. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1. Oxirgi bit nol, to‘liq namuna tugamadi.
2. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2. Oxirgi bit nol, to‘liq namuna tugamadi.
3. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2, 3. Oxirgi bit nol, to‘liq namuna tugamadi.
4. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2, 3. Oxirgi bit nol, to‘liq namuna tugamadi.
5. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2, 3. Oxirgi bit nol, to‘liq namuna tugamadi.
6. Belgi b kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 1000 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 4. Oxirgi bit yoniq, moslik 2 indeksda.
7. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1. Oxirgi bit nol, to‘liq namuna tugamadi.
8. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2. Oxirgi bit nol, to‘liq namuna tugamadi.
9. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2, 3. Oxirgi bit nol, to‘liq namuna tugamadi.
10. Belgi b kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 1000 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 4. Oxirgi bit yoniq, moslik 6 indeksda.
11. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1. Oxirgi bit nol, to‘liq namuna tugamadi.
12. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2. Oxirgi bit nol, to‘liq namuna tugamadi.
13. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2, 3. Oxirgi bit nol, to‘liq namuna tugamadi.
14. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2, 3. Oxirgi bit nol, to‘liq namuna tugamadi.
15. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2, 3. Oxirgi bit nol, to‘liq namuna tugamadi.
16. Belgi a kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 0111 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 1, 2, 3. Oxirgi bit nol, to‘liq namuna tugamadi.
17. Belgi b kelganda eski bitlar chapga siljidi, OR 1 yangi boshlanishni yaratdi. 1000 niqobi mos kelmaydigan pozitsiyalarni o‘chiradi. Qolgan mos prefiks uzunliklari 4. Oxirgi bit yoniq, moslik 13 indeksda.

**Yakuniy natija:** `[2, 6, 13]`.
