# Ikki o‘lchamli hash (2D Hash)
## Intuitiv g‘oya va ta’rif
Matritsada kichik rasmni izlashni tasavvur qiling. Har mumkin bo‘lgan chap yuqori burchakda namunani butunlay tekshirish o‘rniga, avval har qator bo‘lagini sonli imzoga, keyin shu imzolar ustunini yana bir imzoga aylantiramiz. Bitta o‘lchamli rolling hash ikki yo‘nalishda ketma-ket ishlaydi. Matn H×W, namuna X×Y bo‘lsin; X,Y musbat. Yaroqli chap yuqori burchak (i,j), 0≤i≤H−X, 0≤j≤W−Y. Moslik uchun barcha 0≤u<X, 0≤v<Y da grid[i+u][j+v]=pat[u][v]. O‘lchamlardan biri matndan katta bo‘lsa, javob nol.

Qator hashi R_i(j)=Σ grid[i][j+v] B^{Y−1−v} mod M. Vertikal hash G(i,j)=Σ R_{i+u}(j) C^{X−1−u} mod M. B va C turli asoslar sifatida tanlanadi. Yagona B=C ishlatilsa, diagonal pozitsiyalardagi koeffitsiyentlar bir xil darajaga ega bo‘lib, ayrim almashtirishlar doim kolliziya beradi; turli asos bunday oddiy tuzilmani kamaytiradi, ammo barcha kolliziyalarni yo‘qotmaydi. Namuna uchun aynan shu formula va o‘lchamlar qo‘llanadi.
## Psevdokod
```text
har qator uchun prefiks hash qur
har i,j uchun R[i][j] ← qatorning [j,j+Y) hashi
T ← namunaning X ta qator hashini C asosida birlashtir
har j uchun:
    v ← 0
    har i uchun:
        v ← (v*C + R[i][j]) mod M
        agar i≥X: v ← (v−R[i−X][j]*C^X) mod M
        agar i+1≥X va v=T: mos nomzodni yoz
```
## To‘g‘rilik isboti
<details><summary>Ikki yo‘nalishdagi invariant</summary>
Qator prefiks formulasi bo‘yicha R[i][j] aynan Y kenglikdagi normallashtirilgan polinom. Har ustun j bo‘yicha i qatorni qo‘shganda v oldingi vertikal polinomni C ga ko‘paytiradi va yangi R ni doimiy had sifatida qo‘shadi. X dan ortiq qator paydo bo‘lsa eng yuqori darajali had R[i−X][j] C^X ni ayiramiz. Shunday qilib i+1≥X bo‘lganda v oxirgi X qatorning polinomi, ya'ni G(i−X+1,j). Induksiya barcha i uchun ishlaydi. Teng submatritsalarning har qatori teng, shuning uchun qator va vertikal hashlar teng. Hash farqi haqiqiy moslikni rad etadi. Hash tengligi faqat nomzod, ikki turli matritsa ham teng imzo berishi mumkin. Aniq natija uchun kataklarni bevosita tekshirish zarur. Ikki modulda ham tenglik talab qilish kolliziya xavfini kamaytiradi, lekin deterministik kafolat emas.
</details>
## Murakkablik
H ta qator uchun W uzunlikdagi prefikslar O(HW). R jadvali H(W−Y+1) katak, vertikal yurish ham shu tartibda. Namuna hashini tayyorlash O(XY). Jami O(HW+XY) vaqt, qator hashlarini saqlash bilan O(HW+XY) xotira. Mos nomzodlarni bevosita tekshirishda h ta nomzod uchun qo‘shimcha O(hXY) vaqt bo‘lishi mumkin. Faqat sanash kerak bo‘lsa ikkala modul natijalarini boolean matritsada kesish mumkin. Oqimda keladigan qatorlar uchun X qatorlik halqa buferi bilan xotirani O(XW) ga tushirish mumkin.
## Variantlar
Istalgan o‘lchamdagi ko‘plab to‘rtburchak so‘rovlari bo‘lsa, ikki o‘lchamli prefiks polinomini qurish mumkin. H[i+1][j+1] = value + B H[i+1][j] + C H[i][j+1] − BC H[i][j], modulo M. To‘rtburchakning tashqi ikki sohasini mos darajaga ko‘paytirib ayirib, ikki marta ayrilgan burchakni qayta qo‘shish kerak. Ushbu formulani oddiy 2D prefiks yig‘indisi bilan adashtirmang: og‘irliklar joyga bog‘liq. Darsdagi asosiy kod o‘zgarmas X,Y namuna uchun sodda ikki bosqichli usuldan foydalanadi.

