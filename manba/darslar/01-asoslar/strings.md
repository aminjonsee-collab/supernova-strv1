# Java String, StringBuilder, char[] va Python str

## Dars maqsadi va intuitiv g‘oya

Tasavvur qiling, siz yozuvni toshga o‘yib qo‘ydingiz. Uni o‘zgartirish uchun yangi tosh olib, yozuvning kerakli qismlarini qaytadan o‘yishingiz kerak. Satrning o‘zgarmasligi (immutability) shunga o‘xshaydi. Endi yozuvni alohida magnit harflardan tuzilgan doskada tasavvur qiling. Bir harfni almashtirish uchun butun doskani qayta qurish shart emas. O‘zgaruvchan massiv yoki StringBuilder shu ikkinchi modelga o‘xshaydi. Olimpiadada bu farq faqat uslub emas, vaqt chegarasidan o‘tish uchun hal qiluvchi omil bo‘lishi mumkin.

Ko‘pincha dasturchi sikl ichida satrga bittadan belgi qo‘shadi, yoki satrning birinchi belgisini olib tashlab, oxiriga yangi belgi qo‘shadi. Kod juda qisqa ko‘rinadi, ammo satr uzunligi katta bo‘lsa, har bir iteratsiyada yangi nusxa yaratish qimmatga tushadi. Bu darsda bunday amallarni indekslar, ro‘yxatlar va buferlar yordamida qanday almashtirishni o‘rganamiz. Asosiy vazifa — yozilgan kodning har bir qatori necha elementga ta'sir qilishini tushunish.

## Qat'iy ta'riflar va til xususiyatlari

O‘zgarmas obyekt (immutable object) yaratilganidan keyin qiymatini joyida o‘zgartirishga ruxsat bermaydi. Java String va Python str shunday obyekt. `s = s + 'a'` deganda eski satrga o‘zgartirish kiritilmaydi; `s` nomi yangi qiymatga bog‘lanadi. Python `s[0] = 'b'` amalini qabul qilmaydi, Java String da ham `setCharAt` yo‘q. Satrni indekslab o‘qish va yangi satr yaratish turli amallardir.

Java StringBuilder o‘zgaruvchan belgilar buferi. `append` bilan oxiriga belgi qo‘shish, `setCharAt` bilan mavjud indeksni o‘zgartirish, `reverse` bilan tartibni teskarilash mumkin. `toString()` yakunda String obyektini hosil qiladi. Bufer hajmi yetmasa, ichki xotira kengaytiriladi va eski belgilar ko‘chiriladi. Shu sabab bitta append eng yomon holatda chiziqli bo‘lishi mumkin, ammo ko‘plab bittalik qo‘shishlarning amortizatsiyalangan (amortized) narxi odatda o‘zgarmasdir.

Java `char[]` — uzunligi belgilangan massiv. Indeksni o‘qish va o‘zgartirish O(1). `toCharArray()` orqali String dan massiv hosil qilish O(n), `new String(arr)` yordamida yakuniy satrni qurish ham O(n). Uzunlikni o‘zgartirish kerak bo‘lmasa, massiv foydali. Python da `list(s)` xuddi shunday indekslanadigan belgilar ro‘yxatini hosil qiladi. Ro‘yxatning oxiriga `append` odatda amortizatsiyalangan O(1), oxiridan `pop()` O(1), boshidan `pop(0)` esa elementlarni siljitishi sababli O(n).

Qism satr (substring) — uzluksiz intervaldagi belgilar. `s[l:r]` Python da, `s.substring(l,r)` Java da [l,r) oralig‘ini bildiradi: l kiradi, r kirmaydi. Uzunlik r−l. Qism ketma-ketlik (subsequence) uchun esa belgilarni tashlab ketish mumkin, lekin tartib saqlanadi. `ace` — `abcde` ning qism ketma-ketligi, lekin qism satri emas. Bu farq LCS va KMP masalalarida alohida ahamiyatga ega.

## Amallar narxi

| Amal | Java / Python vositasi | Odatdagi narx |
|---|---|---|
| Uzunlikni olish | length() / len(s) | O(1) |
| Indeksdan o‘qish | charAt / s[i] | O(1) |
| k belgilik qism satr olish | substring / slice | O(k), yangi nusxa deb baholang |
| Ikki satrni qo‘shish | a + b | O(len(a)+len(b)) |
| Massivda indeksni almashtirish | arr[i] = c | O(1) |
| Bufer oxiriga bitta belgi | append | Amortizatsiyalangan O(1) |
| Oxirgi natijani yig‘ish | toString / join | O(n) |

