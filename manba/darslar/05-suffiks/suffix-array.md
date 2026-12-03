# Suffiks massiv — ikkilantirish va radix saralash

## Intuitiv g‘oya

Kutubxonada minglab kitoblar borligini tasavvur qiling. Kitobning istalgan sahifasidan boshlab yozilgan parchani qidirish kerak. Barcha sahifalardan nusxa olib, ularni alohida jildga joylashtirish juda qimmat. Buning o‘rniga kitob raqami va sahifa raqamini saqlaymiz. Parchalar matn bo‘yicha tartiblangan bo‘lsa, kerakli parchaning boshlanishini ikkilik qidiruv orqali topish mumkin. Suffiks massiv (suffix array) ham xuddi shu g‘oyaga asoslanadi. U barcha suffikslarni alohida matn sifatida emas, balki asl satrdagi boshlanish indekslari sifatida saqlaydi.

Masalan `banana` satrida `anana`, `nana` va `ana` suffikslari bor. `ana` satr ichida ikki joyda uchraydi; leksikografik saralangan suffikslar orasida shu namuna bilan boshlanuvchi ikkala suffiks yonma-yon turadi. Bunday tartibda qidirish, umumiy prefikslarni aniqlash, takrorlangan bo‘laklarni topish hamda turli bo‘laklarni sanash osonlashadi. Eng muhim savol shuki, nega barcha suffikslarni oddiy saralash o‘rniga maxsus algoritm kerak? Chunki suffikslarning umumiy uzunligi kvadratik, har bir taqqoslash esa satr uzunligigacha davom etishi mumkin. Biz uzun matnlarni emas, kichik butun sonlarni taqqoslash usulini quramiz.

## Ta’rif va konvensiyalar

Uzunligi n bo‘lgan s satrining i-suffiksi `s[i:n]`, bunda i noldan n−1 gacha. Bo‘sh suffiks odatda yakuniy massivga kiritilmaydi. Suffiks massiv SA — ushbu indekslarning shunday permutatsiyasiki, `s[SA[r]:]` leksikografik o‘suvchi tartibda joylashadi. Ikki satrni solishtirishda birinchi farqli belgi hal qiluvchi bo‘ladi; agar bittasi boshqasining prefiksi bo‘lsa, qisqasi kichik hisoblanadi. Masalan `a` satri `ana` dan oldin, `ana` esa `anana` dan oldin keladi. Indeks va saralangan o‘rin turli koordinatalar: SA[r] boshlanish, rank[i] esa i-suffiksning o‘rni. Yakunda `rank[SA[r]]=r` va `SA[rank[i]]=i`.

Algoritm vaqtida rank so‘zi yana bir ma’noda ishlatiladi: hali to‘liq suffiks emas, ma’lum uzunlikdagi prefiksning ekvivalentlik sinfi. Shu sabab oraliq ranklar teng bo‘lishi mumkin. Masalan `banana` da barcha `a` bilan boshlanadigan bo‘laklarning bir belgili ranki bir xil. To‘liq suffikslar esa turli uzunlik yoki belgilar sabab bir-biridan farqli; yakuniy ranklar noyob. Bu ikki holatni ajratish koddagi erta to‘xtash shartini tushunishga yordam beradi.

## Taqqoslashli ikkilantirish

Ikkilantirish (prefix doubling) algoritmida avval uzunligi bir bo‘lgan prefikslarni belgi kodi orqali tartiblaymiz. k uzunlikdagi sinflar tayyor bo‘lsin. Uzunligi ikki k bo‘lgan prefiks ikki bo‘lakdan iborat. Birinchi bo‘lakning ranki `rank[i]`, ikkinchisiniki `rank[i+k]`. Agar ikkinchi bo‘lak boshlanishi satr tashqarisida bo‘lsa, minus bir qiymatini ishlatamiz. U har qanday haqiqiy rankdan kichik bo‘lishi shart. Endi barcha indekslarni shu juftlik bo‘yicha saralaymiz; teng juftliklarga teng yangi sinf, farqli juftliklarga ketma-ket ortuvchi sinf beramiz.

```text
rank[i] = belgi kodi
SA = 0, 1, ..., n-1
k = 1
while k < n:
    SA ni (rank[i], rank[i+k] yoki -1) bo‘yicha sarala
    new_rank[SA[0]] = 0
    yonma-yon juftlarni solishtirib sinf ber
    rank = new_rank
    k = 2*k
    barcha sinflar turli bo‘lsa to‘xta
```