Matritsadagi burilgan yoki akslantirilgan namuna so‘ralsa, namunaning har ruxsat etilgan transformatsiyasini alohida qurish mumkin. To‘qson daraja burilganda X va Y almashadi. Agar bir katak o‘zgaradigan dinamik masala bo‘lsa, barcha prefikslarni qayta qurish qimmat; 2D Fenwick bilan og‘irliklangan yig‘indi, yoki maxsus segment daraxti talab etilishi mumkin.
## Tuzoqlar
- X qator soni, Y ustun soni; ularni almashtirmang.
- Vertikal yangilashda C^X ayriladi, horizontal prefiks kesishda B^Y.
- i+1<X bo‘lsa to‘liq namuna hali sig‘magan.
- Bitta yoki ikki modul aniq tenglikni kafolatlamaydi.
- Java matritsa xotirasini H×W bo‘yicha oldindan baholang.
## Olimpiada patternlari
- Katta jadvalda o‘zgarmas o‘lchamdagi rasm qidiruvi: 2D rolling hash.
- Ko‘plab to‘rtburchak tenglik so‘rovlari: 2D prefiks hash.
- Akslantirishlar: namuna transformatsiyalari va o‘lcham nazorati.
- Dinamik grid: 2D ma'lumotlar tuzilmalari bilan og‘irliklangan hash.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `ababab / bababa / ababab / bababa / ababab`; Namuna: `ab / ba`.

| i | j | Qator hashlari | Vertikal | Namuna | Aniq mos |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 33, 63 | 1284 | 1284 | Ha |
| 0 | 1 | 63, 33 | 2364 | 1284 | Yo‘q |
| 0 | 2 | 33, 63 | 1284 | 1284 | Ha |
| 0 | 3 | 63, 33 | 2364 | 1284 | Yo‘q |
| 0 | 4 | 33, 63 | 1284 | 1284 | Ha |
| 1 | 0 | 63, 33 | 2364 | 1284 | Yo‘q |
| 1 | 1 | 33, 63 | 1284 | 1284 | Ha |
| 1 | 2 | 63, 33 | 2364 | 1284 | Yo‘q |
| 1 | 3 | 33, 63 | 1284 | 1284 | Ha |
| 1 | 4 | 63, 33 | 2364 | 1284 | Yo‘q |
| 2 | 0 | 33, 63 | 1284 | 1284 | Ha |
| 2 | 1 | 63, 33 | 2364 | 1284 | Yo‘q |
| 2 | 2 | 33, 63 | 1284 | 1284 | Ha |
| 2 | 3 | 63, 33 | 2364 | 1284 | Yo‘q |
| 2 | 4 | 33, 63 | 1284 | 1284 | Ha |
| 3 | 0 | 63, 33 | 2364 | 1284 | Yo‘q |
| 3 | 1 | 33, 63 | 1284 | 1284 | Ha |
| 3 | 2 | 63, 33 | 2364 | 1284 | Yo‘q |
| 3 | 3 | 33, 63 | 1284 | 1284 | Ha |
| 3 | 4 | 63, 33 | 2364 | 1284 | Yo‘q |

### Qadamlarning izohi

1. Chap yuqori burchak (0,0) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
2. Chap yuqori burchak (0,1) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.
3. Chap yuqori burchak (0,2) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
4. Chap yuqori burchak (0,3) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.
5. Chap yuqori burchak (0,4) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
6. Chap yuqori burchak (1,0) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.
7. Chap yuqori burchak (1,1) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
8. Chap yuqori burchak (1,2) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.
9. Chap yuqori burchak (1,3) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
10. Chap yuqori burchak (1,4) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.
11. Chap yuqori burchak (2,0) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
12. Chap yuqori burchak (2,1) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.
13. Chap yuqori burchak (2,2) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
14. Chap yuqori burchak (2,3) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.
15. Chap yuqori burchak (2,4) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
16. Chap yuqori burchak (3,0) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.
17. Chap yuqori burchak (3,1) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
18. Chap yuqori burchak (3,2) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.
19. Chap yuqori burchak (3,3) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1284. Imzo teng va kataklar ham teng; moslikni yozamiz.
20. Chap yuqori burchak (3,4) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1284. Imzo farqli, nomzod rad etiladi.

