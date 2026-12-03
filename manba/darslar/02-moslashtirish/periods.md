# Satr davri, chegara va Fine–Wilf teoremasi
## Intuitiv g‘oya va ta’rif
Satrning davri (period) bo‘lishi, bir xil uzunlikdagi blok qayta-qayta kelib, oxirida blokning boshlang‘ich qismi qolishi mumkinligini anglatadi. `abababa` uzunligi yetti, davri ikki, lekin yetti ikkiga bo‘linmaydi. Bu nozik farq ko‘plab olimpiada masalalarida muhim. Davr p, 1≤p≤n, har 0≤i<n−p uchun s[i]=s[i+p] bo‘lganda mavjud. p=n doimo davr, chunki tekshiriladigan juftlik yo‘q. Xos chegara uzunligi b uchun s[:b]=s[n−b:]; demak p=n−b. Eng kichik davr eng katta chegaraga mos tushadi.

To‘liq takrorlanadigan blok (primitive root) esa s=t^k shaklida bo‘lishini talab qiladi. Blok uzunligi n ni bo‘lishi shart. Eng kichik davr p n ni bo‘lsa, p javob. Agar bo‘lmasa, n dan kichik to‘liq blok mavjud emas. Buni quyida Fine–Wilf bilan asoslaymiz. Z yordamida barcha p<n uchun Z[p]=n−p shartini tekshirish, oxirida n ni qo‘shish mumkin. π orqali eng kichik davr n−π[n−1].
## Psevdokod
```text
z ← zfunc(s)
for p = 1..n−1:
    if z[p]=n−p: p ni chiqar
n ni chiqar
p ← n−pi[n−1]
if n mod p != 0: p ← n  # to‘liq blok uchun
```
## Fine–Wilf teoremasi va isbot
<details><summary>Ikki davrning EKUB davri bo‘lishi</summary>
Teorema: p va q davrlarga ega n uzunlikdagi satrda g=gcd(p,q) bo‘lsin. Agar n≥p+q−g bo‘lsa, g ham davr. Shart bo‘lmasa xulosa har doim to‘g‘ri emas. Masalan `abaaba` uzunligi olti, p=3 va q=5 davr, g=1 emas: talab yetti.

Isbot p+q bo‘yicha induksiya. p=q bo‘lsa g=p va natija aniq. p<q bo‘lsin. n≥p+q−g≥2p, chunki q−p musbat va g ga karrali. s ning uzunligi n−p bo‘lgan prefiksini u deylik. U p davrga ega. U q−p davrga ham ega: 0≤i<n−q uchun s[i]=s[i+q] (q davr) va s[i+q]=s[i+q−p] (p davr). Ushbu i lar aynan u ichidagi q−p davr tekshiruvi uchun kerak bo‘lgan barcha indekslar. gcd(p,q−p)=g va |u|=n−p≥q−g=p+(q−p)−g. Davrlar yig‘indisi oldingidan kichik, induksiya bo‘yicha u g davrga ega.

Endi n−p≥p≥g. Oxirgi p belgi p davr tufayli p oldingi indeksdagi belgiga teng. Har yangi indeks j≥n−p uchun j−p≥0 va j−p<n−p; p g ga karrali bo‘lgani sabab j−p va j g bo‘yicha bir xil qoldiqqa ega. u ning g davri barcha shu qoldiqdagi belgilarni teng qiladi. Shu tariqa s ning oxirgi p belgisi ham tegishli qoldiqdagi oldingi qiymat bilan teng va butun s g davrga ega. Induksiya tugadi.

To‘liq blok isboti: r<n va r|n to‘liq blok davri mavjud deb faraz qilaylik. r≤n/2 va minimal p≤r. Demak n≥p+r≥p+r−g. Fine–Wilf bo‘yicha gcd(p,r) davr, p minimalligi uni p ga teng bo‘lishga majbur qiladi. p|r va r|n dan p|n keladi. Agar p n ni bo‘lmasa, faraz zid. Agar p n ni bo‘lsa, davr sharti har bir indeksni i mod p dagi belgiga bog‘laydi va blok haqiqatan takrorlanadi.
</details>
## Murakkablik va variantlar
Z yoki π qurish O(n) vaqt va xotira. Barcha davrlar uchun har p da bitta massiv murojaati O(n); π zanjirida faqat haqiqiy chegaralarni yurish mumkin. Natija n tagacha bo‘lishi mumkin. Har p uchun barcha juftliklarni tekshirish O(n²), kichik testlarda qulay. Fine–Wilf hisoblash algoritmi emas, uzunlik sharti ostida strukturaviy xulosani beruvchi teorema. Uzun satrning ikki davridan kichikroq davrni aniqlash uchun uni qo‘llash mumkin.