Tenglikni tekshirishda eski rank massivi ishlatiladi. Yangi rankni eski massivga darhol yozsak, keyingi juftliklar boshqa bosqichning qiymatlarini ko‘rib qoladi. Python tuple kaliti juda qulay, Java comparator esa ikki butun sonni xavfsiz `Integer.compare` yordamida solishtirishi mumkin. Birinchi kalit farqli bo‘lsa, ikkinchi kalitga qarash kerak emas. Ikkilantirishning har bosqichi avvalgi bilimni qayta ishlatadi; satrlarning o‘zi nusxalanmaydi.

## Birinchi qo‘lda misol: banana

Quyidagi ranklarda `a=0`, `b=1`, `n=2` deb olamiz. k=1 bosqichida ikki belgili prefikslar saralanadi.

| i | suffiks | eski juft | yangi rank |
|---|---|---|---|
| 5 | a | (0,−1) | 0 |
| 1 | anana | (0,2) | 1 |
| 3 | ana | (0,2) | 1 |
| 0 | banana | (1,0) | 2 |
| 2 | nana | (2,0) | 3 |
| 4 | na | (2,0) | 3 |

Teng bo‘lgan indekslar ichida tartib ixtiyoriy: ular keyingi bosqichda ajraladi. Yangi rank asl indeks bo‘yicha `[2,1,3,1,3,0]`. Endi k=2, ya’ni uzunligi to‘rtgacha bo‘lgan prefiksni ifodalaydigan ikkita sinfni solishtiramiz.

| saralangan i | juft | yangi rank |
|---|---|---|
| 5 | (0,−1) | 0 |
| 3 | (1,0) | 1 |
| 1 | (1,1) | 2 |
| 0 | (2,3) | 3 |
| 4 | (3,−1) | 4 |
| 2 | (3,3) | 5 |

Natija SA = `[5,3,1,0,4,2]`. Barcha sinflar noyob bo‘ldi, shuning uchun k ni yana oshirish shart emas. To‘liq suffiksning oxirigacha tekshirmagan bo‘lsak ham, allaqachon farqli prefikslarning tartibi keyingi belgilar bilan o‘zgarmaydi. Laboratoriyada aynan shu bosqichlarni boshqa satr uchun ham hisoblab ko‘ring.

<details><summary>To‘g‘rilik isboti</summary>

Induksiya invarianti: k uzunlikkacha qisqartirilgan suffikslarning leksikografik tartibi va tengligi eski sinflar orqali to‘liq ifodalangan. k bir bo‘lganda belgilar kodi tartibiga ko‘ra invariant to‘g‘ri. Induksiya qadamida uzunligi ikki k gacha bo‘lgan ikkita bo‘lakni qaraymiz. Agar ularning birinchi k belgisi farq qilsa, induksiya farazi bo‘yicha birinchi rank tartibni to‘g‘ri belgilaydi. Agar birinchi bo‘laklar teng bo‘lsa, qolgan k gacha belgilar tartibi ikkinchi rank yordamida aniqlanadi. Satr tugagan joyda maxsus kichik rank ishlatilishi qisqa prefiksning oldin kelishini kafolatlaydi. Demak juftlar tartibi aynan kerakli leksikografik tartib. Teng juftlar yangi sinfga birgalikda tushadi, boshqa juftlar qat’iy katta sinf oladi. Invariant ikki k uchun ham saqlanadi.

k satr uzunligiga yetganda har bir qisqartirilgan suffiks butun suffiksga teng. Shuning uchun indekslar kerakli tartibda. Agar bundan oldin barcha sinflar turli bo‘lib qolsa, har juft suffiks orasida hozirgi prefiks ichida hal qiluvchi farq mavjud; davomni ko‘rish tartibni o‘zgartira olmaydi. Shunday qilib erta to‘xtash ham to‘g‘ri. n nol yoki bir bo‘lganda indekslar ro‘yxati allaqachon javob, bosqich talab qilinmaydi.

</details>

## Radix usuli: ikkinchi rankni oldindan saralash

Taqqoslashli saralash har bosqichda n log n vaqt oladi. Bosqichlar soni log n, jami O(n log² n). Bu chegarani O(n log n) ga tushirish uchun ranklar n dan kichik butun son ekanidan foydalanamiz. Sanash saralashi (counting sort) bir kalitning chastotasini hisoblaydi, prefiks yig‘indisi orqali har bucket uchun boshlanish o‘rnini aniqlaydi va elementlarni barqaror tartibda joylashtiradi. Juftlikni radix saralashda avval ikkinchi kalit, keyin birinchi kalit bo‘yicha barqaror saralash kifoya.

