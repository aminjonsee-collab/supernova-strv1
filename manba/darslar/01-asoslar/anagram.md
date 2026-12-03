# Harflar bo‘yicha prefiks yig‘indilar va anagrammalar

## Dars maqsadi va intuitiv g‘oya

Omborda bir necha turdagi mahsulot bor deb tasavvur qiling. Har kun oxirida jami qancha olma, nok va uzum kelganini yozib borasiz. Keyinchalik ma'lum kunlar oralig‘ida qancha olma kelganini topish uchun har bir kunni qayta sanash shart emas: oxirgi jamidan boshlanishdan oldingi jamini ayirasiz. Prefiks yig‘indi (prefix sum) ham xuddi shunday ishlaydi. Satrda har bir belgi uchun alohida jamlanma yuritish orqali istalgan intervalning harf tarkibini tez topish mumkin.

Anagramma (anagram) masalasida belgilar tartibi emas, har bir belgi necha marta uchragani muhim. Masalan, `aabc` va `caba` anagramma, chunki a ikki marta, b va c bir martadan uchraydi. Lekin `abcc` ularning anagrammasi emas. Bunday masalalarda satrlarni qayta-qayta saralash o‘rniga chastota vektori (frequency vector) bilan ishlash ancha qulay. Darsda o‘zgarmas satrga ko‘p interval so‘rovlari, uzunligi ma'lum bo‘lgan anagramma oynalari va belgilar pariteti haqida o‘rganamiz.

## Qat'iy ta'riflar

s uzunligi n bo‘lgan, kichik lotin harflaridan tashkil topgan satr bo‘lsin. `P[i][c]` — s ning dastlabki i ta belgisi orasida c harfi necha marta uchragani. i=0 bo‘lganda prefiks bo‘sh, barcha qiymatlar nol. i=1 bo‘lganda birinchi belgi hisoblangan. Demak P ning n+1 ta qatori bo‘ladi, satrning o‘zida esa n ta indeks bor. Bu qo‘shimcha qator interval formulasini chegaralarda bir xil ishlatishga imkon beradi.

[l,r) yarim ochiq intervaldagi c harfi soni `P[r][c] - P[l][c]`. Masala 1 dan boshlanuvchi yopiq [L,R] indekslar bersa, nol asosli yarim ochiq interval [L−1,R) ga aylanadi. Shu sabab formula `P[R][c] - P[L-1][c]`. Intervallarni o‘zgartirishni bir marta, kirishni o‘qishda bajarish ko‘p xatolarni kamaytiradi.

Chastota vektori — har bir harfning sonini saqlovchi 26 elementli massiv. Ikki satr anagramma bo‘lishi uchun ularning barcha chastotalari teng bo‘lishi zarur va yetarli. Zarur, chunki belgilarni qayta tartiblash ularning sonini o‘zgartirmaydi. Yetarli, chunki har ikki satrni bir xil alifbo tartibida saralasak, har bir harfning soni tengligi natijaviy tartiblangan satrlarni teng qiladi.

Bit niqobi (bitmask) esa chastotaning hammasini emas, faqat mavjudlik yoki juft-toqlikni saqlashi mumkin. 26 harf uchun 26 bit yetarli. Biroq bit niqobi `a` va `aaa` kabi turli miqdorlarni bir xil paritetga aylantirishi mumkin. Shuning uchun to‘liq anagramma tengligini faqat paritet bilan tekshirib bo‘lmaydi.

## Misol 1: prefiks jadvali

`abacaba` satrini olaylik. Faqat a, b, c kataklarini jadvalda yozamiz, qolgan 23 harf doim nol. Har bir yangi qator oldingi qatorning nusxasi bo‘lib, navbatdagi belgi katagi birga oshiriladi.

| i | Hisoblangan prefiks | P[i][a] | P[i][b] | P[i][c] |
|---:|---|---:|---:|---:|
| 0 | bo‘sh | 0 | 0 | 0 |
| 1 | a | 1 | 0 | 0 |
| 2 | ab | 1 | 1 | 0 |
| 3 | aba | 2 | 1 | 0 |
| 4 | abac | 2 | 1 | 1 |
| 5 | abaca | 3 | 1 | 1 |
| 6 | abacab | 3 | 2 | 1 |
| 7 | abacaba | 4 | 2 | 1 |

