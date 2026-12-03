# KMP avtomati (KMP Automaton)
## Intuitiv g‘oya
KMP da harf kelganda bir nechta chegara bo‘ylab orqaga qaytish mumkin. Kichik alifboda barcha holat va belgilar uchun natijani oldindan hisoblab qo‘ysak, keyingi qidiruv bitta jadval katagiga murojaat qiladi. Buni metro xaritasi deb tasavvur qiling: hozir qaysi bekatda turibsiz va qaysi yo‘nalish tugmasini bosasiz, keyingi bekat tayyor. Jadval oddiy qidiruvdan tashqari hali yozilmagan satrlarni sanashda juda foydali, chunki kelajakdagi imkoniyatlarni bir xil holatga jamlash mumkin.
## Qat’iy ta’riflar
p uzunligi m, alifbo Σ hajmi σ. Holat q, 0≤q≤m, o‘qilgan satrning suffiksi bo‘lgan p ning eng uzun prefiksi uzunligi. go[q][c] — navbatdagi c qo‘shilgandan keyingi holat. q=m qabul qiluvchi (accepting) holat: hozir to‘liq p tugagan. Boshqa holatlarda ham avval moslik topilgan bo‘lishi mumkin; avtomat faqat oxirgi suffiks haqida axborot saqlaydi. Taqiqlangan namunasiz satr sanashda m ga o'tgan yo‘llarni butunlay tashlash kerak, chunki keyin holat m dan chiqsa ham tarixdagi moslik o‘chmaydi.

O‘tishlar formulasi: q<m va p[q]=c bo‘lsa q+1. Aks holda q=0 bo‘lsa nol. Qolgan holatlarda go[π[q−1]][c]. Qabul holati uchun ham oxirgi formula ishlaydi. π[q−1]<q ekanligi sabab jadvalni q o‘sish tartibida hisoblash mumkin. σ=26 bo‘lsa har q uchun yigirma olti katak; ikkilik DP da faqat a va b kifoya. Barcha Unicode belgilar uchun zich jadval juda katta bo‘lishi mumkin.
## Psevdokod
```text
pi ← prefix(p)
q = 0..m, c ∈ Σ uchun:
    agar q<m va p[q]=c: go[q][c] ← q+1
    aks holda agar q=0: go[q][c] ← 0
    aks holda: go[q][c] ← go[pi[q−1]][c]
q ← 0
har c ∈ matn uchun: q ← go[q][c]; agar q=m: moslik yoz
```
## To‘g‘rilik isboti
<details><summary>O‘tishlar va DP invariantlari</summary>
q holatda o‘qilgan satrning p[:q] ga teng suffiksi mavjud va uzunrog‘i yo‘q. Yangi c ni qo‘shganda eng uzun yangi nomzod q+1 bo‘ladi; u faqat q<m va p[q]=c bo‘lsa mavjud. Aks holda har qanday yangi musbat uzunlik k uchun eski suffiks p[:k−1] bo‘lishi kerak. U q ning xos chegaralaridan biridir. Eng uzun bunday chegara π[q−1]. O‘sha kichik holatning go qiymati keyingi barcha qisqa imkoniyatlarni o‘z ichiga oladi. q=0 da faqat birinchi belgi bilan moslashish mumkin. Induksiya orqali barcha jadval kataklari to‘g‘ri. q=m holatda m+1 uzunlikli prefiks yo‘q, demak xuddi shu qaytish kerak.

DP uchun dp_t[q] uzunligi t bo‘lgan, p ni hech qayerida saqlamaydigan va q holatda tugaydigan satrlar soni. dp_0[0]=1, boshqalari nol. Har bir yaroqli satrga bitta c qo‘shish yagona yangi satr beradi. O‘tish m ga chiqsa, yangi p aynan oxirida paydo bo‘lgan va yaroqsiz. Boshqa holatda yangi satr avvalgi kabi yaroqli. Har yangi satr yagona oxirgi belgi va yagona oldingi prefiksga ega, shu sabab takror sanash yo‘q. Oxirida barcha q<m bo‘yicha yig‘indi aniq javob.
</details>
## Murakkablik
Prefiks funksiyasi O(m), jadval O(mσ) vaqt va xotira. Matnni ishlash O(n) vaqt, har belgi uchun bitta jadval murojaati. KMP dan farqli ravishda bitta belgi uchun ham ko‘p qaytish yo‘q. DP uzunlik N va m holatda O(Nmσ), ikki qatordan foydalanib O(m) DP xotirasi, go alohida O(mσ). n matn uzunligi va N tuzilayotgan satr uzunligini aralashtirmang. Agar N juda katta va m kichik bo‘lsa, holatlar orasidagi o‘tishlar sonidan matritsa tuzib, tez darajaga oshirish mumkin, sodda matritsa ko‘paytirish O(m³ log N).
## Variantlar
Qabul holatini saqlab davom etish barcha ustma-ust uchrashlarni beradi. Agar faqat kamida bitta uchrash borligini bilish kerak bo‘lsa, qabul holatini yutuvchi (absorbing) holat qilish yoki alohida flag qo‘shish mumkin. Biroq barcha uchrashlar soni kerak bo‘lsa, yutuvchi holat noto‘g‘ri. Aynan k uchrashli satrlar sonini hisoblashda DP ga yana uchrashlar soni o‘lchami qo‘shiladi, m ga kirganimizda hisob birga oshadi. Ko‘plab taqiqlangan namunalarda bitta KMP jadvali yetmaydi, Aho–Corasick barcha prefikslarni Trie orqali birlashtiradi.

