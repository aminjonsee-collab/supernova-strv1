# Turli qism ketma-ketliklar soni

## Intuitiv g‘oya: tanlov bilan natijani ajratish

Tasavvur qiling, uchta kartochkada a, b, a yozilgan. Har kartochkani saqlash yoki tashlab yuborish mumkin, lekin qolganlarini joyidan siljitmaymiz. Uch kartochka uchun sakkiz xil indeks tanlovi mavjud. Ammo birinchi a ni saqlash va oxirgi a ni saqlash natijada aynan bir xil `a` satrini beradi. Agar masalada turli yozilishlar so‘ralgan bo‘lsa, bu ikki tanlovni ikki marta hisoblamaslik kerak. Agar maqsad aniq `a` namunasini hosil qilish yo‘llari soni bo‘lsa, aksincha ikkalasini ham sanash kerak. Bir xil ko‘ringan ikki masalaning javobi shu sababdan boshqa-boshqa bo‘ladi.

Bu darsda ikkita dinamik dasturlash modeli bor. Birinchisi barcha noyob qism ketma-ketliklar sonini chiziqli vaqtda hisoblaydi, ikkinchisi berilgan namuna uchun indeks tanlovlari sonini hisoblaydi. Ikkala dasturda ham javob juda katta bo‘lishi mumkin, shu sababli 1000000007 modulidan foydalaniladi. Modul bo‘yicha arifmetika aniq sonni emas, uning qoldig‘ini saqlaydi. Agar masalada to‘liq son kerak bo‘lsa, Java BigInteger yoki Python ning katta butun sonlari kerak bo‘lishi mumkin, lekin ularning amallari doimiy narxga ega emas.

## Noyob natijalar uchun holat

S ning dastlabki i belgisidan hosil bo‘ladigan barcha turli qism ketma-ketliklar to‘plamini A_i deb belgilaymiz. Bo‘sh satr ham to‘plamda bor. D_i uning hajmi, D_0=1. Yangi c belgisi qo‘shilsa, oldingi hamma natijani saqlash yoki oxiriga c qo‘shish mumkin. Demak A_i=A_{i−1} birlashma {w+c: w A_{i−1} da}. Ikkinchi to‘plamning hajmi D_{i−1}, chunki oxirgi c ni olib tashlaganda dastlabki w yagona tiklanadi. To‘plamlar kesishmasini hisoblamasak, natijani ikki marta sanaymiz.

c avval oxirgi marta p pozitsiyada uchragan bo‘lsin, bu yerda p bir asosli. Eski natijalarning c bilan tugaydiganlari aynan A_{p−1} to‘plamidagi natijalarga c ni qo‘shish orqali hosil bo‘ladi. Agar c ilgari uchramagan bo‘lsa, bunday natija yo‘q. Shuning uchun D_i=2D_{i−1}−D_{p−1} formulasi kelib chiqadi. `last[c]` massivi D_{p−1} ning qiymatini saqlashi mumkin, p indeksini saqlash majburiy emas. Alifbo 26 ta kichik lotin harfidan iborat bo‘lganda xotira ham 26 ta hisoblagichga teng. Har qadamda faqat joriy D ni va c ga tegishli eski qiymatni o‘qiymiz.

```text
D = 1; last[har bir c] = 0
for c in S:
    old = D
    D = (2*D - last[c]) mod M
    last[c] = old
return (D-1) mod M
```

<details><summary>Kesishmani hisoblash orqali matematik isbot</summary>

Agar w+c eski prefiksdan ham hosil bo‘lgan bo‘lsa, uning oxirgi c belgisi p dan kechroq bo‘la olmaydi. w ning indekslari bu c dan oldin joylashgan, demak p dan oldin ham joylashgan va w A_{p−1} ga tegishli. Aksincha A_{p−1} dagi har bir w uchun p dagi c ni qo‘shib, eski prefiksda w+c ni hosil qilish mumkin. Shuningdek w A_{i−1} ga tegishli bo‘lgani sababli i dagi yangi c bilan ham hosil bo‘ladi. Demak kesishma aynan A_{p−1} dagi so‘zlarga c qo‘shish natijalaridan iborat. Qo‘shish injektiv, kesishmaning hajmi D_{p−1}. Agar p yo‘q bo‘lsa, eski prefiks c bilan tugaydigan natijaga ega emas va kesishma bo‘sh.