[2,6) intervali `acab`. a uchun 3−1=2, b uchun 2−1=1, c uchun 1−0=1. Jami 4, interval uzunligiga teng. [0,3) intervali `aba`: P[3]−P[0]=(2,1,0). [3,3) bo‘sh interval bo‘lgani uchun barcha ayirmalar nol. Formula boshlanish, oxir va bo‘sh intervalda bir xil ishlaydi.

Agar har bir so‘rovda faqat bitta harfning soni kerak bo‘lsa, tegishli katakdan ikki qiymat olib ayirish kifoya. Agar butun tarkib so‘ralsa, 26 katak uchun shu amal bajariladi. Bu usul n katta va q so‘rovlar ko‘p bo‘lgan holatda har safar intervalni aylanib chiqishdan ancha tez.

## Misol 2: anagramma oynalari

Matn `cbaebabacd`, namuna `abc` bo‘lsin. Uzunligi m=3 bo‘lgan barcha oynalarni tekshiramiz. Jadvalda faqat a, b, c, d, e qiymatlari keltirilgan. Namuna vektori (1,1,1,0,0).

| Boshlanish | Oyna | a | b | c | d | e | Mos |
|---:|---|---:|---:|---:|---:|---:|---|
| 0 | cba | 1 | 1 | 1 | 0 | 0 | ha |
| 1 | bae | 1 | 1 | 0 | 0 | 1 | yo‘q |
| 2 | aeb | 1 | 1 | 0 | 0 | 1 | yo‘q |
| 3 | eba | 1 | 1 | 0 | 0 | 1 | yo‘q |
| 4 | bab | 1 | 2 | 0 | 0 | 0 | yo‘q |
| 5 | aba | 2 | 1 | 0 | 0 | 0 | yo‘q |
| 6 | bac | 1 | 1 | 1 | 0 | 0 | ha |
| 7 | acd | 1 | 0 | 1 | 1 | 0 | yo‘q |

Javob 2 ta, boshlanish indekslari 0 va 6. Oynaning oldingi tarkibini saqlaganimiz uchun yangi oynani qurishda faqat chiqayotgan va kirayotgan belgini yangilaymiz. Masalan, `cba` dan `bae` ga o‘tganda c kamayadi, e oshadi. `bae` dan `aeb` ga o‘tganda b chiqadi va b kiradi, natijada vektor o‘zgarmaydi. Har qadamda butun satrni saralash kerak emas.

## Algoritmlar va psevdokod

Birinchi dastur anagramma oynalarining sonini topadi. Farq vektori d ni ishlatamiz: d[c] = oyna[c] − namuna[c]. Namuna belgilari uchun dastlab d ni kamaytiramiz; keyin matn belgilarini qo‘shamiz. To‘liq oyna hosil bo‘lgandan keyin d ning barcha kataklari nol bo‘lsa, anagramma topilgan.

```text
d[0..25] ← 0
har c ∈ p uchun: d[c] ← d[c] − 1
ans ← 0
har i = 0..n−1 uchun:
    d[s[i]] ← d[s[i]] + 1
    agar i ≥ m: d[s[i−m]] ← d[s[i−m]] − 1
    agar i+1 ≥ m va barcha d[c]=0: ans ← ans + 1
```

Ikkinchi dastur bir satr va q ta [l,r) interval, harf so‘rovi uchun prefiks jadvali yordamida javob beradi. Jadvalni qurishda har qator uchun alohida massiv kerak. Python da `[[0]*26]*(n+1)` yozilsa, qatorlar bir xil ro‘yxatga havola qiladi. List comprehension orqali alohida qatorlar yaratish yoki oldingi qatorni nusxalash kerak. Java da `new int[n+1][26]` alohida qatorlar yaratadi.

## To‘g‘rilik isboti

<details><summary>Prefiks ayirmasi va anagramma oynasining isboti</summary>

Prefiks invariantini induksiya bilan isbotlaymiz. P[0][c]=0 bo‘lgani uchun bo‘sh prefiks to‘g‘ri hisoblangan. P[i] to‘g‘ri deylik. s[i] belgisi qo‘shilganda faqat shu harfning soni birga oshadi. Demak P[i+1] ham to‘g‘ri. Induksiya orqali barcha qatorlar to‘g‘ri. [0,r) prefiks [0,l) va [l,r) kesishmaydigan qismlardan iborat; har bir c uchun P[r][c]=P[l][c]+count(l,r,c). Tenglikni qayta yozsak interval formulasi kelib chiqadi.