Zamonaviy Java substring odatda kerakli belgilarni nusxalaydi; eski implementatsiyalardagi umumiy bufer xususiyatiga tayanmang. Python implementatsiyasi ayrim to‘liq yoki bo‘sh kesmalarni qayta ishlatishi mumkin, lekin algoritmni tahlil qilishda umumiy uzunlik k bo‘lgan kesmani O(k) deb hisoblash xavfsizroq. CPython ayrim lokal konkatenatsiyalarni optimallashtirishi mumkin, ammo buni umumiy chiziqli kafolat sifatida qabul qilmaslik kerak.

## Misol 1: satrni teskari yozish

`abcde` satridan `edcba` hosil qilamiz. Har bir bosqichda asl satrning oxiridan bitta belgi olib, yangi ro‘yxatga joylaymiz. Yakunda ro‘yxatni bitta satrga birlashtiramiz.

| Qadam | i | Belgi | Yig‘ilgan ro‘yxat |
|---:|---:|---|---|
| 0 | 4 | e | e |
| 1 | 3 | d | e, d |
| 2 | 2 | c | e, d, c |
| 3 | 1 | b | e, d, c, b |
| 4 | 0 | a | e, d, c, b, a |

Python da `''.join(out)` bitta satrni yaratadi. Java da `new StringBuilder(s).reverse().toString()` shunga mos ish bajaradi. ASCII alifbosida natijalar bir xil bo‘ladi. Unicode kod birliklari va birikuvchi belgilar uchun ko‘rinadigan grafemalarni teskari qilish alohida masala; oddiy reverse usuli grafema chegaralarini kafolatlamaydi.

Satrni `ans = ans + s[i]` orqali n marta yig‘ishning umumiy narxini hisoblaylik. Birinchi qo‘shish bir belgi, ikkinchi qo‘shish ikki belgi, oxirgisi n belgi nusxalashi mumkin. Jami 1+2+...+n = n(n+1)/2. n=100000 bo‘lsa, bu taxminan besh milliard belgi bilan ishlash demakdir. Bu son bevosita soniyaga aylantirilmaydi, lekin kvadratik o‘sish muammosi aniq ko‘rinadi.

## Misol 2: intervalni joyida teskarilash

`abcdefg` satrida [1,6) intervalini teskari qilish talab etilsin. Ushbu interval `bcdef` bo‘lib, birinchi va oxirgi harfini almashtirib boshlaymiz. r chegarasini ichki indeksga aylantirish uchun r−1 ishlatiladi.

| Holat | l | r (ichki) | Massiv |
|---|---:|---:|---|
| Boshlanish | 1 | 5 | abcdefg |
| b va f almashadi | 2 | 4 | afcdebg |
| c va e almashadi | 3 | 3 | afedcbg |
| l=r, to‘xtash | 3 | 3 | afedcbg |

Markazdagi d o‘z joyida qoladi. O‘zgartirilgan qismdan tashqaridagi a va g hech qachon siljimaydi. Agar masalada bir nechta shunday amallar berilgan bo‘lsa, massivni har safar String ga aylantirmasdan oxirigacha saqlash mumkin. Biroq juda ko‘p uzun interval reversallari uchun oddiy massiv ham sekinlashadi; keyin implicit treap kabi tuzilma kerak bo‘lishi mumkin.

## Psevdokod

```text
arr ← s belgilarining o‘zgaruvchan massivi
L ← l
R ← r − 1
while L < R:
    arr[L], arr[R] ← arr[R], arr[L]
    L ← L + 1
    R ← R − 1
arr ni satrga aylantirib chiqar
```

Asl satr o‘zgarmasligi sabab bir marta nusxa olish yetarli. Bo‘sh intervalda R=L−1 bo‘ladi, sikl ishlamaydi. Bir belgilik intervalda R=L, yana sikl ishlamaydi. Bu chegaralarni alohida if yozmasdan to‘g‘ri boshqarish algoritmning yaxshi xususiyatidir.

## To‘g‘rilik isboti

<details><summary>Ikki ko‘rsatkichli teskarilash isboti</summary>