To‘plamlar birlashmasining hajmi ularning hajmlari yig‘indisidan kesishma hajmini ayirishga teng. Shu prinsipni qo‘llasak, rekurrent formula aniq butun sonlarda to‘g‘ri. Modul olish qo‘shish, ko‘paytirish va ayirish bilan mos keladi, shuning uchun har qadamdan keyin qoldiq olish yakuniy qoldiqni o‘zgartirmaydi. Induksiya D_0=1 dan boshlanadi, last[c] invariantiga ko‘ra yangilashdan oldin oldingi c uchrashidan avvalgi to‘plam hajmi turadi. Yangilashdan keyin aynan bugungi c uchrashidan avvalgi hajmni saqlaymiz. Oxirida bo‘sh natija bitta bo‘lgani uchun ayiramiz. Shunday qilib dastur har bir noyob bo‘sh bo‘lmagan ketma-ketlikni aynan bir marta sanaydi.

</details>

## Birinchi misol: aba

| i | c | Eski D | Eski last[c] | Yangi D | Yangi last[c] |
|---|---|---:|---:|---:|---:|
| 0 | — | — | — | 1 | — |
| 1 | a | 1 | 0 | 2 | 1 |
| 2 | b | 2 | 0 | 4 | 2 |
| 3 | a | 4 | 1 | 7 | 4 |

Bo‘shdan tashqari natijalar a, b, ab, aa, ba, aba. Yetti umumiy to‘plam elementidan bo‘sh satrni ayirsak olti. Oxirgi a kelganda `a` takror bo‘ladi: avvalgi prefiksda bor edi va bo‘sh satrga yangi a qo‘shib yana hosil bo‘ladi. Boshqa yangi yozilishlar `aa`, `ba`, `aba` eski prefiksda yo‘q. Agar `aaaa` bo‘lsa, har yangi a faqat bitta yangi yozilish yaratadi. D qiymatlari 1,2,3,4,5. Natija to‘rt. Barcha belgilar turlicha bo‘lsa, last[c] har safar nol, D ikki baravar o‘sadi. Bu formulani sinash uchun ikki qarama-qarshi chegaraviy holat beradi.

## Ma’lum bir namunani hosil qiluvchi indekslar soni

Endi T satri berilgan va S dan aynan T ni chiqaradigan indeks tanlovlari sonini topamiz. D[i][j] S ning i prefiksidan T ning j prefiksini hosil qilish usullari soni. T bo‘sh bo‘lsa, faqat hech narsani tanlamaslik mumkin, demak D[i][0]=1. S bo‘sh va T bo‘sh bo‘lmasa, javob nol. Oxirgi S belgisini tanlamasak, D[i−1][j] usul mavjud. Uni tanlasak, u T[j−1] ga teng bo‘lishi kerak va qolgan j−1 ta belgi S ning oldingi prefiksidan olinadi. Shuning uchun tenglikda D[i−1][j−1] qo‘shiladi, aks holda faqat tashlab ketish usullari qoladi.

```text
D[0] = 1; D[1..m] = 0
for c in S:
    for j = m ... 1:
        if c == T[j-1]: D[j] = (D[j] + D[j-1]) mod M
return D[m]
```

<details><summary>Indeks tanlovlarini sanash isboti</summary>

Har yaroqli indekslar ro‘yxati oxirgi S indeksini o‘z ichiga oladi yoki olmaydi. Bu ikki toifa o‘zaro kesishmaydi. Olmaydigan ro‘yxatlar oldingi prefiksdagi aynan D[i−1][j] ta ro‘yxat. Oladigan ro‘yxatlardan oxirgi indeksni olib tashlasak, oldingi prefiksdan T ning j−1 uzunlikdagi prefiksini hosil qiluvchi ro‘yxatga ega bo‘lamiz. Aksincha oxirgi belgilar teng bo‘lsa, bunday har bir ro‘yxat oxiriga i−1 indeksini qo‘shish yaroqli. Bu o‘zaro bir qiymatli moslik, shuning uchun ikkala toifaning sonini qo‘shish kerak. Bir qatorga optimallashtirilganda o‘ngdan chapga yurish oldingi qatordagi D[j−1] ni hali yangilanmagan holda saqlaydi. Induksiya i bo‘yicha davom etadi va D[m] aniq barcha indeks tanlovlarini sanaydi.

