# Joker belgilar va Regex moslashtirish DP

## Intuitiv g‘oya va tilning chegaralari

Fayl nomi bo‘yicha qidiruvda `a*.txt` kabi ifoda a dan boshlanadigan ko‘plab fayllarni bildirishi mumkin. Bu yerda yulduz belgisi mustaqil joker bo‘lib, istalgan uzunlikdagi matnga mos keladi. Boshqa turdagi qidiruvda `a*` ifodasi faqat a harfining nol yoki ko‘proq takrorini bildiradi. Bu muntazam ifoda (regular expression, regex) semantikasi. Ikkala tilda yulduz ishlatilgani uchun ularni bir xil deb o‘ylash eng ko‘p uchraydigan xatolardan biri. Darsda bu ikki tilning faqat aniq belgilangan kichik qismi o‘rganiladi; barcha sanoat regex imkoniyatlarini amalga oshirmaymiz.

Wildcard tilida kichik lotin harfi aynan o‘ziga, `?` aynan bitta belgiga, `*` esa nol yoki undan ko‘p istalgan belgiga mos. Regex tilida kichik lotin harfi aynan o‘ziga, `.` aynan bitta belgiga, undan keyingi `*` esa shu atomning nol yoki undan ko‘p takroriga mos. Regex namunasi to‘g‘ri bo‘lishi kerak: boshida yulduz kelmaydi, ketma-ket ikkita yulduz ham yo‘q. Alternativlar, qavslar, belgilar sinflari, escape va lookaround bu darsda qo‘llab-quvvatlanmaydi. Ikkala masalada ham butun matnni butun namunaga moslashtirish (full match) so‘raladi, matn ichidan istalgan qismni qidirish emas.

## Wildcard DP holati

W[i][j] matnning dastlabki i belgisi namunaning dastlabki j belgisiga to‘liq mos kelishini bildiradi. Qiymat mantiqiy: true yoki false. W[0][0]=true. W[i][0] i>0 da false, chunki bo‘sh namuna hech qanday belgini iste’mol qilmaydi. W[0][j] faqat prefiksdagi barcha belgilar yulduz bo‘lsa true: har biri nol uzunlikni tanlaydi. Oddiy harf yoki savol belgisi oldingi diagonal holatga bog‘liq. Harf teng bo‘lishi yoki savol bo‘lishi kerak. Yulduz uchun ikki imkoniyat: nol belgi iste’mol qilish va shu yulduzni tashlash, yoki matnning oxirgi belgisini iste’mol qilish va yulduz holatida qolish.

```text
W[0][0] = true
W[0][j] = W[0][j-1] and (P[j-1] == '*')
for i = 1 ... n:
    for j = 1 ... m:
        if P[j-1] == '*': W[i][j] = W[i][j-1] or W[i-1][j]
        else: W[i][j] = W[i-1][j-1] and (P[j-1]=='?' or P[j-1]==S[i-1])
```

<details><summary>Wildcard formulasi isboti</summary>

Induksiya i+j bo‘yicha. Bo‘sh prefikslar uchun yuqoridagi bazalar bevosita ta’rifdan chiqadi. Agar oxirgi namuna belgisi yulduz bo‘lmasa, u aynan bitta matn belgisini iste’mol qiladi. Demak oxirgi matn belgisi mos bo‘lishi va qolgan ikkita prefiks mos kelishi zarur. Bu shart yetarli ham, chunki oldingi moslikka oxirgi belgini qo‘shish mumkin. Agar namuna yulduz bilan tugasa, yulduz iste’mol qilgan matn bo‘lagi uzunligi nol yoki musbat. Nol bo‘lsa, yulduzni olib tashlab W[i][j−1] ga o‘tamiz. Musbat bo‘lsa, uning oxirgi iste’mol qilgan belgisini olib tashlaymiz. Qolgan matn hali ham shu yulduz bilan tugaydigan namunaga mos, ya’ni W[i−1][j]. Aksincha ushbu holatlardan biri true bo‘lsa, moslikni tegishli nol yoki bitta qo‘shimcha belgi bilan kengaytiramiz. Har qanday moslik ikki toifadan birida bo‘lgani sabab formula to‘liq. Har murojaat kichikroq i+j ga tegishli va induksiya yakunlanadi.

</details>

