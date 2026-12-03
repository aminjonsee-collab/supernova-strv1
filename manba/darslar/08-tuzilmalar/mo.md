# Satrlarda Mo algoritmi

## Maqsad va intuitiv g‘oya

Sizga o‘zgarmaydigan satr va juda ko‘p oraliq so‘rovlari berilgan deb tasavvur qiling. Har bir so‘rovda turli harflar soni, juft chastotali harflar soni yoki bir xil belgili indeks juftliklarining miqdori so‘raladi. Har safar intervalni boshidan oxirigacha tekshirish sodda va aniq, lekin uzun intervallar ko‘p bo‘lsa kvadratik ishga olib keladi. Agar barcha so‘rovlar oldindan berilgan bo‘lsa, ularni kirishdagi tartibda bajarishga majbur emasmiz. Natijani o‘z indeksida saqlab, oxirida asl tartibda chiqarishimiz mumkin. Mo algoritmi (Mo's algorithm) aynan shu erkinlikdan foydalanadi.

Tasavvur qiling, omborda ketma-ket javonlar bor. Bir buyurtma uchinchi javondan o‘ninchi javongacha bo‘lgan mahsulotlarni sanashni talab qiladi, boshqasi esa to‘rtinchidan o‘n ikkinchigacha. Birinchi buyurtma savatini bo‘shatib, ikkinchisini boshidan to‘ldirish shart emas. Uchinchi javon mahsulotini chiqarib, o‘n birinchi va o‘n ikkinchi javonni qo‘shsak kifoya. So‘rovlarni o‘xshash oraliqlar yonma-yon keladigan qilib tartiblasak, umumiy harakat kamayadi. Algoritmning asosiy kuchi hamma so‘rov uchun bir xil oyna holatini qayta ishlatishdan keladi. Bu onlayn algoritm emas: so‘rovning o‘zi oldingi javobga bog‘liq bo‘lsa, uni mustaqil qayta tartiblay olmaymiz.

## Ta’riflar va saqlanadigan invariant

Satr uzunligi n, so‘rovlar soni q. Har so‘rov uchlik (l,r,id) bilan ifodalanadi. Interval yarim ochiq: l kiradi, r kirmaydi. Joriy oyna [L,R), dastlab [0,0). Har bir belgi uchun cnt[c] aynan joriy oynadagi uchrashlar soni. Javob funktsiyasi cnt dan kelib chiqadi, masalan distinct = musbat chastotali belgilar soni. Yangi belgi qo‘shilganda cnt nol bo‘lgan bo‘lsa distinct bittaga ortadi. O‘chirishda yangi chastota nol bo‘lsa distinct bittaga kamayadi. Qolgan barcha hollarda distinct o‘zgarmaydi. Bu o‘zgarishlarni hisoblash uchun butun oynani tekshirish kerak emas.

Ikkinchi masalada teng belgili indeks juftliklari sanaladi. Har bir c belgisi uchun f=cnt[c] bo‘lsa, shu harfning ikki turli indeksini f(f−1)/2 usulda tanlash mumkin. Turli belgilar o‘zaro teng juft hosil qilmaydi, shuning uchun umumiy javob barcha belgilar uchun shu qiymatlar yig‘indisi. Agar chastota f dan f+1 ga o‘tsa, yangi juftlar soni f. Agar f dan f−1 ga kamaytirilsa, yo‘qolgan juftlar f−1. Demak ikkala amal ham doimiy vaqt. Qo‘shishdan avval eski chastotani, o‘chirishdan keyin yangi chastotani ishlatamiz. Bu ikki qoidaning farqi ko‘p xatolarga sabab bo‘ladi.

So‘rovlar chap chegara blokiga ko‘ra guruhlanadi. Blok hajmi B musbat butun son. Odatda n ning kvadrat ildiziga yaqin tanlanadi. Blok raqami floor(l/B). Bir blok ichida o‘ng chegara tartiblanadi. Oddiy usul hamma blokda o‘suvchi r, ilon shaklidagi (snake order) usul esa juft blokda o‘suvchi va toq blokda kamayuvchi r ishlatadi. Bu qo‘shni bloklar orasidagi o‘ng ko‘rsatkichning uzoq sakrashlarini kamaytirishi mumkin. Asimptotik yuqori chegara o‘zgarmaydi. Bitta blokdagi l qiymatlari bir-biridan ko‘pi bilan B−1 ga farqlanadi; asosiy murakkablik tahlilida shu xususiyat ishlatiladi.

## Algoritm va psevdokod

So‘rovlarni o‘qib, har biriga asl indeksini biriktiramiz. Saralashdan keyin birinchi so‘rov eng kichik id bo‘lishi shart emas. Dastlabki oyna bo‘sh, hisoblagichlar nol. Maqsad interval [l,r) ga o‘tishda avval chapga va o‘ngga kengaytiramiz, keyin chapdan va o‘ngdan qisqartiramiz. Bu tartib hatto o‘zaro kesishmaydigan oraliqlarda ham manfiy chastota yuzaga kelishiga yo‘l qo‘ymaydi. Masalan, [0,2) dan [4,5) ga o‘tayotgan bo‘lsak, avval R ni beshgacha oshiramiz, keyin L ni to‘rtgacha olib boramiz. Agar chap chegarani birinchi qisqartirsak, oynada mavjud bo‘lmagan indekslarni olib tashlashimiz mumkin.

```text
B = max(1, floor(sqrt(n)))
queries ni (l//B, r yoki -r) bo‘yicha sarala
L = R = 0; cnt va answer nol
for (l,r,id) in queries:
    while L > l: L--; add(L)
    while R < r: add(R); R++
    while L < l: remove(L); L++
    while R > r: R--; remove(R)
    ans[id] = answer
ans ni id bo‘yicha chiqar
```

Ko‘rsatkichlar harakatida qo‘shish va o‘chirish indekslari aniq bo‘lishi kerak. O‘ng chegara kirmagani uchun kengaytirishda eski R dagi belgi qo‘shiladi, keyin R ortadi. Qisqartirishda avval R kamayadi, shundan keyin o‘sha indeks o‘chiriladi. Chap chegarada aksincha: kengaytirish uchun L kamayadi va yangi L olinadi; qisqartirish uchun eski L o‘chiriladi va keyin L ortadi. Bunday ifodalarni bir qatorda yozganda Java dagi prefiks va postfiks operatorlarning ma’nosini tushunish zarur. Python da ko‘rsatkichlar alohida satrlarda siljitiladi, bu o‘rganish uchun ko‘pincha qulay.

## Birinchi qo‘lda misol: turli harflar

Satr abacaba bo‘lsin. So‘rovlar asl tartibda [2,6), [0,3), [4,7), [1,5). B=2 tanlaymiz. Birinchi blokda id 1 va id 3, ikkinchi blokda id 0, uchinchisida id 2 joylashgan. Saralangan tartib id 1, 3, 0, 2. Jadvalda a,b,c chastotalari va javob o‘zgarishini kuzatamiz. [0,3) da a ikki marta, b bir marta uchraydi. [1,5) ga o‘tganda c qo‘shiladi va yana a bor, boshidagi a olib tashlanadi. Javob uch bo‘ladi. Keyingi [2,6) da chapdagi b chiqadi, o‘ngdagi b kiradi, chastotalar o‘zgarmay qoladi. Oxirgi [4,7) da c yo‘qoladi, a ko‘payadi va javob yana ikki bo‘ladi.

| id | Maqsad | Qo‘shilgan indekslar | O‘chirilgan indekslar | cnt(a,b,c) | Javob |
|---:|---|---|---|---|---:|
| 1 | [0,3) | 0,1,2 | — | 2,1,0 | 2 |
| 3 | [1,5) | 3,4 | 0 | 2,1,1 | 3 |
| 0 | [2,6) | 5 | 1 | 2,1,1 | 3 |
| 2 | [4,7) | 6 | 2,3 | 2,1,0 | 2 |

Natijalar saralangan tartibda 2,3,3,2. Ammo asl id tartibida 3,2,2,3 chiqishi kerak. Har bir javobni massivdagi id katagiga yozganimiz uchun hech qanday qo‘shimcha saralash shart emas. Bu algoritmning javob formatini saqlash qismi ham to‘g‘rilikning bir bo‘lagidir.

## Ikkinchi qo‘lda misol: teng juftlar

Satr ababa, [0,5) intervalda uchta a va ikkita b bor. Ularning juftlari mos ravishda uch va bir, umumiy to‘rt. Har qo‘shish amali eski chastotani qo‘shadi. Boshidan oyna kengayishini yozib chiqamiz. To‘rtinchi qadamda b ning eski chastotasi bir, shuning uchun yangi b juftligi paydo bo‘ladi. Beshinchi qadamda a ning eski chastotasi ikki, shuning uchun yangi indeks ikkita oldingi a bilan juft hosil qiladi. So‘ng [1,4) intervalga o‘tamiz: ikki chetdagi a olib tashlanadi. Birinchi o‘chirishda ikkita, ikkinchisida bitta juft yo‘qoladi. Qolgan bab satrida b juftligi bittadir.

| Amal | Oyna | cnt(a,b) | Javob farqi | pairs |
|---|---|---|---:|---:|
| add 0 | a | 1,0 | 0 | 0 |
| add 1 | ab | 1,1 | 0 | 0 |
| add 2 | aba | 2,1 | +1 | 1 |
| add 3 | abab | 2,2 | +1 | 2 |
| add 4 | ababa | 3,2 | +2 | 4 |
| remove 0 | baba | 2,2 | −2 | 2 |
| remove 4 | bab | 1,2 | −1 | 1 |

## Matematik isbot

<details><summary>Oyna invariantlari va harakatlar chegarasi</summary>

Boshlanishda [L,R) bo‘sh, barcha cnt nol va pairs nol. Faraz qilamiz, joriy holat to‘g‘ri. Chap yoki o‘ng tomondan yangi indeks qo‘shilsa, u avval oynada yo‘q. Faqat shu indeksning belgisi chastotasi bittaga ortadi. Demak cnt invarianti saqlanadi. Shu indeks bilan hosil bo‘lgan teng juftlar soni oldingi bir xil belgilar soniga teng; boshqa juftlar o‘zgarmaydi. O‘chirishda olib tashlangan indeks aynan oynada bor. U bilan bog‘langan juftlar qolgan bir xil belgilar soniga teng. Ularni ayirsak pairs invarianti saqlanadi. Distinct uchun ham o‘zgarish faqat nol bilan musbat son orasidagi o‘tishda yuz beradi. Har qanday amallar ketma-ketligidan keyin induksiya bilan invariant to‘g‘ri. To‘rt sikl tugagach L=l va R=r bo‘ladi, shuning uchun javob so‘ralgan intervalga tegishli. Qayta tartiblash statik satrda natijani o‘zgartirmaydi.

Murakkablikni ko‘rsatish uchun chap bloklarning sonini taxminan n/B deb olamiz. Bir blok ichida R monoton harakat qiladi va jami n dan ko‘p masofa bosmaydi. Bloklar orasidagi o‘tishlar ham har blok uchun O(n) bilan chegaralanadi. Shunday qilib R umumiy O(n²/B+n) siljiydi. Bir blok ichidagi ketma-ket so‘rovlar L ni ko‘pi bilan B ga siljitadi, q ta so‘rov uchun O(qB). Bloklar orasida chap blok raqami ortadi. Katta sakrashlarning umumiy masofasi O(n+qB) bilan chegaralanadi, chunki blok chegaralari oldinga siljiydi va blok ichidagi og‘ish B dan oshmaydi. Umumiy harakat O(qB+n²/B+n). Har qo‘shish yoki o‘chirish doimiy vaqt bo‘lsa, shu miqdor ish bajariladi. Saralash O(q log q) qo‘shadi. n va q bir xil tartibda bo‘lsa B≈√n tanlash O((n+q)√n+q log q) beradi. q ancha boshqacha bo‘lsa B≈n/√q kabi tanlovni tajribada sinash mumkin; B butun va kamida bir bo‘lishi kerak.

</details>

## Variantlar va tanlash mezoni

Faqat yigirma oltita kichik lotin harfi mavjud bo‘lsa, yuqoridagi distinct va juftlik masalalarini prefiks chastota jadvali orqali ham yechish mumkin. Har so‘rovda har bir harf uchun ikkita prefiks qiymatini ayirib, so‘ng formula qo‘llanadi. Vaqt O(26(n+q)), xotira O(26n). Bu ko‘pincha Mo dan tezroq. Nega Mo ni o‘rganamiz? Katta alifbo, sonli massivlar, chastota bo‘yicha murakkab statistika, masalan aynan k marta uchraydigan turli qiymatlar soni kabi masalalarda har bir so‘rov uchun barcha qiymatlarni aylanib chiqish qimmat. Agar qo‘shish va o‘chirish arzon bo‘lsa, Mo ancha umumiy vosita. Belgilarni zich indekslash yoki koordinata siqish katta qiymatlar uchun massivdan foydalanishga imkon beradi.

Chastotaning chastotasi deb ataladigan ikkinchi hisoblagich ham foydali: freqCount[f] aynan f marta uchraydigan qiymatlar soni. Bitta belgi o‘zgarsa eski chastota katagini kamaytiramiz va yangi katakni oshiramiz. Nol chastotali qiymatlarni saqlash kerakmi, masalaning alifbo ta’rifiga bog‘liq. Eng katta chastotani olish uchun qo‘shimcha max ko‘rsatkich yoki bloklar kerak bo‘lishi mumkin. Har bir yangilash doimiy vaqt bo‘lsa Mo formulasi saqlanadi; agar multiset ishlatilsa, har harakat logaritmik xarajatga ega bo‘ladi. O‘zgarishlar ham berilgan variantda uchinchi o‘lcham sifatida vaqt ishlatiladigan Mo with modifications mavjud. Bunda oldingi o‘zgarishlarni qaytarish, joriy oynadagi o‘zgargan indeksni to‘g‘ri olib tashlash va qo‘shish kerak. Bu darsdagi kodlar statik variant uchundir.

## Tuzoqlar

- Javobni saralangan tartibda chiqarish noto‘g‘ri. Har so‘rovga asl id biriktiring va ans[id] ni yozing.
- R ni yopiq chegara deb hisoblash indeksdan chiqishga olib kelishi mumkin. Psevdokod yarim ochiq interval ishlatadi.
- Oynani qisqartirishni kengaytirishdan oldin bajarish kesishmaydigan intervallarda manfiy chastota keltirib chiqarishi mumkin.
- Teng juftlar soni n(n−1)/2 gacha yetadi. Java int sig‘maydi; long ishlatish lozim. Python butun sonlari avtomatik kengayadi.
- n nol yoki kichik bo‘lsa blok hajmini nol qilmang. So‘rovlar soni nol bo‘lganda javob bo‘sh bo‘lishi kerak.

## Olimpiada patternlari va mashq

Masala shartida barcha interval so‘rovlari bir vaqtning o‘zida ma’lum, yangilash yo‘q va javobni faqat bitta chegarani surish bilan arzon yangilash mumkin bo‘lsa, Mo haqida o‘ylang. Faqat summa kabi invertatsiya qilinadigan oddiy amal bo‘lsa, prefiks yig‘indi yaxshiroq. Minimum yoki maksimal qiymat so‘ralganda Sparse Table, segment daraxt yoki boshqa maxsus tuzilmani ham taqqoslang. Algoritm tanlashda so‘rovlarni qayta tartiblash mumkinmi, javoblar o‘zaro bog‘liqmi va bir qadam narxi qancha ekanini alohida yozing.

Laboratoriyada abacaba uchun yuqoridagi to‘rtta so‘rovni boshqa tartibda kiriting va B ni bir, ikki, uch qilib solishtiring. Har safar asl tartibdagi javoblar bir xil bo‘lishi shart, lekin harakatlar soni farqlanadi. Barcha harflari bir xil bo‘lgan satrda pairs formulasi oddiy binomial koeffitsiyentga aylanadi. Barcha harflari turlicha bo‘lgan satrda esa har qanday interval uchun pairs nol. Bo‘sh intervalga o‘tganda barcha chastotalar nolga qaytishi kerak. Sinov uchun bir-biridan uzoq joylashgan qisqa intervallarni tanlang; bu ko‘rsatkichlarning xavfsiz ko‘chish tartibini tekshiradi. Tasodifiy kichik satrlarda mustaqil etalon har intervaldagi i va j juftliklarini ikki siklda tekshirishi mumkin. Optimallashtirilgan dastur bilan etalon javoblarini solishtirish faqat bir necha namunaga ishonishdan ancha kuchliroq usul. Harakatlar sonini hisoblaydigan yordamchi o‘zgaruvchi qo‘shing va oddiy o‘suvchi r tartibi bilan ilon tartibini taqqoslang. Natijalar bir xil bo‘lsa ham bajarilgan ishlar soni kamayishi mumkin; bu nazariy murakkablikning doimiy koeffitsiyentlari amaliy ahamiyatga ega ekanini ko‘rsatadi.