Ikkilik misolda qabul holatiga tushgan yo‘llarni tashlab, umumiy javobni modul bo‘yicha olishimiz mumkin. Java long bilan yig‘indini saqlash xavfsiz, Python katta sonlarni saqlay oladi, ammo har bosqichda modul olish vaqt va xotirani chegaralaydi. Jadvalning q=0 qatori qo‘lda tekshirilsa, p[0] ga mos harf birga, qolganlari nolga olib borishi kerak. p barcha bir xil belgilardan iborat bo‘lsa, to‘liq holatdan o‘sha belgi yana to‘liq holatga olib keladi, bu ustma-ust mosliklarning kuchli sinovi.
## Tuzoqlar
- Jadvalni faqat m ta qator bilan qurib, q=m holatdan o‘qib yubormang; qidiruvda m+1 qator kerak.
- Qaytish go[π[q−1]][c], shunchaki π[q−1] emas, c hali ishlanmagan.
- DP da m ga borib keyin qaytgan satrni yaroqli deb qabul qilmang.
- Bir DP massiviga joyida qo‘shmang, eski qatordan yangi bo‘sh qatorga yozing.
- Har katta DP yig‘indisini modul bilan cheklang.
## Olimpiada patternlari
- Ko‘p matnda bir namuna, kichik alifbo: jadvalni qayta ishlating.
- Uzunligi N bo‘lgan, taqiqlangan p siz satrlar soni: q holatli DP.
- Aynan k uchrashlar: DP ga hisob o‘lchami qo‘shish.
- N juda katta, m kichik: matritsa darajalashini tekshirish.


## Misol 1: qo‘lda hisoblash

Matn yoki satr: `ababababacabababa`; Namuna: `aba`.

| i | c | Eski q | Yangi q | Qabul |
| --- | --- | --- | --- | --- |
| 0 | a | 0 | 1 | Yo‘q |
| 1 | b | 1 | 2 | Yo‘q |
| 2 | a | 2 | 3 | Ha |
| 3 | b | 3 | 2 | Yo‘q |
| 4 | a | 2 | 3 | Ha |
| 5 | b | 3 | 2 | Yo‘q |
| 6 | a | 2 | 3 | Ha |
| 7 | b | 3 | 2 | Yo‘q |
| 8 | a | 2 | 3 | Ha |
| 9 | c | 3 | 0 | Yo‘q |
| 10 | a | 0 | 1 | Yo‘q |
| 11 | b | 1 | 2 | Yo‘q |
| 12 | a | 2 | 3 | Ha |
| 13 | b | 3 | 2 | Yo‘q |
| 14 | a | 2 | 3 | Ha |
| 15 | b | 3 | 2 | Yo‘q |
| 16 | a | 2 | 3 | Ha |

### Qadamlarning izohi

1. go[0][a]=1; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi a, uzunligi 1. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
2. go[1][b]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi ab, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
3. go[2][a]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 0 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.
4. go[3][b]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi ab, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
5. go[2][a]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 2 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.
6. go[3][b]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi ab, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
7. go[2][a]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 4 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.
8. go[3][b]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi ab, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
9. go[2][a]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 6 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.
10. go[3][c]=0; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi bo‘sh, uzunligi 0. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
11. go[0][a]=1; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi a, uzunligi 1. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
12. go[1][b]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi ab, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
13. go[2][a]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 10 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.
14. go[3][b]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi ab, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
15. go[2][a]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 12 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.
16. go[3][b]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi ab, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
17. go[2][a]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 14 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.

**Yakuniy natija:** `[0, 2, 4, 6, 10, 12, 14]`.


## Misol 2: qo‘lda hisoblash

Matn yoki satr: `aaaaabaaabaaaaaab`; Namuna: `aab`.

| i | c | Eski q | Yangi q | Qabul |
| --- | --- | --- | --- | --- |
| 0 | a | 0 | 1 | Yo‘q |
| 1 | a | 1 | 2 | Yo‘q |
| 2 | a | 2 | 2 | Yo‘q |
| 3 | a | 2 | 2 | Yo‘q |
| 4 | a | 2 | 2 | Yo‘q |
| 5 | b | 2 | 3 | Ha |
| 6 | a | 3 | 1 | Yo‘q |
| 7 | a | 1 | 2 | Yo‘q |
| 8 | a | 2 | 2 | Yo‘q |
| 9 | b | 2 | 3 | Ha |
| 10 | a | 3 | 1 | Yo‘q |
| 11 | a | 1 | 2 | Yo‘q |
| 12 | a | 2 | 2 | Yo‘q |
| 13 | a | 2 | 2 | Yo‘q |
| 14 | a | 2 | 2 | Yo‘q |
| 15 | a | 2 | 2 | Yo‘q |
| 16 | b | 2 | 3 | Ha |

### Qadamlarning izohi

1. go[0][a]=1; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi a, uzunligi 1. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
2. go[1][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
3. go[2][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
4. go[2][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
5. go[2][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
6. go[2][b]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 3 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.
7. go[3][a]=1; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi a, uzunligi 1. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
8. go[1][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
9. go[2][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
10. go[2][b]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 7 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.
11. go[3][a]=1; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi a, uzunligi 1. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
12. go[1][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
13. go[2][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
14. go[2][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
15. go[2][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
16. go[2][a]=2; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Hozir matnning eng uzun mos suffiksi aa, uzunligi 2. Boshqa qisqaroq nomzodlar jadval ichida hisobga olingan.
17. go[2][b]=3; bu o‘tish jadvaldan olinadi, yangi taqqoslash zanjirini qurish shart emas. Qabul holati to‘liq namuna 14 indeksda boshlanganini bildiradi. Keyingi belgi uchun qabul qatori ham jadvalda mavjud.

**Yakuniy natija:** `[3, 7, 14]`.