Takrorlar va runs mavzularida davrni lokal intervalda o‘rganamiz: butun satr davrga ega bo‘lmasligi, ichidagi bo‘lak esa davriy bo‘lishi mumkin. Minimal davrni topishdan avval qism satr chegaralarini aniqlash talab etiladi. Siklik siljishlar soni uchun to‘liq blok uzunligi muhim: minimal to‘liq blok p bo‘lsa, p ta turli siklik siljish mavjud. Oxiri qisqa davrli bo‘lak bilan tugash bunday siklik tenglikni anglatmaydi.
## Tuzoqlar
- Davr va to‘liq takrorlanish bir xil emas.
- p=n har doim davr, lekin Z[n] massiv chegarasidan tashqarida.
- Fine–Wilf uzunlik shartini tekshirmasdan EKUB xulosasini chiqarmang.
- Chegara butun satr bo‘lmasin, aks holda nol davr paydo bo‘ladi.
- Bo‘sh satr uchun musbat davr ta’rifi bu darsda qo‘llanmaydi.
## Olimpiada patternlari
- Barcha mumkin bo‘lgan davrlar: Z yoki π chegara zanjiri.
- Eng qisqa blokni takrorlash: n−π oxirgi qiymati va bo‘linish.
- Ikki davr va yetarli uzunlik: Fine–Wilf orqali EKUB.
- Nechta turli siklik siljish: to‘liq blok uzunligi.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `abababababababa`.

| p | Kerakli juft | Mos juft | Davr | n%p=0 |
| --- | --- | --- | --- | --- |
| 1 | 14 | 0 | Yo‘q | Ha |
| 2 | 13 | 13 | Ha | Yo‘q |
| 3 | 12 | 0 | Yo‘q | Ha |
| 4 | 11 | 11 | Ha | Yo‘q |
| 5 | 10 | 0 | Yo‘q | Ha |
| 6 | 9 | 9 | Ha | Yo‘q |
| 7 | 8 | 0 | Yo‘q | Yo‘q |
| 8 | 7 | 7 | Ha | Yo‘q |
| 9 | 6 | 0 | Yo‘q | Yo‘q |
| 10 | 5 | 5 | Ha | Yo‘q |
| 11 | 4 | 0 | Yo‘q | Yo‘q |
| 12 | 3 | 3 | Ha | Yo‘q |
| 13 | 2 | 0 | Yo‘q | Yo‘q |
| 14 | 1 | 1 | Ha | Yo‘q |
| 15 | 0 | 0 | Ha | Ha |

### Qadamlarning izohi

1. Davr 1 rad qilinadi: 0 va 1 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
2. Davr 2: tekshirilishi kerak bo‘lgan 13 juftlikning hammasi teng. Uzunligi 13 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
3. Davr 3 rad qilinadi: 0 va 3 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
4. Davr 4: tekshirilishi kerak bo‘lgan 11 juftlikning hammasi teng. Uzunligi 11 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
5. Davr 5 rad qilinadi: 0 va 5 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
6. Davr 6: tekshirilishi kerak bo‘lgan 9 juftlikning hammasi teng. Uzunligi 9 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
7. Davr 7 rad qilinadi: 0 va 7 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
8. Davr 8: tekshirilishi kerak bo‘lgan 7 juftlikning hammasi teng. Uzunligi 7 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
9. Davr 9 rad qilinadi: 0 va 9 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
10. Davr 10: tekshirilishi kerak bo‘lgan 5 juftlikning hammasi teng. Uzunligi 5 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
11. Davr 11 rad qilinadi: 0 va 11 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
12. Davr 12: tekshirilishi kerak bo‘lgan 3 juftlikning hammasi teng. Uzunligi 3 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
13. Davr 13 rad qilinadi: 0 va 13 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
14. Davr 14: tekshirilishi kerak bo‘lgan 1 juftlikning hammasi teng. Uzunligi 1 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
15. Davr 15: tekshirilishi kerak bo‘lgan 0 juftlikning hammasi teng. Bu bo‘sh taqqoslash sharti, shuning uchun n har doim davr. Davr to‘liq blok sifatida ham n ni bo‘ladi.