Asl interval uzunligi k=r−l bo‘lsin. Yakuniy intervalning i-o‘rnida dastlabki intervalning k−1−i o‘rnidagi belgi turishi kerak. Invariant: t ta almashtirishdan keyin intervalning dastlabki t va oxirgi t belgisi yakuniy joyiga tushgan, o‘rta qismi esa asl tartibda qolgan. t=0 da bu ravshan. Keyingi almashtirish o‘rta qismning eng chap va eng o‘ng belgilarini mos yakuniy joyiga qo‘yadi. Oldin to‘g‘rilangan belgilar endi ko‘rsatkichlar tashqarisida, shuning uchun buzilmaydi. Invariant t+1 uchun ham rost.

L va R kesishganda yoki tenglashganda o‘rta qismda ko‘pi bilan bitta belgi qoladi. Bitta belgi o‘zining aks indeksiga teng; uni almashtirish shart emas. Demak barcha belgilar kerakli aks indeksda, intervaldan tashqaridagilar o‘zgarmagan. Teskari yozish algoritmi ham xuddi shu indeks munosabatidan foydalanadi: natijaning i-belgisi asl satrning n−1−i belgisi bo‘ladi.

</details>

## Murakkablik va xotira tahlili

Massivga o‘tkazish n ta belgi nusxalaydi. Interval uzunligi k bo‘lsa, floor(k/2) marta almashtirish bajariladi. Natijani String yoki str ga aylantirish yana n ta belgi talab qiladi. Umumiy vaqt O(n+k)=O(n), qo‘shimcha xotira O(n). Agar massiv avvaldan mavjud bo‘lsa va satr yaratish talab qilinmasa, intervalni teskarilash O(k) vaqt va O(1) qo‘shimcha joy oladi. Bu ikki bahoni aralashtirmang: amaliy dasturda kirish va chiqish ham bor.

Ketma-ket q ta interval o‘zgartirishda massivni bir marta yaratib, yakunda bir marta yig‘ish O(n+sum(k_i)) vaqt beradi. Har operatsiyadan keyin yangi to‘liq satr yaratish esa qo‘shimcha O(qn) xarajat keltirishi mumkin. Agar faqat yakuniy natija kerak bo‘lsa, vaqtni tejash uchun oraliq satrlar kerak emas. Agar har bir amaldan keyin butun satrni chiqarish so‘ralsa, javobning o‘zi qn belgidan iborat bo‘ladi; bunday chiqish xarajatini hech qanday ma'lumotlar tuzilmasi yo‘q qila olmaydi.

## Variantlar va kengaytmalar

Satrni oxiridan yoki boshidan tez o‘chirish kerak bo‘lsa, haqiqiy o‘chirish o‘rniga l va r indekslarini yuritish mumkin. Masalan, `s = s[1:]` har safar yangi qism satr yaratadi. `l += 1` esa faqat sonni o‘zgartiradi. Satr o‘zgarmaydigan bo‘lsa, mavjud ma'lumot ustida ko‘rsatkichlar yetarli. Yangi elementlar ikkala tomondan qo‘shilsa, Python deque yoki Java ArrayDeque foydali. Lekin deque dan ixtiyoriy indeks orqali tez o‘qish talabi bo‘lsa, massiv afzal.

Stek kabi satr qurishda faqat oxirgi belgi kerak bo‘ladi. Masalan, yonma-yon teng belgilarni bekor qilish: keyingi harf stek tepasiga teng bo‘lsa pop, aks holda append. Natijani yakunda join orqali qurish mumkin. Har bir belgi bir marta qo‘shiladi va ko‘pi bilan bir marta olib tashlanadi; shu sabab algoritm O(n). Har safar `ans = ans[:-1]` ishlatish esa keraksiz nusxa olishi mumkin.

Ikki satrni taqqoslashda `s[l:r] == p` ifodasi qisqa, lekin uzunligi m bo‘lgan qismni ajratish va taqqoslash O(m). Buni n ta pozitsiyada bajarish O(nm) vaqt. KMP yoki Z-funksiya aynan shu takroriy ishni kamaytiradi. Agar juda ko‘p qism satr tengligi so‘ralsa, hash yordam beradi, lekin kolliziya ehtimoli va indeks formulasini hisobga olish kerak.

## Tuzoqlar

