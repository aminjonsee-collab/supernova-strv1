# Manacher algoritmi

## Intuitiv g‘oya: ko‘zgu hisobidan yutish

Markazdan kengaytirish bir xil juft belgilarni ko‘p marta tekshirishi mumkin. Ayniqsa `aaaaaaaa` kabi satrda har bir markaz yana deyarli butun satrni ko‘rib chiqadi. Manacher algoritmi (Manacher's algorithm) simmetriyaning o‘zidan foydalanib, oldingi markazlarda topilgan ma’lumotni keyingi markazlarga ko‘chiradi. Tasavvur qiling, katta simmetrik rasmning chap tomonidagi kichik bir naqshni o‘lchab bo‘lgansiz. Agar o‘sha naqsh butunlay katta rasm ichida bo‘lsa, o‘ng tomondagi aksini qayta o‘lchashning hojati yo‘q. Faqat katta rasm chegarasidan tashqariga chiqadigan qism tekshirilishi kerak. Algoritmda katta rasm eng o‘nggacha yetgan palindrom bo‘ladi.

Bu yondashuv Z-funksiyadagi oynaga o‘xshaydi: oldingi tekshiruvlar yaratgan oyna ichidan kafolatlangan ma’lumot olinadi. Farqi shundaki, Z-funksiyada oyna satr prefiksiga teng, Manacher oynasi esa o‘z markaziga nisbatan simmetrik. Shuning uchun ko‘chiriladigan indeks ham akslantirish orqali topiladi. Birinchi marta ko‘rganda radius formulalari murakkab tuyulishi mumkin, ammo ularni interval chegaralaridan mustaqil chiqarish mumkin. Darsda ajratgich qo‘shilgan yordamchi satr o‘rniga toq va juft radiuslarni ikki alohida massivda saqlaymiz; bu indekslarni asl satr bilan bevosita bog‘lash imkonini beradi.

## Radiuslarning qat’iy ta’rifi

Noldan indekslangan `s` satrida `d1[i]` toq markaz radiusi bo‘lsin. U eng katta shunday musbat `k` ki, yopiq `[i-k+1,i+k-1]` interval palindrom. Markazning o‘zi hisobga olinadi, demak bo‘sh bo‘lmagan satrda har bir toq radius kamida birga teng. Interval uzunligi `2k-1`. Juft radius `d2[i]` esa `i-1` bilan `i` orasidagi markaz uchun eng katta manfiy bo‘lmagan `k`; uning yopiq intervali `[i-k,i+k-1]`. Uzunligi `2k`. Juft radius nol bo‘lishi mumkin, masalan ikkita yonma-yon harf farqli bo‘lsa. `d2[0]` har doim nol, chunki satrning chap tomonida belgi yo‘q.

Har bir radiusning kichik qiymatlari ham palindrom hosil qiladi. Toq markaz uchun `1..d1[i]`, juft markaz uchun `1..d2[i]` bo‘lgan har bir qiymat aynan bitta bo‘sh bo‘lmagan intervalga mos keladi. Shu sabab barcha palindromlarning uchrash soni ikki massiv elementlarining yig‘indisiga teng. Eng uzun toq bo‘lak uzunligi `2*max(d1)-1`, eng uzun juft bo‘lak `2*max(d2)`; bo‘sh satrni alohida ko‘rish kerak. Radiuslar bilan markazlar ma’lum bo‘lsa, asl bo‘lak indekslarini qayta tiklash oson. Har bir markazning radiusini bitta qiymat bilan ifodalash kvadratik sonli palindromlarni chiziqli hajmdagi ma’lumotga siqadi.

## Eng o‘ng palindrom va ko‘zgu indeksi

Har bir o‘tishda avvalgi markazlar orasida o‘ng chekkasi eng katta bo‘lgan palindromning yopiq chegaralarini `l,r` saqlaymiz. Dastlab `l=0, r=-1`; bu bo‘sh oynani bildiradi. Agar joriy `i` indeksi oynadan tashqarida bo‘lsa, toq radiusni birdan, juft radiusni noldan boshlaymiz. Agar `i` oyna ichida bo‘lsa, uning akslangan markazi allaqachon hisoblangan. Toq holatdagi aks `j=l+r-i`; juft markazning geometrik nuqtasi `i-1/2` bo‘lgani uchun akslangan butun indeks `j=l+r-i+1` bo‘ladi. Ko‘zgu radiusi butunligicha ko‘chishi har doim ham mumkin emas, chunki joriy markazning o‘ng tomonida oyna chegarasidan tashqariga chiqish ehtimoli mavjud.

Shuning uchun boshlang‘ich radius `min(d[j],r-i+1)` bo‘ladi. Toq va juft formuladagi bir xil `r-i+1` ifodasi eng o‘ng qamrab olingan indeks `i+k-1` ekanidan kelib chiqadi. Agar ko‘zgu radiusi bu chegaradan kichik bo‘lsa, keyingi belgilar oynaning ichida mos kelmasligi ham oldindan ma’lum. Agar radius aynan chegaragacha yetsa, keyingi juft haqida hech qanday ma’lumot yo‘q: uni tekshiramiz. Muvaffaqiyatli tashqi kengayish o‘ng chegarani oldinga suradi. Yangi palindrom eng o‘nggacha yetgan bo‘lsa, oynani yangilaymiz, aks holda oldingi oynani saqlaymiz. Har bir paritet uchun oynani alohida yuritish kerak.

## Psevdokod

```text
for e in {0,1}:          # 0 toq, 1 juft
    d = n ta nol
    l = 0; r = -1
    for i = 0 .. n-1:
        if i > r: k = 1-e
        else: k = min(d[l+r-i+e], r-i+1)
        while i-k-e >= 0 and i+k < n and s[i-k-e] == s[i+k]:
            k += 1
        d[i] = k
        if i+k-1 > r:
            l = i-k+1-e
            r = i+k-1
    radius[e] = d
```

Bu shaklda `e` tur ko‘rsatkichi yordamida umumiy sikl yoziladi. Toq holatda tekshiriladigan navbatdagi juft `i-k` va `i+k`; juft holatda `i-k-1` va `i+k`. Yangilash formulasi ham shundan kelib chiqadi. Birinchi marta o‘rganuvchi uchun ikkita alohida sikl yozish ham yaxshi usul, chunki paritetlar orasida bitta indeks siljishi borligini tushunish osonlashadi. Dasturlarda barcha indekslar nol asosli. Tashqi so‘rovlar yarim ochiq interval shaklida beriladi, ichki radius oynasi esa yopiq; bu ikki konvensiyani kodda aniq ajratish zarur.

## To‘g‘rilik va chiziqli vaqt isboti

<details><summary>Ko‘zgu lemmasi va amortizatsiyalangan isbot</summary>

Induksiya farazi: joriy markazdan oldingi barcha radiuslar to‘g‘ri va saqlangan oyna ulardan eng o‘nggacha yetgan palindrom. Oyna ichidagi simmetrik indekslar teng. Joriy markazning ko‘zgu markazi bo‘yicha ma’lum radiusini olaylik. Ikki palindrom xossasini qo‘llasak, ko‘zgu markazidagi simmetrik juftlarning aksi joriy markazda ham teng. Faqat bu juftlar saqlangan oyna ichida bo‘lgandagina ushbu dalil ishlaydi. Shuning uchun kichik qiymatni olish kafolatlangan radius beradi.

Agar ko‘zgu radiusi oyna cheklovidan qat’iy kichik bo‘lsa, undan keyingi juft oynaning ichida bo‘ladi va ko‘zgu markazida aynan nomoslik sabab radius tugagan. Akslantirish bu nomoslikni joriy markazga ham ko‘chiradi. Agar ko‘zgu radiusi oyna chegarasiga yetsa yoki undan katta bo‘lsa, keyingi juft tashqarida bo‘ladi, shu sabab tekshiruv zarur. Algoritm avval isbotlangan radiusdan boshlab barcha qo‘shimcha mos juftlarni topadi va birinchi nomoslik yoki satr chegarasida to‘xtaydi. Demak, saqlangan radius maksimal. Oyna yangilansa ham induksiya farazi keyingi markaz uchun saqlanadi. Bu barcha radiuslarning to‘g‘riligini isbotlaydi.

Har bir markazga doimiy tayyorgarlik xarajati ketadi. Agar ichki sikl muvaffaqiyatli bo‘lsa, u avvalgi o‘ng chegaradan tashqaridagi yangi belgi juftini qamrab oladi; ichkarida tugaydigan ko‘zgu radiusi esa birinchi tekshiruvdayoq to‘xtaydi. Har muvaffaqiyatli qo‘shimcha kengayish umumiy eng o‘ng chegarani kamida bitta pozitsiya oldinga siljitadi deb hisoblash mumkin. Chegara chapga qaytmaydi va satr uzunligidan oshmaydi. Muvaffaqiyatsiz tekshiruvlar soni esa markazlar sonidan ko‘p emas. Har bir paritet uchun umumiy vaqt chiziqli, ikkita paritetning yig‘indisi ham `O(n)`. Bu oddiy ichma-ich sikl ko‘rinishiga qaramay kvadratik emasligini izohlaydi.

</details>

## Radiuslardan aniq interval so‘rovlariga

Agar satr o‘zgarmasa, palindrom tekshirishning ko‘p so‘rovli varianti uchun Manacher ayniqsa foydali. `[a,b)` uzunligi `k=b-a` bo‘lsin. Bo‘sh interval har doim palindrom. Toq uzunlikda markaz `(a+b)//2` va talab qilinadigan radius `(k+1)//2`. Juft uzunlikda markaz indeksi ham `(a+b)//2`, lekin talab qilinadigan radius `k//2` va `d2` massividan olinadi. Agar saqlangan radius talab qilinganidan kam bo‘lmasa, butun interval palindrom bo‘ladi. Aks holda shu intervalning ichida kamida bitta mos kelmaydigan juft bor. Bu usul hashga o‘xshab ehtimoliy natija bermaydi; hech qanday kolliziya bo‘lmaydi.

Ikkinchi dastur aynan shu so‘rovlarni bajaradi. Tayyorgarlik vaqti `O(n)`, har bir so‘rovning vaqti `O(1)`. Umumiy vaqt `O(n+q)`, radiuslar xotirasi `O(n)`. Natijalarni satrga birlashtirish va kirish qatorlarini saqlash xotirasi bunga alohida qo‘shiladi. Dinamik satrda esa bitta belgi o‘zgarsa, ko‘plab radiuslar ham o‘zgarishi mumkin; oddiy Manacher tuzilmasini samarali yangilab bo‘lmaydi. Bunday holatda keyingi hash darsidagi segment daraxt g‘oyasi foydali, lekin ehtimoliy tenglikka tayanishini hisobga olish kerak.

## Tuzoqlar

- **Toq radiusni uzunlik deb qabul qilish.** Markaz hisobga olinganligi sabab uzunlik ikki radiusdan bir kam.
- **Juft ko‘zguda birni unutish.** Juft markaz harf orasida joylashadi; aks indeksi `l+r-i+1` bo‘lishi kerak.
- **Oynaning r chegarasini chalkashtirish.** Bu darsda r yopiq, shu sabab `r-i+1` ishlatiladi.
- **Ko‘zgu qiymatini to‘liq ko‘chirish.** Oynadan tashqaridagi belgilar hali tekshirilmagan; minimum zarur.
- **Bo‘sh so‘rovda massivga murojaat.** Ayniqsa `[n,n)` uchun markaz n ga teng, oldindan bo‘sh holatni qaytaring.

## Olimpiada patternlari va variantlar

- `n` yuz ming yoki undan katta va palindrom uchrashlari soni so‘ralgan: radiuslar yig‘indisini `long` da hisoblang.
- Eng uzun palindrom uchun toq va juft maksimal uzunliklarni taqqoslang. Tenglik qoidasi bo‘lsa, boshlanish indekslarini ham hisoblang.
- Statik satrda juda ko‘p palindrom so‘rovlari: radiuslarni bir marta hisoblab, har bir intervalni doimiy vaqtda aniq tekshiring.
- Har uzunlikdagi palindromlar soni kerak bo‘lsa, radius chastotalaridan suffiks yig‘indilarini tuzing. Masalan toq radius kamida uch bo‘lgan markazlarning har biri uzunligi besh palindrom beradi.

Ajratgichli variantda asl satr orasiga maxsus belgi kiritilib, hamma markazlar toq markazga aylantiriladi. Ajratgich asl alifboda bo‘lmasligi yoki sentinel sifatida xavfsiz ifodalanishi lozim. Uning radiusidan asl intervalni tiklash uchun qo‘shimcha indeks formulalari kerak. Mazkur darsdagi ikki massivli usul bu noaniqlikdan qochadi. Manacher turli palindrom yozilishlarini ajratmaydi; ikkita markazda bir xil matn kelishi mumkin. Bunday savol Eertree yoki boshqa tuzilma bilan yechiladi. O‘zaro ustma-ust palindromlar oddiy radius yig‘indisida to‘g‘ri hisoblanadi, chunki ular alohida intervallardir.

## Mustaqil tekshiruv

Har bir toq va juft radiusni kichik satrda oddiy markazdan kengaytirish bilan solishtirish algoritmning barcha ichki natijalarini tekshirishga yordam beradi. Faqat radiuslar yig‘indisini tekshirishda ikki noto‘g‘ri qiymat bir-birini tasodifan qoplashi mumkin. Barcha interval so‘rovlarini ham satrni teskari o‘qish bilan solishtiring. Bir xil harflar, juft to‘liq simmetriya, toq to‘liq simmetriya, navbatlashuvchi harflar va bitta belgili satrlar ko‘zgu formulasining turli holatlarini qamrab oladi. Katta bir xil harfli satr esa algoritm haqiqatan chiziqli ishlashini kuzatish uchun yaxshi stress sinovidir.

## Qadamma-qadam ishlangan misollar

### Misol 1: Toq simmetriya va ko‘zgu

Kirish satri: `abacaba`. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| Tur | i | Eski oyna | Ko‘zgu | Kafolat | Radius | Yangi oyna | Izoh |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toq | 0 | [0,-1] | — | 1 | 1 | [0,0] | Boshlang‘ich radius 1; 0 ta tashqi teng juft qo‘shildi. 1 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 1 | [0,0] | — | 1 | 2 | [0,2] | Boshlang‘ich radius 1; 1 ta tashqi teng juft qo‘shildi. 2 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 2 | [0,2] | 0 | 1 | 1 | [0,2] | Boshlang‘ich radius 1; 0 ta tashqi teng juft qo‘shildi. 1 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 3 | [0,2] | — | 1 | 4 | [0,6] | Boshlang‘ich radius 1; 3 ta tashqi teng juft qo‘shildi. 4 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 4 | [0,6] | 2 | 1 | 1 | [0,6] | Boshlang‘ich radius 1; 0 ta tashqi teng juft qo‘shildi. 1 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 5 | [0,6] | 1 | 2 | 2 | [0,6] | Boshlang‘ich radius 2; 0 ta tashqi teng juft qo‘shildi. 2 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 6 | [0,6] | 0 | 1 | 1 | [0,6] | Boshlang‘ich radius 1; 0 ta tashqi teng juft qo‘shildi. 1 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 0 | [0,-1] | — | 0 | 0 | [0,-1] | Boshlang‘ich radius 0; 0 ta tashqi teng juft qo‘shildi. 0 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 1 | [0,-1] | — | 0 | 0 | [1,0] | Boshlang‘ich radius 0; 0 ta tashqi teng juft qo‘shildi. 0 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 2 | [1,0] | — | 0 | 0 | [2,1] | Boshlang‘ich radius 0; 0 ta tashqi teng juft qo‘shildi. 0 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 3 | [2,1] | — | 0 | 0 | [3,2] | Boshlang‘ich radius 0; 0 ta tashqi teng juft qo‘shildi. 0 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 4 | [3,2] | — | 0 | 0 | [4,3] | Boshlang‘ich radius 0; 0 ta tashqi teng juft qo‘shildi. 0 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 5 | [4,3] | — | 0 | 0 | [5,4] | Boshlang‘ich radius 0; 0 ta tashqi teng juft qo‘shildi. 0 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 6 | [5,4] | — | 0 | 0 | [6,5] | Boshlang‘ich radius 0; 0 ta tashqi teng juft qo‘shildi. 0 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |

**Natija:** 12. Toq radiuslar 1, 2, 1, 4, 1, 2, 1 bo‘ladi. Uch indeksda butun satrni qamrab oluvchi oyna topilgach, to‘rt indeksning ko‘zgusi ikki, besh indeksning ko‘zgusi bir, olti indeksning ko‘zgusi nol. To‘rt indeksda radius birdan katta bo‘lmaydi, chunki simmetrik nomoslik oyna ichida mavjud. Besh indeksda ko‘zgu radiusi ikkiga teng va o‘ng chegara ham faqat shuncha joy beradi. Juft radiuslar nol. Umumiy uchrashlar soni o‘n ikki. Shu qiymat markazdan kengaytirish natijasiga teng.

### Misol 2: Eng yomon oddiy holatda ko‘zgu yordam beradi

Kirish satri: `aaaaaa`. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| Tur | i | Eski oyna | Ko‘zgu | Kafolat | Radius | Yangi oyna | Izoh |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Toq | 0 | [0,-1] | — | 1 | 1 | [0,0] | Boshlang‘ich radius 1; 0 ta tashqi teng juft qo‘shildi. 1 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 1 | [0,0] | — | 1 | 2 | [0,2] | Boshlang‘ich radius 1; 1 ta tashqi teng juft qo‘shildi. 2 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 2 | [0,2] | 0 | 1 | 3 | [0,4] | Boshlang‘ich radius 1; 2 ta tashqi teng juft qo‘shildi. 3 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 3 | [0,4] | 1 | 2 | 3 | [1,5] | Boshlang‘ich radius 2; 1 ta tashqi teng juft qo‘shildi. 3 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 4 | [1,5] | 2 | 2 | 2 | [1,5] | Boshlang‘ich radius 2; 0 ta tashqi teng juft qo‘shildi. 2 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Toq | 5 | [1,5] | 1 | 1 | 1 | [1,5] | Boshlang‘ich radius 1; 0 ta tashqi teng juft qo‘shildi. 1 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 0 | [0,-1] | — | 0 | 0 | [0,-1] | Boshlang‘ich radius 0; 0 ta tashqi teng juft qo‘shildi. 0 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 1 | [0,-1] | — | 0 | 1 | [0,1] | Boshlang‘ich radius 0; 1 ta tashqi teng juft qo‘shildi. 1 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 2 | [0,1] | — | 0 | 2 | [0,3] | Boshlang‘ich radius 0; 2 ta tashqi teng juft qo‘shildi. 2 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 3 | [0,3] | 1 | 1 | 3 | [0,5] | Boshlang‘ich radius 1; 2 ta tashqi teng juft qo‘shildi. 3 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 4 | [0,5] | 2 | 2 | 2 | [0,5] | Boshlang‘ich radius 2; 0 ta tashqi teng juft qo‘shildi. 2 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |
| Juft | 5 | [0,5] | 1 | 1 | 1 | [0,5] | Boshlang‘ich radius 1; 0 ta tashqi teng juft qo‘shildi. 1 ta bo‘sh bo‘lmagan palindrom shu markazga tegishli. |

**Natija:** 21. Hamma harf teng bo‘lsa, oddiy kengayish kvadratik ishlaydi. Manacher oldin hisoblangan ichki radiusni qayta ishlatadi. Toq massiv 1, 2, 3, 3, 2, 1; juft massiv 0, 1, 2, 3, 2, 1. Masalan juft markaz uch butun satrni qamrab oladi, keyingi juft markaz to‘rt esa ko‘zgu orqali radius ikki oladi. Ikkala massiv yig‘indisi yigirma bir; bu oltita belgining barcha bo‘sh bo‘lmagan intervallari soniga teng. So‘rov [1,5) uchun uzunlik to‘rt va markaz uch: juft radius kamida ikki bo‘lgani sabab javob ha.