**Yakuniy natija:** `[2, 4, 6, 8, 10, 12, 14, 15]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `abaabaabaabaaba`.

| p | Kerakli juft | Mos juft | Davr | n%p=0 |
| --- | --- | --- | --- | --- |
| 1 | 14 | 0 | Yo‘q | Ha |
| 2 | 13 | 1 | Yo‘q | Yo‘q |
| 3 | 12 | 12 | Ha | Ha |
| 4 | 11 | 0 | Yo‘q | Yo‘q |
| 5 | 10 | 1 | Yo‘q | Ha |
| 6 | 9 | 9 | Ha | Yo‘q |
| 7 | 8 | 0 | Yo‘q | Yo‘q |
| 8 | 7 | 1 | Yo‘q | Yo‘q |
| 9 | 6 | 6 | Ha | Yo‘q |
| 10 | 5 | 0 | Yo‘q | Yo‘q |
| 11 | 4 | 1 | Yo‘q | Yo‘q |
| 12 | 3 | 3 | Ha | Yo‘q |
| 13 | 2 | 0 | Yo‘q | Yo‘q |
| 14 | 1 | 1 | Ha | Yo‘q |
| 15 | 0 | 0 | Ha | Ha |

### Qadamlarning izohi

1. Davr 1 rad qilinadi: 0 va 1 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
2. Davr 2 rad qilinadi: 1 va 3 indekslaridagi b va a farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
3. Davr 3: tekshirilishi kerak bo‘lgan 12 juftlikning hammasi teng. Uzunligi 12 bo‘lgan prefiks va suffiks mos. Davr to‘liq blok sifatida ham n ni bo‘ladi.
4. Davr 4 rad qilinadi: 0 va 4 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
5. Davr 5 rad qilinadi: 1 va 6 indekslaridagi b va a farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
6. Davr 6: tekshirilishi kerak bo‘lgan 9 juftlikning hammasi teng. Uzunligi 9 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
7. Davr 7 rad qilinadi: 0 va 7 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
8. Davr 8 rad qilinadi: 1 va 9 indekslaridagi b va a farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
9. Davr 9: tekshirilishi kerak bo‘lgan 6 juftlikning hammasi teng. Uzunligi 6 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
10. Davr 10 rad qilinadi: 0 va 10 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
11. Davr 11 rad qilinadi: 1 va 12 indekslaridagi b va a farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
12. Davr 12: tekshirilishi kerak bo‘lgan 3 juftlikning hammasi teng. Uzunligi 3 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
13. Davr 13 rad qilinadi: 0 va 13 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
14. Davr 14: tekshirilishi kerak bo‘lgan 1 juftlikning hammasi teng. Uzunligi 1 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
15. Davr 15: tekshirilishi kerak bo‘lgan 0 juftlikning hammasi teng. Bu bo‘sh taqqoslash sharti, shuning uchun n har doim davr. Davr to‘liq blok sifatida ham n ni bo‘ladi.

**Yakuniy natija:** `[3, 6, 9, 12, 14, 15]`.


## Misol 3: qo‘lda hisoblash

Matn yoki satr: `abacababacaba`.

| p | Kerakli juft | Mos juft | Davr | n%p=0 |
| --- | --- | --- | --- | --- |
| 1 | 12 | 0 | Yo‘q | Ha |
| 2 | 11 | 1 | Yo‘q | Yo‘q |
| 3 | 10 | 0 | Yo‘q | Yo‘q |
| 4 | 9 | 3 | Yo‘q | Yo‘q |
| 5 | 8 | 0 | Yo‘q | Yo‘q |
| 6 | 7 | 7 | Ha | Yo‘q |
| 7 | 6 | 0 | Yo‘q | Yo‘q |
| 8 | 5 | 1 | Yo‘q | Yo‘q |
| 9 | 4 | 0 | Yo‘q | Yo‘q |
| 10 | 3 | 3 | Ha | Yo‘q |
| 11 | 2 | 0 | Yo‘q | Yo‘q |
| 12 | 1 | 1 | Ha | Yo‘q |
| 13 | 0 | 0 | Ha | Ha |

### Qadamlarning izohi

1. Davr 1 rad qilinadi: 0 va 1 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
2. Davr 2 rad qilinadi: 1 va 3 indekslaridagi b va c farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
3. Davr 3 rad qilinadi: 0 va 3 indekslaridagi a va c farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
4. Davr 4 rad qilinadi: 3 va 7 indekslaridagi c va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
5. Davr 5 rad qilinadi: 0 va 5 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
6. Davr 6: tekshirilishi kerak bo‘lgan 7 juftlikning hammasi teng. Uzunligi 7 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
7. Davr 7 rad qilinadi: 0 va 7 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
8. Davr 8 rad qilinadi: 1 va 9 indekslaridagi b va c farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
9. Davr 9 rad qilinadi: 0 va 9 indekslaridagi a va c farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
10. Davr 10: tekshirilishi kerak bo‘lgan 3 juftlikning hammasi teng. Uzunligi 3 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
11. Davr 11 rad qilinadi: 0 va 11 indekslaridagi a va b farqli. Bu bittagina juftlik davr ta’rifini buzadi, qolgan juftliklar natijani o‘zgartirmaydi.
12. Davr 12: tekshirilishi kerak bo‘lgan 1 juftlikning hammasi teng. Uzunligi 1 bo‘lgan prefiks va suffiks mos. Ammo davr n ni bo‘lmaydi, shuning uchun to‘liq blok emas.
13. Davr 13: tekshirilishi kerak bo‘lgan 0 juftlikning hammasi teng. Bu bo‘sh taqqoslash sharti, shuning uchun n har doim davr. Davr to‘liq blok sifatida ham n ni bo‘ladi.

**Yakuniy natija:** `[6, 10, 12, 13]`.