- **Tuzoq 1:** Java `==` String qiymatini emas, obyekt havolasini tekshiradi. Mazmuniy tenglik uchun `equals` ishlatiladi.
- **Tuzoq 2:** `StringBuilder.toString()` ni har qadamda chaqirish yakuniy yig‘ishdagi vaqt yutug‘ini yo‘qqa chiqarishi mumkin.
- **Tuzoq 3:** Python da `out = []` qilib, `out + [c]` ishlatish har safar ro‘yxat nusxasini yaratadi. `out.append(c)` ishlating.
- **Tuzoq 4:** [l,r) intervalini teskari qilayotganda r indeksini bevosita ishlatish chegaradan chiqishi mumkin.
- **Tuzoq 5:** `char[]` va `StringBuilder` UTF-16 birliklari bilan ishlashini unutmang. Dars dasturlarida kichik lotin alifbosi shart qilingan.

## Olimpiada patternlari

- Ko‘p konkatenatsiya, katta chiqish yoki satrni bosqichma-bosqich qurish: StringBuilder yoki list va join.
- Indeks bo‘yicha tez-tez almashtirish va yakuniy satr: o‘zgaruvchan massiv.
- Satrning chetlaridan element olib tashlash: indekslar yoki deque.
- Qism satrni har pozitsiyada solishtirish: bevosita nusxa olish narxini hisoblang, keyin moslashtirish algoritmini tanlang.

## Mustaqil tahlil

Uzunligi 10 bo‘lgan satr uchun bittadan qo‘shishdagi nusxa sonini yozing. Keyin 1000, 10000 va 100000 uzunliklarda formula qanday o‘sishini tekshiring. Ro‘yxatga yig‘ish bilan farqini tushuntiring. Dasturda vaqt o‘lchashda natijani chiqarish xarajati aralashib ketmasligi uchun faqat hisoblash blokini alohida o‘lchang. Kichik n uchun farq bilinmasligi mumkin, shuning uchun bir nechta o‘lchamdan foydalaning.

`ab` satrida [0,0), [0,1), [0,2) va [2,2) intervallarni qo‘lda teskarilang. Bu testlar bo‘sh interval, bitta belgi, to‘liq interval va oxirgi chegarani tekshiradi. Keyin `racecar` va `abcdef` kabi satrlarda bir xil natija chiqadigan va turli natija chiqadigan reversallarni toping. Shu orqali palindrom xususiyati va satrni o‘zgartirish algoritmi orasidagi bog‘liqlikni ko‘rasiz.

Oxirgi mashq: matndagi barcha `a` harflarini `b` ga almashtiring, ammo yakuniy satrni faqat bir marta yarating. Java va Python yechimlarini solishtirib, har birining qayerida nusxa olinganini yozing. Algoritm tanlashda kod uzunligidan ko‘ra, bajariladigan amallar umumiy sonini kuzatish odatini shakllantiring.

## Nusxalarni kamaytirish bo‘yicha kichik laboratoriya

Satr uzunligi n, sizdan uning dastlabki k belgisini olib tashlagandan keyin qolgan qismini chiqarish talab qilindi. Boshlovchi ko‘pincha k marta boshidan belgini o‘chiradi. Birinchi o‘chirish n−1 elementli nusxa, ikkinchisi n−2 elementli nusxa hosil qilishi mumkin. Lekin aslida kerakli qism boshidan ma'lum: [k,n). Faqat bir marta kesish kifoya. Agar keyingi algoritm qolgan qismni faqat o‘qisa, nusxa ham kerak emas; indeksni k dan boshlash mumkin. Ushbu misol vaqtni tejashning ko‘p hollarda juda sodda usuli borligini ko‘rsatadi: obyektni o‘zgartirish o‘rniga chegarani saqlang. Xuddi shunday, har bir qism satr uchun alohida String yaratish o‘rniga uning ikkita indeksini saqlab, kerakli belgilarni asl satrdan o‘qing. Biroq asl satr o‘zgartiriladigan massiv bo‘lsa, chegaralar eski qiymatlarni saqlamaydi. Agar keyin tarixni tiklash kerak bo‘lsa, nusxa yoki persistent ma'lumotlar tuzilmasi talab etiladi. Demak havola va nusxa orasidagi tanlov faqat murakkablikka emas, qiymatning qachon o‘zgarishi hamda tarixga ehtiyoj borligiga bog‘liq.