Anagramma algoritmining invarianti: i qadamdan keyin d[c] matnning oxirgi min(i+1,m) ta belgisidagi c sonidan namuna c soni ayirilgan qiymatga teng. Dastlab oyna bo‘sh, d faqat namunaning manfiy chastotalaridan iborat. Yangi belgi kirganda tegishli katak oshadi. Agar oyna m dan uzun bo‘lib qolsa, aynan i−m indeksdagi eng eski belgi chiqariladi. Shu bilan invariant saqlanadi.

Oyna uzunligi m ga yetganda d nol vektor bo‘lishi chastotalar tengligiga ekvivalent. Chastotalar tengligi anagrammaning zarur va yetarli sharti ekanini oldin ko‘rsatdik. Har uzunligi m bo‘lgan interval yagona o‘ng chegarada tekshiriladi. Shuning uchun ans barcha mos oynalarni aynan bir martadan sanaydi. Agar m>n bo‘lsa, to‘liq oyna hech qachon hosil bo‘lmaydi va javob nol. Namuna bo‘sh bo‘lishi bu darsdagi shartda taqiqlangan; bo‘sh namuna uchun alohida ta'rif kerak.

</details>

## Murakkablik tahlili

Prefiks jadvalining n+1 qatori va sigma ustuni bor. Qurish O(n sigma) vaqt va O(n sigma) xotira talab qiladi. Bitta harf so‘rovi O(1), butun vektor so‘rovi O(sigma). 26 harf uchun qurish chiziqli hisoblanadi, lekin koeffitsiyent muhim: n=200000 bo‘lsa, 5,2 milliondan ortiq katak. Java int massivlarining faqat elementlari taxminan 20,8 MB joy oladi; qator obyektlari ham qo‘shimcha xotira talab qiladi. Python ro‘yxatlarida havolalar va son obyektlari ko‘proq joy egallashi mumkin. Shuning uchun n va xotira chegarasini tekshirish zarur.

Anagramma oynasi har qadamda ikki katakni yangilaydi va sigma katakni tekshiradi. Umumiy vaqt O(m+n sigma), yordamchi xotira O(sigma). Alifbo 26 bo‘lsa O(n+m). Agar sigma katta bo‘lsa, har oynada butun vektorni tekshirishdan qochish uchun `nonzero` hisoblagichini saqlash mumkin. Bir katak noldan boshqa qiymatga yoki boshqa qiymatdan nolga o‘tganda hisoblagichni yangilaymiz. Shunda tenglik tekshiruvi O(1), lekin katta alifbo uchun lug‘atning amallari kutilgan vaqtga bog‘liq.

## Variantlar va kengaytmalar

Agar so‘rovlar faqat ma'lum bitta harfga tegishli bo‘lsa, bir o‘lchamli prefiks massiv yetarli. Agar turli harflar bo‘yicha so‘rovlar bor, lekin uchragan belgilar siyrak bo‘lsa, har bir harfning indekslari saralangan ro‘yxatini saqlash mumkin. [l,r) oralig‘idagi uchrashlar soni r va l uchun lower_bound natijalari ayirmasiga teng. Qurish O(n), so‘rov O(log n), xotira O(n). Bu prefiks jadvalining tezroq so‘rovi va ko‘proq xotirasi o‘rtasidagi muvozanatga misol.

Dinamik satrda belgilar almashtirilsa, oddiy prefiks jadvalini yangilash O(n sigma) ga yaqinlashadi. Har bir harf uchun Fenwick daraxti yoki segment daraxti yaratish mumkin. Bitta belgi almashtirishda eski harf uchun −1, yangi harf uchun +1 yangilanish bajariladi. So‘rov O(log n) yoki butun vektor kerak bo‘lsa O(sigma log n). Bu mavzu keyingi ma'lumotlar tuzilmalari moduliga bog‘lanadi.

Palindromga qayta tartiblash mumkinligini aniqlashda chastotaning faqat juft-toqligi yetarli: ko‘pi bilan bitta harf toq marta uchrashi kerak. Harflarning parity bitlarini XOR orqali prefiks sifatida yuritamiz. Interval niqobi `mask[r] XOR mask[l]`, undagi birlar soni toq chastotalar sonidir. Ammo asl intervalning o‘zi palindrom ekanini bu usul ayta olmaydi; bu faqat belgilarni qayta tartiblash imkoniyatini tekshiradi.