Arxivdagi radix dasturi biroz boshqacha, samarali formuladan foydalanadi. Satr oxiriga alifbodagi hamma belgidan kichik va satrda uchramaydigan sentinel qo‘shiladi. Kodda NUL, laboratoriyada kichik lotin harflaridan kichik dollar belgisi ishlatiladi. Hosil bo‘lgan t satrning siklik siljishlari saralanadi. Sentinel birinchi farqli belgi sifatida har qanday noto‘liq suffiksni kichikroq qiladi, shu sabab siklik tartib asl suffiks tartibiga mos keladi. Sentinel bilan boshlanuvchi siljish yakunda olib tashlanadi.

p hozir k uzunlikdagi siklik bo‘laklar tartibi, c ularning sinfi, N sentinel bilan uzunlik bo‘lsin. `shifted[j]=(p[j]−k+N) mod N` qiymatini olamiz. Shifted elementining ikkinchi yarmi aynan p[j] dan boshlanadi, demak ikkinchi ranklar allaqachon o‘suvchi tartibda. Barqaror counting sort orqali birinchi `c[shifted[j]]` kalitini saralash yetarli. So‘ng yangi sinflar `(c[i],c[(i+k) mod N])` juftlarini solishtirib beriladi. Bu variantda tashqarida minus bir rank yo‘q, chunki sentinel bor va indekslar siklik.

## Ikkinchi qo‘lda misol: aba$

| bosqich | p (tartib) | c (asl indeksda) |
|---|---|---|
| belgilar, k=1 | 3 0 2 1 | 1 2 1 0 |
| siljitish, k=1 | 2 3 1 0 | 1 2 1 0 |
| barqaror bucket | 3 2 0 1 | 2 3 1 0 |

Boshlang‘ich teng `a` lar ichida indeks tartibi olingan. Siljitilgan ro‘yxatda ikkinchi kalitlar 0,1,1,2 tartibida. Birinchi rank bo‘yicha bucketga qo‘yilganda 3 birinchi bo‘ladi, `a` sinfida 2 indeks 0 dan oldin saqlanadi. Shunday qilib `$`, `a$ab`, `aba$`, `ba$a` tartibi kelib chiqadi. Noyob sinflar yetarli; sentinel indeksi chiqarilgach `[2,0,1]` olinadi. Asl suffikslar `a`, `aba`, `ba` bo‘lib, ularning tartibi mos.

<details><summary>Radix to‘g‘riligi va vaqt isboti</summary>

Bir xil birinchi kalitli elementlarning ikkinchi kalit bo‘yicha avvalgi tartibi barqaror joylashuvda saqlanadi. Birinchi kaliti turli elementlar esa bucketlarning ketma-ketligi bilan to‘g‘ri joylashadi. Shu bilan juftlarning to‘liq tartibi hosil bo‘ladi. Siklik juftlar invariantini oddiy ikkilantirish isbotidagi kabi induksiya bilan ko‘rsatish mumkin. Sentinel yagona bo‘lgani uchun ikkita turli siljishni taqqoslashda ikkalasi bir vaqtning o‘zida sentinelga yetmaydi; farq sentinelgacha yoki sentinelning o‘zida paydo bo‘ladi. Shuning uchun wrap-around belgilar natijani o‘zgartirmaydi.

Har bosqichda shifted, chastota, bucket boshlanishi va yangi sinflar uchun chiziqli yurishlar bor. N uzunlikli massivlar qayta ishlatiladi. Dastlabki belgi saralashi taqqoslashli bo‘lsa O(N log N), qat’iy kichik alifboda counting sort bilan O(N+σ). Har ikkisi umumiy O(N log N) chegaraga mos. Massivlarni barcha bosqichlar uchun saqlamasak yordamchi xotira O(N). Vizualizator esa o‘quv maqsadida tarixni saqlaydi, shuning uchun uning xotirasi judge dasturi murakkabligiga teng deb hisoblanmaydi.

</details>

## Amaliy kod va optimallashtirish