</details>

## Ikkinchi misol: babgbag va bag

| O‘qilgan belgi | ε | b | ba | bag |
|---|---:|---:|---:|---:|
| boshlanish | 1 | 0 | 0 | 0 |
| b | 1 | 1 | 0 | 0 |
| a | 1 | 1 | 1 | 0 |
| b | 1 | 2 | 1 | 0 |
| g | 1 | 2 | 1 | 1 |
| b | 1 | 3 | 1 | 1 |
| a | 1 | 3 | 4 | 1 |
| g | 1 | 3 | 4 | 5 |

Natija besh. Barcha natijalar matn sifatida aynan bag, lekin indeks tanlovlari boshqa. Birinchi a dan foydalanilganda undan oldin b ning bitta uchrashi mavjud, keyingi g lardan ikkitasini tanlash mumkin. Ikkinchi a dan foydalanilganda undan oldin uchta b, undan keyin bitta g bor. Jami ikki va uch, ya’ni besh. Shu kombinatorik mustaqil hisob DP bilan mos.

## Murakkablik, tuzoqlar va patternlar

Noyob yozilishlar algoritmi O(n+σ) vaqt, O(σ) yordamchi xotira; aniq namuna algoritmi O(nm+n+m) vaqt va O(m+1) yordamchi xotira. m>n bo‘lsa, aniq namuna mavjud emas va javobni darhol nol qaytarish mumkin. Katta alifboda last uchun lug‘at ishlatiladi, vaqt lug‘at amallarining narxiga bog‘liq. Java da modul manfiy qoldiq berishi mumkin; `((x % M)+M)%M` yoki natijani avval normallashtirish kerak. Ikki qoldiq yig‘indisi int chegarasiga sig‘sa ham, boshqa modul va ko‘paytirish uchun long kerak bo‘lishi mumkin.

- **Tuzoq 1.** Barcha indeks niqoblarini sanab, bir xil yozilishlarni takror hisoblash. Masalada aynan nima turli deb atalganini aniqlang.
- **Tuzoq 2.** last[c] ga yangi D ni yozish. Ayirish uchun c dan oldingi prefiks hajmi kerak.
- **Tuzoq 3.** Bo‘sh ketma-ketlik uchun bazani nol qo‘yish. Birinchi belgi bilan yangi natija hosil bo‘lmay qoladi.
- **Tuzoq 4.** Namuna DP da chapdan o‘ngga yurish. S=`a`, T=`aa` bo‘lsa, bitta a ikki marta ishlatiladi.
- **Tuzoq 5.** Noyob natijalar sonidan bo‘shni ayirishni unutish, yoki aniq bo‘sh namuna uchun bitta javobni nolga almashtirish.

Olimpiada patternlari: turli o‘chirish natijalarini hisoblash; berilgan yozilishni nechta usulda tanlash; takrorlangan harflarda ikki karra sanash; belgilangan uzunlikdagi turli ketma-ketliklar. Oxirgi variantda uzunlik qo‘shimcha holatga aylanadi. D_i[k] uzunligi k bo‘lgan noyob yozilishlar soni bo‘lsa, yangi c qo‘shish D_{i−1}[k−1] ta nomzod beradi. Oldingi c dan oldingi prefiksning k−1 uzunlikdagi natijalari takror bo‘ladi; ularni ayirish kerak. Ushbu kengaytmada vaqt va xotira alifbo hamda maksimal uzunlikka bog‘liq. Shunchaki barcha uzunliklarni yig‘ish o‘rniga ularni alohida yuritish nima sababdan kerakligini tushunish muhim.

## Mashq va tekshiruv strategiyasi