## Birinchi misol: abbc va a*c

| i / j | ε | a | a* | a*c |
|---|---:|---:|---:|---:|
| ε | 1 | 0 | 0 | 0 |
| a | 0 | 1 | 1 | 0 |
| ab | 0 | 0 | 1 | 0 |
| abb | 0 | 0 | 1 | 0 |
| abbc | 0 | 0 | 1 | 1 |

Birinchi a mos keladi. Yulduz dastlab nol belgiga mos, keyin ikkita b ni iste’mol qiladi. Oxirgi c aynan c ga teng. Oxirgi katak true. Namuna `a?c` bo‘lganda bitta savol faqat bitta b ni iste’mol qiladi, matn to‘rt belgidan iboratligi uchun to‘liq moslik yo‘q. Agar `*` namunaning yagona belgisi bo‘lsa, har qanday matn, jumladan bo‘sh satr mos keladi. `?` yagona belgi bo‘lsa, faqat uzunligi bir bo‘lgan satr mos.

## Regex DP holati va formula

R[i][j] xuddi shu prefiks ma’nosiga ega, ammo namunaning grammatikasi boshqacha. Oxirgi belgi oddiy atom bo‘lsa, diagonal qoida ishlaydi: nuqta har qanday bitta belgiga mos, oddiy harf faqat o‘ziga. Agar oxirgi belgi yulduz bo‘lsa, undan oldingi atom bilan birgalikda birlik hisoblanadi. Nol takror holatida ikkala belgini tashlaymiz: R[i][j−2]. Musbat takror bo‘lsa, oxirgi matn belgisi yulduzdan oldingi atomga mos bo‘lishi kerak va shu atomli yulduzga qolgan prefiks mos keladi: R[i−1][j]. Bo‘sh matnda faqat nol takrorli atom-yulduz juftlari tashlab ketilishi mumkin. Shu sabab W ning bo‘sh qatori bilan R ning bo‘sh qatori farq qiladi.

```text
R[0][0] = true
R[0][j] = (j>=2 and P[j-1]=='*' and R[0][j-2])
for i = 1 ... n:
    for j = 1 ... m:
        if P[j-1]=='*':
            R[i][j] = R[i][j-2] or (match(S[i-1],P[j-2]) and R[i-1][j])
        else:
            R[i][j] = match(S[i-1],P[j-1]) and R[i-1][j-1]
```

<details><summary>Regex formulasi isboti</summary>

To‘g‘ri regex namunasini atomlar va ixtiyoriy yulduzli atomlar ketma-ketligi sifatida qaraymiz. Oxirgi atom takrorsiz bo‘lsa, aynan bitta belgi iste’mol qiladi; diagonal shart zarur va yetarli. Oxirgi atom takrorlanuvchi bo‘lsa, har bir yaroqli moslik takrorlar soni nol yoki musbat bo‘lgan ikki toifaga kiradi. Nol takrorda atom va yulduzni birga tashlab, j−2 prefiksni olamiz. Musbat takrorda matnning oxirgi belgisi shu atomga mos; uni olib tashlasak, qolgan takrorlar soni bittaga kamayadi. Bu R[i−1][j] shartini beradi. Aksincha nol holatdan hech qanday belgi qo‘shmaymiz, musbat holatdan bitta mos belgi qo‘shamiz. Har ikki yo‘l yaroqli regex mosligini yaratadi. Bazalar bo‘sh prefiks ta’rifiga mos. Shunday qilib kichikroq kataklar to‘g‘riligidan joriy katak to‘g‘riligi kelib chiqadi.

</details>

## Ikkinchi misol: aab va c*a*b

| i / j | ε | c | c* | c*a | c*a* | c*a*b |
|---|---:|---:|---:|---:|---:|---:|
| ε | 1 | 0 | 1 | 0 | 1 | 0 |
| a | 0 | 0 | 0 | 1 | 1 | 0 |
| aa | 0 | 0 | 0 | 0 | 1 | 0 |
| aab | 0 | 0 | 0 | 0 | 0 | 1 |