## Tuzoqlar

- **Tuzoq 1:** P[i] i indeksdagi belgini emas, dastlabki i ta belgini hisoblaydi. n+1 qator ajrating.
- **Tuzoq 2:** Python jadvalida qatorlar bir-biriga havola qilmasin; mustaqil ro‘yxat yarating.
- **Tuzoq 3:** Anagramma uchun faqat turli harflar to‘plamini solishtirish yetmaydi. `aab` va `abb` qarshi misol.
- **Tuzoq 4:** Oynadan chiqadigan indeks i−m; i−m+1 emas.
- **Tuzoq 5:** To‘liq oyna hosil bo‘lmasdan javobni sanamang; bo‘sh namuna uchun shartni tekshiring.

## Olimpiada patternlari

- O‘zgarmas satr va ko‘p interval chastota so‘rovlari: prefiks sanash.
- Bir xil uzunlikdagi bo‘laklar anagramma bo‘lishi kerak: chastotali siljuvchi oyna.
- Palindromga qayta tartiblash mumkinmi: paritet niqobi va XOR.
- Belgilar o‘zgaradi va ko‘p interval so‘rovlari beriladi: Fenwick yoki segment daraxti.

## Mustaqil tahlil

`aaaaa` matnida `aa` namunasining barcha anagramma oynalarini yozing. Ustma-ust tushgan oynalarni ham sanash kerak; javob 4. `ab` matni va `abc` namunasida javob nol. Prefiks jadvali uchun [0,n), [0,0), [n,n) va bir belgilik [i,i+1) intervallarni sinang. Har bir intervalning 26 katakdagi yig‘indisi uning uzunligiga teng chiqishi kerak.

Tasodifiy satrda har bir so‘rovni `s[l:r].count(c)` bilan mustaqil tekshiring. Anagramma oynalari uchun `sorted(s[i:i+m]) == sorted(p)` sodda oracle bo‘ladi. Katta satrda har bir oynani saralash sekin, lekin kichik testlarda uning mustaqilligi tez algoritmni tekshirish uchun juda foydali. Yaxshi testlar bir xil harflar, barcha harflar turli bo‘lgan satrlar, m=1 va m=n chegaralarini qamrab oladi.

Oxirida prefiks jadvali bilan oyna orasidagi farqni tushuntiring: jadval istalgan interval so‘roviga oldindan tayyorlanadi, oyna esa ketma-ket yaqin intervallarda faqat o‘zgarishni saqlaydi. Masala formatini aniqlasangiz, keraksiz xotira yoki qayta hisoblashdan qochishingiz mumkin.

## Xotira chegarasi uchun muqobil yechimni tanlash

Agar n millionga yaqin, q esa atigi o‘nta bo‘lsa, har bir prefiks uchun 26 katakli jadval qurish ortiqcha bo‘lishi mumkin. So‘rovlar ma'lum harflar haqida bo‘lsa, faqat shu harflarning pozitsiyalarini saqlash mumkin. Masalan, a harfi [0,2,4,6] indekslarda uchrasa, [2,6) oralig‘i uchun ikkita ikkilik qidiruv bajariladi. Chap chegara 2 qiymatidan kichik bo‘lmagan birinchi pozitsiya, o‘ng chegara 6 qiymatidan kichik bo‘lmagan birinchi pozitsiya. Ro‘yxat indekslari ayirmasi ikkini beradi. Agar barcha so‘rovlar oldindan berilgan bo‘lsa, kerakli harflar to‘plamini avval aniqlab, faqat ular uchun prefiks tuzish ham mumkin. Biroq kirish oqimida so‘rovlar keyin keladigan bo‘lsa, satrni saqlash yoki pozitsiyalarni oldindan yig‘ish zarur. Bunday variantlar masala uchun ma'lumotlar tuzilmasini tanlashda foydali: q katta bo‘lsa tez so‘rov, n katta va xotira kichik bo‘lsa siyrak saqlash afzal. Barcha holatlarda [l,r) chegarasini bir xil saqlang. Ikkilik qidiruvda r ni o‘z ichiga olib yuborish, ayniqsa oxirgi harf aynan r pozitsiyada bo‘lsa, natijani bittaga oshirib yuboradi.