Python tuple saralashi ichki optimallashtirilgan Timsortdan foydalanadi. Kichik n da sodda variant tezroq chiqishi mumkin: radixda bir nechta Python sikllari, massiv ajratish va indekslash mavjud. Shuning uchun nazariy murakkablikka qo‘shimcha benchmark ham kerak. Java Integer massivida boxing va comparator chaqiruvlari ko‘p; counting sort variantida oddiy int massivlari yaxshi mahalliylik beradi. Har yangi bosqichda O(n) massiv ajratish mumkin, lekin ko‘p xotira bosimi bo‘lsa ikkita rank massivini navbat bilan ishlatish foydali. Dastlab to‘g‘ri invariantga e’tibor bering, keyin profil orqali haqiqiy bottleneckni aniqlang.

Kirishda Unicode ishlatilsa Python satr indeksi kod nuqtasi, Java char esa UTF-16 birlik ekanini eslang. Bu darsdagi judge kodlari kichik lotin alifbosiga mo‘ljallangan. Unicode uchun Java codePoints massiviga o‘tish, sentinel qiymatini butun sonlar orqali alohida tanlash kerak. Ranklarni koordinata siqish orqali barcha alifbo belgilarini kichik butun sonlarga xaritalash ham mumkin. Bu o‘zgarish algoritmning induktiv invariantini buzmaydi.

## Qidiruv va kengaytmalar

SA qurilgandan keyin p namuna uchun ikkita chegara topamiz: p bilan boshlanuvchi eng kichik suffiks o‘rni va oxirgi mos suffiksdan keyingi o‘rin. Bir taqqoslash ko‘pi bilan m belgi ko‘rsa, so‘rov O(m log n). Natijalarni chiqarish k ta uchrash uchun qo‘shimcha O(k). Namunaning matnda bo‘lishi uchun KMP ham ishlaydi, lekin bitta matnda ko‘p turli so‘rov bo‘lsa SA qayta ishlatilishi foydali. Aho–Corasick esa barcha namunalar oldindan ma’lum bo‘lganda kuchliroq bo‘lishi mumkin. LCP va RMQ qo‘shilsa ayrim qidiruvlar tezlashtiriladi; keyingi dars buning asosini beradi.

Turli qism satrlar, eng uzun takrorlangan bo‘lak va leksikografik k-chi qism satr masalalarida suffikslarni saralash natijasida bir xil boshlang‘ich belgilar guruhlanishi asosiy xususiyat. Bir satrning barcha bo‘laklarini set ga joylash bilan solishtirganda bu katta yutuq. Biroq dinamik o‘zgartirishlar uchun oddiy suffix array mos emas: bitta belgi o‘zgarishi ko‘p suffikslarning tartibini o‘zgartirishi mumkin.

## Tuzoqlar va olimpiada patternlari

- **TUZOQ:** rankni o‘sha massivga yozmang; eski bosqich qiymatlari aralashadi.
- **TUZOQ:** sentinel alifbodagi eng kichik noyob qiymat bo‘lsin; oddiy kirishda uchraydigan belgi tanlamang.
- **TUZOQ:** barqaror bucket sharti buzilsa ikkinchi rank tartibi yo‘qoladi.
- **TUZOQ:** SA o‘rni bilan satr indeksini almashtirmang; `rank[SA[r]]` ni tekshiring.
- **TUZOQ:** barcha suffikslarni substring qilib saqlash kvadratik xotira talab qilishi mumkin.

Olimpiada shartidagi “k-chi leksikografik bo‘lak”, “eng uzun takror”, “turli qism satrlar”, “statik matnda ko‘plab namuna qidiruvlari” iboralari ushbu tuzilmani o‘ylashga sabab bo‘ladi. Avval shartdagi n, so‘rovlar soni va xotirani aniqlang. Faqat bitta namuna bo‘lsa murakkab SA qurish o‘rniga KMP yoki Z yetishi mumkin. Satr davrini topishda ham prefiks funksiyasi ancha sodda. Kuchli algoritm tanlash har doim eng murakkabini tanlash emas.

## Mustaqil mashq

Avval `aaaa` uchun bosqichlarni qog‘ozda hisoblang. Bir belgili sinflar bir xil bo‘lsa ham oxirga yaqin bo‘laklar qisqaligi tufayli ajraladi. Keyin `abcde` uchun qaysi bosqichda erta to‘xtash mumkinligini toping. Har bir holatda SA permutatsiya ekanini, yonma-yon suffikslar tartibda ekanini va rank teskari xarita bo‘lishini tekshiring. Brute-force etalon sifatida kichik satrlarda `sorted(range(n), key=lambda i:s[i:])` yozish mumkin. Buni katta n uchun ishlatmang: test etaloni tez bo‘lishi shart emas, lekin mustaqil va tushunarli bo‘lishi kerak.