c* nol takror, a* ikki takror, oxirgi b bitta takror. Natija true. Shu matnga wildcard talqinida `c*a*b` berilsa, namuna majburiy c bilan boshlanadi va natija false. Boshqa farq: regex `a*` matn `bbb` ga mos emas, wildcard `a*` ham mos emas, lekin matn `abbb` wildcard ga mos, regex ga mos emas. Shu kichik misollar test rejasi uchun foydali. Regex dagi `.*` istalgan uzunlikdagi matnni iste’mol qiladi va wildcard dagi mustaqil yulduzga o‘xshaydi, ammo syntax bir xil emas.

## Xotira optimallashtirish va algoritmik variantlar

Ikkala DP jadvali O(nm+n+m) vaqt talab qiladi. Har bir katak faqat joriy qatorning chap tomoniga va oldingi qatorga bog‘liq. Shu sabab ikki qator bilan O(m+1) xotirada natijani olish mumkin. Har yangi qatorning nolinchi katagi false qilinadi. Wildcard yulduzi uchun joriy qatorning j−1 katagi, regex yulduzi uchun j−2 katagi kerak. Bu kataklar chapdan o‘ngga yurilganda oldindan tayyor. Oldingi qatordagi j katagi esa ayni yulduz bilan yana bitta belgi iste’mol qilish imkonini beradi. Bitta qatorli variant yozilsa diagonal, eski j va j−2 qiymatlarining qaysi qatordan kelganini ehtiyotkor saqlash talab qilinadi. Dastlab ikkita qator bilan yozish osonroq va ishonchliroq.

Wildcard uchun oxirgi yulduz pozitsiyasini eslab, muvaffaqiyatsizlikda uning iste’mol uzunligini oshiradigan greedy yondashuv ham bor. U kichik xotira ishlatadi, lekin sodda qayta yurish varianti ayrim matnlarda uzun bo‘lakni ko‘p marta tekshirishi mumkin. Umumiy regex esa avtomatga aylantirilishi mumkin. NFA holatlari to‘plamini olib yurish ko‘plab qayta rekursiv tanlovlardan qochishga yordam beradi. Bu darsdagi DP aynan kichik grammatika uchun sodda, oldindan taxmin qilinadigan chegaraga ega. To‘liq regex tili uchun qo‘shimcha operatorlarning semantikasi va xavfsiz moslashtirish modeli alohida o‘rganiladi.

## Tuzoqlar va olimpiada patternlari

- **Tuzoq 1.** Wildcard da `*` ni oldingi atom takrori deb olish. U mustaqil bo‘lak, regex dagi yulduz esa oldingi atomga tegishli.
- **Tuzoq 2.** Bo‘sh matn uchun barcha kataklarni false qilish. `*` yoki `a*b*` nol uzunlikdagi matnga mos kelishi mumkin.
- **Tuzoq 3.** Regex namunasining boshidagi yulduzni tekshirmasdan j−2 indeksiga murojaat qilish. Kirish to‘g‘ri grammatika bilan cheklanishi kerak.
- **Tuzoq 4.** Yulduz bilan faqat bitta belgini iste’mol qilish. Shu yulduz holatida qolish takrorni ta’minlaydi.
- **Tuzoq 5.** Substring qidirishni full match bilan aralashtirish. Dastur butun satrni moslashtiradi; boshqa talab uchun chegaralar o‘zgaradi.

Olimpiada patternlari: joker bilan fayl nomlarini tekshirish; qisqa atomlar va takrorlardan iborat grammatika; moslashtirishning mavjudligini aniqlash; bo‘sh bo‘lak ruxsat etilgan shartlar. Agar masala bir xil uzunlikdagi namuna va faqat bitta belgili joker bo‘yicha barcha boshlanishlarni so‘rasa, oldingi FFT yoki Shift-And mavzularini eslang. Bu darsning yulduzi o‘zgaruvchan uzunlikni bildirgani uchun konvolyutsiya bilan bevosita ayni formula ishlamaydi. Agar javob mosliklar soni bo‘lsa, true va false o‘rniga sanashga o‘tish har doim ham yetarli emas: masala turli bo‘linishlarni sanaydimi yoki turli matnlarni, buni ajratish kerak.

## Amaliy mashq