Birinchi dastur bir satr, ikkinchisi ikkita satr qabul qiladi. Mustaqil oracle uchun kichik satrning barcha 2^n indeks niqoblarini yarating. Noyob variantda satrlarni set ga joylang, aniq variantda har bir niqobning hosil qilgan satri T ga tengligini tekshiring. Har ikki natijani bir xil testda ko‘rib, ularning nega boshqa bo‘lishini izohlang. Uzun satrlarda faqat bir xil harflar bilan test qiling: noyob natijalar n, uzunligi m bo‘lgan bir xil harfli namuna uchun tanlovlar binomial koeffitsiyentga teng. Bu katta kirishda ham mustaqil matematik oracle beradi. Laboratoriyada har qadamdagi eski last va yangi D hamda aniq namuna DP qatorini yonma-yon o‘qing.

## Kengaytma: oxirgi harf bo‘yicha ajratish

Noyob natijalarni yana boshqa usulda ifodalash mumkin. E[c] — oxiri c bilan tugaydigan barcha turli bo‘sh bo‘lmagan ketma-ketliklar soni. D=1+sum(E) bo‘lsin. Yangi c kelganda, oldingi har bir natijaga c qo‘shish aynan D ta turli yozilish beradi. Avval mavjud c bilan tugaydigan barcha yozilishlar ham yangi guruh ichiga kiradi. Shuning uchun E[c] ni D ga almashtiramiz, boshqa harflarning E qiymati o‘zgarmaydi. D ning yangi qiymati eski D dan eski E[c] ni ayirib yangi E[c] ni qo‘shish orqali topiladi. Bu aynan oldingi formula bilan teng. Ikki modeldan birini eslab qolish o‘rniga nega ular bir xil ekanini tushunish keyingi sanash masalalarida foydali.

| Prefiks | E[a] | E[b] | E[c] | D |
|---|---:|---:|---:|---:|
| ε | 0 | 0 | 0 | 1 |
| a | 1 | 0 | 0 | 2 |
| ab | 1 | 2 | 0 | 4 |
| aba | 4 | 2 | 0 | 7 |
| abac | 4 | 2 | 7 | 14 |

Masalan, abac oxiriga yana b qo‘shilsa, E[b] eski ikki emas, o‘n to‘rt bo‘ladi. D=14−2+14=26. Guruhlar oxirgi harfi bilan farqlangani uchun ularning kesishmasi yo‘q. Bu usul orqali muayyan oxirgi harf bilan tugaydigan natijalar sonini ham bevosita olish mumkin. Agar alifbo katta bo‘lsa, faqat uchragan harflar uchun lug‘at yuritish kifoya. Shu bilan birga D ni doimiy yangilash har safar butun lug‘atni yig‘ish xarajatidan qutqaradi.

Aniq namuna uchun yana bir foydali optimallashtirish: T dagi har bir harfning pozitsiyalarini oldindan ro‘yxatga yig‘ing. S dagi joriy c harfida faqat T ning c bilan tugaydigan prefikslarini yangilang. Pozitsiyalarni kamayuvchi tartibda ko‘rib chiqish bir qatorli invariantni saqlaydi. Eng yomon holatda barcha belgilar bir xil bo‘lsa hali ham O(nm) amal, ammo kam uchraydigan mos harflar uchun ish sezilarli kamayadi. Bu g‘oya LCS ning siyrak mosliklarga asoslangan variantlari bilan bog‘liq, lekin bu yerda tanlovlarni sanash uchun qo‘shish ishlatiladi.

Masalan, S ning barcha belgisi a, T ning uzunligi m bo‘lib hammasi a bo‘lsa, har qanday m indeks tanlovi yagona yozilishni beradi. Aniq namuna natijasi C(n,m), noyob uzunligi m natijalar soni esa n≥m bo‘lsa bir. Pascal ayniyati C(i,j)=C(i−1,j)+C(i−1,j−1) aynan namuna DP formulasiga mos keladi. m=0 bo‘lsa C(n,0)=1, m>n bo‘lsa nol. Ushbu holatlarni matematik oracle sifatida ishlating. Katta modul bilan hisoblashda binomial koeffitsiyentni to‘liq butun son sifatida mustaqil hisoblab so‘ng modul olish sinov uchun ishonchli, ishlab chiqarish algoritmi uchun esa qimmat bo‘lishi mumkin. Darsdagi ikkita dastur aynan farqli natija tushunchalarini ajratishni o‘rgatadi.