**Yakuniy natija:** `[0:0, 0:2, 0:4, 1:1, 1:3, 2:0, 2:2, 2:4, 3:1, 3:3]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `aabbab / aabbab / bbaaba / aabbab / aabbab`; Namuna: `aa / aa`.

| i | j | Qator hashlari | Vertikal | Namuna | Aniq mos |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 32, 32 | 1216 | 1216 | Ha |
| 0 | 1 | 33, 33 | 1254 | 1216 | Yo‘q |
| 0 | 2 | 64, 64 | 2432 | 1216 | Yo‘q |
| 0 | 3 | 63, 63 | 2394 | 1216 | Yo‘q |
| 0 | 4 | 33, 33 | 1254 | 1216 | Yo‘q |
| 1 | 0 | 32, 64 | 1248 | 1216 | Yo‘q |
| 1 | 1 | 33, 63 | 1284 | 1216 | Yo‘q |
| 1 | 2 | 64, 32 | 2400 | 1216 | Yo‘q |
| 1 | 3 | 63, 33 | 2364 | 1216 | Yo‘q |
| 1 | 4 | 33, 63 | 1284 | 1216 | Yo‘q |
| 2 | 0 | 64, 32 | 2400 | 1216 | Yo‘q |
| 2 | 1 | 63, 33 | 2364 | 1216 | Yo‘q |
| 2 | 2 | 32, 64 | 1248 | 1216 | Yo‘q |
| 2 | 3 | 33, 63 | 1284 | 1216 | Yo‘q |
| 2 | 4 | 63, 33 | 2364 | 1216 | Yo‘q |
| 3 | 0 | 32, 32 | 1216 | 1216 | Ha |
| 3 | 1 | 33, 33 | 1254 | 1216 | Yo‘q |
| 3 | 2 | 64, 64 | 2432 | 1216 | Yo‘q |
| 3 | 3 | 63, 63 | 2394 | 1216 | Yo‘q |
| 3 | 4 | 33, 33 | 1254 | 1216 | Yo‘q |

### Qadamlarning izohi

1. Chap yuqori burchak (0,0) uchun 2 ta qatorning 2 kenglikdagi imzolari 32, 32. Ularni 37 asosida birlashtirsak 1216 chiqadi, namuna 1216. Imzo teng va kataklar ham teng; moslikni yozamiz.
2. Chap yuqori burchak (0,1) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 33. Ularni 37 asosida birlashtirsak 1254 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
3. Chap yuqori burchak (0,2) uchun 2 ta qatorning 2 kenglikdagi imzolari 64, 64. Ularni 37 asosida birlashtirsak 2432 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
4. Chap yuqori burchak (0,3) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 63. Ularni 37 asosida birlashtirsak 2394 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
5. Chap yuqori burchak (0,4) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 33. Ularni 37 asosida birlashtirsak 1254 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
6. Chap yuqori burchak (1,0) uchun 2 ta qatorning 2 kenglikdagi imzolari 32, 64. Ularni 37 asosida birlashtirsak 1248 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
7. Chap yuqori burchak (1,1) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
8. Chap yuqori burchak (1,2) uchun 2 ta qatorning 2 kenglikdagi imzolari 64, 32. Ularni 37 asosida birlashtirsak 2400 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
9. Chap yuqori burchak (1,3) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
10. Chap yuqori burchak (1,4) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
11. Chap yuqori burchak (2,0) uchun 2 ta qatorning 2 kenglikdagi imzolari 64, 32. Ularni 37 asosida birlashtirsak 2400 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
12. Chap yuqori burchak (2,1) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
13. Chap yuqori burchak (2,2) uchun 2 ta qatorning 2 kenglikdagi imzolari 32, 64. Ularni 37 asosida birlashtirsak 1248 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
14. Chap yuqori burchak (2,3) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 63. Ularni 37 asosida birlashtirsak 1284 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
15. Chap yuqori burchak (2,4) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 33. Ularni 37 asosida birlashtirsak 2364 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
16. Chap yuqori burchak (3,0) uchun 2 ta qatorning 2 kenglikdagi imzolari 32, 32. Ularni 37 asosida birlashtirsak 1216 chiqadi, namuna 1216. Imzo teng va kataklar ham teng; moslikni yozamiz.
17. Chap yuqori burchak (3,1) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 33. Ularni 37 asosida birlashtirsak 1254 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
18. Chap yuqori burchak (3,2) uchun 2 ta qatorning 2 kenglikdagi imzolari 64, 64. Ularni 37 asosida birlashtirsak 2432 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
19. Chap yuqori burchak (3,3) uchun 2 ta qatorning 2 kenglikdagi imzolari 63, 63. Ularni 37 asosida birlashtirsak 2394 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.
20. Chap yuqori burchak (3,4) uchun 2 ta qatorning 2 kenglikdagi imzolari 33, 33. Ularni 37 asosida birlashtirsak 1254 chiqadi, namuna 1216. Imzo farqli, nomzod rad etiladi.

**Yakuniy natija:** `[0:0, 3:0]`.


## Misol 3: qo‘lda hisoblash

Matn yoki satr: `abcabc / bcdbcd / abcabc / bcdbcd`; Namuna: `abc / bcd`.

| i | j | Qator hashlari | Vertikal | Namuna | Aniq mos |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 1026, 2019 | 39981 | 39981 | Ha |
| 0 | 1 | 2016, 3009 | 77601 | 39981 | Yo‘q |
| 0 | 2 | 2916, 3909 | 111801 | 39981 | Yo‘q |
| 0 | 3 | 1026, 2019 | 39981 | 39981 | Ha |
| 1 | 0 | 2019, 1026 | 75729 | 39981 | Yo‘q |
| 1 | 1 | 3009, 2016 | 113349 | 39981 | Yo‘q |
| 1 | 2 | 3909, 2916 | 147549 | 39981 | Yo‘q |
| 1 | 3 | 2019, 1026 | 75729 | 39981 | Yo‘q |
| 2 | 0 | 1026, 2019 | 39981 | 39981 | Ha |
| 2 | 1 | 2016, 3009 | 77601 | 39981 | Yo‘q |
| 2 | 2 | 2916, 3909 | 111801 | 39981 | Yo‘q |
| 2 | 3 | 1026, 2019 | 39981 | 39981 | Ha |

### Qadamlarning izohi

1. Chap yuqori burchak (0,0) uchun 2 ta qatorning 3 kenglikdagi imzolari 1026, 2019. Ularni 37 asosida birlashtirsak 39981 chiqadi, namuna 39981. Imzo teng va kataklar ham teng; moslikni yozamiz.
2. Chap yuqori burchak (0,1) uchun 2 ta qatorning 3 kenglikdagi imzolari 2016, 3009. Ularni 37 asosida birlashtirsak 77601 chiqadi, namuna 39981. Imzo farqli, nomzod rad etiladi.
3. Chap yuqori burchak (0,2) uchun 2 ta qatorning 3 kenglikdagi imzolari 2916, 3909. Ularni 37 asosida birlashtirsak 111801 chiqadi, namuna 39981. Imzo farqli, nomzod rad etiladi.
4. Chap yuqori burchak (0,3) uchun 2 ta qatorning 3 kenglikdagi imzolari 1026, 2019. Ularni 37 asosida birlashtirsak 39981 chiqadi, namuna 39981. Imzo teng va kataklar ham teng; moslikni yozamiz.
5. Chap yuqori burchak (1,0) uchun 2 ta qatorning 3 kenglikdagi imzolari 2019, 1026. Ularni 37 asosida birlashtirsak 75729 chiqadi, namuna 39981. Imzo farqli, nomzod rad etiladi.
6. Chap yuqori burchak (1,1) uchun 2 ta qatorning 3 kenglikdagi imzolari 3009, 2016. Ularni 37 asosida birlashtirsak 113349 chiqadi, namuna 39981. Imzo farqli, nomzod rad etiladi.
7. Chap yuqori burchak (1,2) uchun 2 ta qatorning 3 kenglikdagi imzolari 3909, 2916. Ularni 37 asosida birlashtirsak 147549 chiqadi, namuna 39981. Imzo farqli, nomzod rad etiladi.
8. Chap yuqori burchak (1,3) uchun 2 ta qatorning 3 kenglikdagi imzolari 2019, 1026. Ularni 37 asosida birlashtirsak 75729 chiqadi, namuna 39981. Imzo farqli, nomzod rad etiladi.
9. Chap yuqori burchak (2,0) uchun 2 ta qatorning 3 kenglikdagi imzolari 1026, 2019. Ularni 37 asosida birlashtirsak 39981 chiqadi, namuna 39981. Imzo teng va kataklar ham teng; moslikni yozamiz.
10. Chap yuqori burchak (2,1) uchun 2 ta qatorning 3 kenglikdagi imzolari 2016, 3009. Ularni 37 asosida birlashtirsak 77601 chiqadi, namuna 39981. Imzo farqli, nomzod rad etiladi.
11. Chap yuqori burchak (2,2) uchun 2 ta qatorning 3 kenglikdagi imzolari 2916, 3909. Ularni 37 asosida birlashtirsak 111801 chiqadi, namuna 39981. Imzo farqli, nomzod rad etiladi.
12. Chap yuqori burchak (2,3) uchun 2 ta qatorning 3 kenglikdagi imzolari 1026, 2019. Ularni 37 asosida birlashtirsak 39981 chiqadi, namuna 39981. Imzo teng va kataklar ham teng; moslikni yozamiz.

**Yakuniy natija:** `[0:0, 0:3, 2:0, 2:3]`.


**QA kontrmisoli (v1.0).** B = 911382323, M = 1000000007 uchun `jxfmjyqoymzh` va `vtkukniieysz` qatorlarining hashi 756470310 ga teng, lekin ular boshqa-boshqa satr. Bir qatorli matritsada eski bir modulli dastur shu sabab bitta yolg‘on moslikni qaytaradi. Ikki modulli dastur ushbu sinovda nol qaytardi. Bu ikki modul barcha mumkin bo‘lgan kolliziyadan himoyalangan degani emas. Aniq tekshiruv zarur bo‘lsa, hash bilan topilgan har bir nomzodning kataklarini taqqoslang; eng yomon holat murakkabligi oshadi.