Birinchi dastur wildcard, ikkinchi regex uchun. Laboratoriyada rejimni almashtirib bir xil matn va namuna uchun DP kataklarini kuzating. Kichik mustaqil oracle uchun wildcard yulduzining barcha mumkin bo‘lgan uzunliklarini rekursiv sinang, regex da esa atom takrorining sonini sinang. Memoizatsiya bo‘lmasa bu variant eksponensial bo‘lishi mumkin, lekin qisqa testlar uchun mos. Boshida va oxirida yulduz, ketma-ket yulduzlar (faqat wildcard), bo‘sh namuna, uzun ketma-ket a lar va oxirida mos kelmaydigan b kabi holatlar bilan tekshiring. Eng muhim invariant: har katak ikkala prefiksning to‘liq mosligini bildiradi, qisman topilgan namuna emas.

## Kengaytma: moslik yo‘lini tiklash va avtomat bilan bog‘lanish

Faqat YES yoki NO emas, yulduzga qaysi bo‘lak mos kelganini chiqarish kerak bo‘lsa, to‘liq mantiqiy jadvalni saqlash mumkin. Oxirgi true katakdan boshlaymiz. Oddiy atomda diagonal true va belgilar mos bo‘lishi shart. Wildcard yulduzida chap true bo‘lsa, nol qo‘shimcha belgi bilan yulduzdan chiqish mumkin; aks holda yuqori true bo‘lishi kerak va bir belgi shu yulduzga biriktiriladi. Regex yulduzida chapga ikki ustun yurish nol takror, yuqoriga yurish esa aynan atomga mos belgini biriktirish. Har qadam i+j ni kamaytiradi, shuning uchun yo‘l tugaydi. Yulduzlar bo‘yicha yig‘ilgan belgilar teskari tartibda chiqishi mumkin, ularni asl tartibga qaytarish kerak. Bir nechta true yo‘l bo‘lsa, masala istalgan moslikni qabul qilsa xohlaganini tanlaymiz. Eng qisqa yoki eng uzun yulduz bo‘lagi talab qilinsa, qo‘shimcha tanlash mezoni kerak.

Misol sifatida matn `aaa`, wildcard namuna `*a*` ni oling. Ikkala yulduzning iste’mol uzunliklari yig‘indisi ikki bo‘lishi shart. Uch xil bo‘linish mavjud: birinchi yulduz nol va ikkinchisi ikki, har ikkisi bir, birinchi ikki va ikkinchisi nol. Barchasi bir xil matnni qabul qiladi. Shuning uchun sanash masalasida uchta moslik yo‘li bor deb aytish mumkin, lekin uch xil matn mavjud deb bo‘lmaydi. Regex uchun `a*a*` ham xuddi shunday noaniq bo‘linishlarga ega. Bu DP qiymatini bool dan songa almashtirishdan oldin aniqlik kiritish kerak bo‘lgan muhim nuqta.

| Matn | Namuna | Talqin | Natija |
|---|---|---|---|
| ε | a* | regex | YES |
| ε | a* | wildcard | NO |
| ab | a* | regex | NO |
| ab | a* | wildcard | YES |
| abc | .* | regex | YES |
| abc | ?* | wildcard | YES |

Avtomat nuqtai nazaridan wildcard dagi har bir namuna indeksi holat bo‘la oladi. Oddiy belgi o‘tishi bitta belgini iste’mol qiladi, yulduz o‘zida qoluvchi istalgan belgi o‘tishi va keyingi holatga bo‘sh o‘tishga ega. Bo‘sh o‘tish (epsilon transition) matn belgisini iste’mol qilmaydi. Regex da atom va yulduz bir blok bo‘lib, shu blok uchun mos belgi bilan qaytish yoki blokni bo‘sh o‘tish orqali tashlash mumkin. DP qatoridagi true kataklar ayni paytda erishish mumkin bo‘lgan holatlar to‘plami sifatida qaraladi. Matnning navbatdagi belgisi kelganda eski holatlar to‘plamidan yangi to‘plamga o‘tamiz va bo‘sh o‘tishlarni ham hisoblaymiz. Bu fikr Aho–Corasick dan farqli: u yerda deterministik bitta holat, bu yerda bir nechta erishiladigan holat bo‘lishi mumkin. Bitset yordamida bunday to‘plamlarni siqish ayrim masalalarda tezlashtirish imkonini beradi, ammo bo‘sh o‘tishlarni to‘liq yoyish zarur. Ushbu kengaytma darsdagi aniq DP ning avtomatlar nazariyasiga bog‘lanishini ko‘rsatadi.
