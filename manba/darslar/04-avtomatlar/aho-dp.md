# Aho–Corasick avtomati ustida DP

## Nega oddiy sanash yetarli emas?

Uzunligi n bo‘lgan a va b harflaridan tuzilgan barcha satrlar ichida ma’lum namunalar umuman uchramasligi kerak. Masalan, `aa` taqiqlangan bo‘lsa, ketma-ket ikkita a yozib bo‘lmaydi. Bunday satrlar sonini kichik n da ikkilik niqoblar orqali sanash mumkin, lekin n yuz ming bo‘lsa barcha ikki darajali variantlarni yaratish imkonsiz. Bitta qisqa taqiqlangan so‘z uchun oxirgi bir nechta belgini eslab qolish yetarli bo‘lishi mumkin. Ko‘plab uzun namunalar berilganda bu usul juda ko‘p tarix yaratadi. Aho–Corasick avtomati (Aho–Corasick automaton) tarixni lug‘at prefiksi bo‘lgan eng uzun suffiksga siqadi. Bu holat kelajakda qanday taqiqlangan namuna tugashi mumkinligini aniqlash uchun yetarli.

Tasavvur qiling, parol yozayotgan odamning yonida tekshiruvchi bor. Tekshiruvchi butun avvalgi parolni xotirada saqlamaydi; u hozir qaysi taqiqlangan so‘zning bosh qismiga yaqinlashganini biladi. Yangi harf kelganda avtomat holati o‘zgaradi. Agar taqiqlangan namuna tugasa, shu yo‘lni bekor qilamiz. Aks holda yangi holatga yetib kelgan variantlar sonini oshiramiz. Ko‘plab turli prefikslar bir holatga kelishi mumkin va keyingi ruxsat etilgan davomlar ular uchun aynan bir xil bo‘ladi. Dinamik dasturlash (DP) bu prefikslarning sonini bitta qiymatda jamlaydi.

## Holat, yomon tugun va rekurrent formula

V — avtomat holatlari soni. `bad[v]` v holatida hech bo‘lmasa bitta taqiqlangan namuna tugashini bildiradi. Terminal tugunlar yomon, lekin faqat terminallarni belgilash yetarli emas. Failure havolasi orqali terminalga boradigan holat ham yomon. Masalan, lug‘atda `abx` va `b` bo‘lsa, `ab` holati o‘zi terminal emas, ammo oxirida b taqiqlangan. BFS tartibida `bad[v] = terminal[v] OR bad[fail[v]]` formulasidan foydalanamiz. Failure holati qisqaroq, demak uning bad qiymati avval hisoblangan.

`dp[i][v]` — uzunligi i bo‘lgan, hech qayerida taqiqlangan namuna uchramagan va avtomatni v holatda qoldirgan satrlar soni. Dastlab `dp[0][0]=1`, boshqa holatlar nol. Bo‘sh namuna taqiqlanmagan deb hisoblaymiz. Har xavfsiz v va har ruxsat etilgan c uchun u = go[v][c]. Agar u yomon bo‘lmasa `dp[i+1][u] += dp[i][v]`. Hisoblar masala talabiga ko‘ra modul bo‘yicha olinadi; dasturlarda modul bir milliard yetti. Bir uzunlik qatlamidan faqat keyingi qatlamga o‘tiladi, shu sabab ikkita V o‘lchamli massiv yetarli. Oxirida barcha holatlardagi qiymatlar yig‘indisi javob bo‘ladi; bitta yakuniy holat shart emas.

```text
build AC(patterns)
for v in BFS order: bad[v] |= bad[fail[v]]
d = [0]*V; d[root] = 1
repeat n times:
    e = [0]*V
    for v in states:
        for c in allowed alphabet:
            u = go[v][c]
            if not bad[u]: e[u] = (e[u]+d[v]) mod M
    d = e
return sum(d) mod M
```

## Birinchi misol: aa taqiqlangan

Ildizni nol, a holatini bir, aa holatini ikki deb belgilaymiz. Ikkinchi holat yomon. Ildizdan a orqali birga, b orqali nolga o‘tiladi. Bir holatidan b orqali nolga, a orqali ikki yomon holatga boriladi. Ikkinchi holatga kelgan yo‘lni hisoblamaymiz. Quyidagi jadval d massivining ikki xavfsiz komponentini ko‘rsatadi.

| i | dp[i][0] | dp[i][1] | Jami | Yaroqli satrlar |
| --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 1 | ε |
| 1 | 1 | 1 | 2 | b, a |
| 2 | 2 | 1 | 3 | bb, ab, ba |
| 3 | 3 | 2 | 5 | bbb, abb, bab, bba, aba |
| 4 | 5 | 3 | 8 | jadval orqali |

Nol holatga b harfi bilan avvalgi ikkala xavfsiz holatdan o‘tamiz, bir holatga faqat noldan a orqali kelamiz. Demak d0 yangi = d0+d1, d1 yangi = d0. Bu Fibonacci rekurrentiga teng, lekin avtomat yondashuvi taqiqlangan namunalar ko‘payganda ham umumiy qoladi. Uzunligi to‘rt bo‘lgan satrlarni qo‘lda yaratish o‘rniga sakkiz qiymatini ikkita yig‘indi bilan topdik. Har qatlamda jami satrlar soni ko‘payadi, ammo holatlar soni o‘zgarmaydi.

## Ikkinchi misol: ab va ba taqiqlangan

Trie prefikslari ε, a, ab, b, ba. Ab va ba yomon. Birinchi belgidan keyin faqat a holati yoki b holati qoladi. Keyingi belgida a dan a orqali yana a ga, b dan b orqali yana b ga o‘tiladi; boshqa harf taqiqni buzadi. Shuning uchun bo‘sh satrdan tashqari har uzunlikda ikkita yaroqli satr bor.

| Uzunlik | ε | a | b | ab, ba | Jami |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 | 2 |
| 2 | 0 | 1 | 1 | 0 | 2 |
| 3 | 0 | 1 | 1 | 0 | 2 |
| 4 | 0 | 1 | 1 | 0 | 2 |

Bu misol avtomatda sikl bo‘lishi mumkinligini ko‘rsatadi. Trie da faqat chuqurlik ortadi, to‘liq go jadvalida esa a dan yana a ga qaytamiz. Shuning uchun holatlar grafigi ustida oddiy teskari topologik DP ishlamaydi. Uzunlik o‘lchami orqali yangi asiklik graf hosil qilamiz: har o‘tish i dan i+1 ga boradi. Shu sabab dinamik dasturlash to‘g‘ri va sikllar muammo tug‘dirmaydi.

## Juda katta n: matritsa darajalash

O(nV sigma) vaqt n kichik yoki o‘rtacha bo‘lganda yaxshi. Agar n o‘nning o‘n sakkizinchi darajasigacha yetishi, V esa masalan ellikdan kichik bo‘lishi mumkin bo‘lsa, DP ni matritsaga aylantiramiz. T[v][u] — xavfsiz v dan xavfsiz u ga olib boradigan harflar soni. Matritsa elementiga bir emas, ba’zida ikki yoki undan katta qiymat yoziladi: turli harflar bir holatga olib borishi mumkin. D ni satr vektor deb olsak, keyingi d = dT. N ta qadam uchun d = d0 T^n. Ikkilik darajalash (binary exponentiation) T^n ni log n ta matritsa ko‘paytirishi bilan hisoblaydi. Daraja nol bo‘lsa boshlang‘ich vektor o‘zgarmaydi. Java da har ko‘paytirishdan so‘ng modul olish kerak, chunki uzoq yig‘indi long chegarasidan chiqishi mumkin. Ikki normallashtirilgan modul qiymati ko‘paytmasi long ga sig‘adi, lekin juda ko‘p ko‘paytmalar yig‘indisi sig‘masligi mumkin.

Aa misolida xavfsiz holatlar uchun T matritsasining birinchi qatori (1,1), ikkinchisi (1,0). Ikki darajasi (2,1), (1,1) qatorlardan iborat. Boshlang‘ich vektor (1,0) ni T² ga ko‘paytirsak (2,1) chiqadi; uchta uzunligi ikki bo‘lgan satr. T⁴ ning birinchi qatori (5,3) bo‘ladi; sakkiz satr. Bu aynan avvalgi jadval bilan bir xil. Matritsa ishlatilganda yomon holatlarning qatorlari va ustunlarini nol qoldirish yoki ularni siqib chiqarish mumkin. Birinchi variant kodni soddalashtiradi, ikkinchisi matritsa hajmini kamaytiradi.

## To‘g‘rilik isboti

<details><summary>DP va matritsa invariantlari</summary>

Induksiya bazasi i nol: yagona bo‘sh satr ildizda, taqiqlangan bo‘sh namuna yo‘q. Induksiya farazi sifatida dp[i] barcha xavfsiz i uzunlikli satrlarni aniq bir marta, holati bo‘yicha sanaydi deb olamiz. Har shunday satrga ruxsat etilgan c ni qo‘shamiz. Avvalgi prefiks xavfsiz bo‘lgani uchun yangi taqiqlangan uchrash faqat yangi belgida tugashi mumkin. AC invarianti bo‘yicha barcha shu joyda tugagan namunalar yangi holat va failure zanjirida mavjud. Shuning uchun bad[u] aynan yangi satrni bekor qilish shartidir.

Xavfsiz davomlarning barchasi dp[i+1][u] ga qo‘shiladi. Hech bir uzunligi i+1 satr ikki marta hosil bo‘lmaydi: undan oxirgi belgini olib tashlash bilan yagona i uzunlikli prefiks va yagona c tiklanadi. Demak DP to‘liq va ortiqcha sanamaydi. Modul olish yig‘indi hamda ko‘paytmalar kongruentligini saqlaydi. Matritsa elementi T[v][u] aynan bir qadamdagi davomlar soni; vektor va matritsa ko‘paytmasi rekurrent formula bilan bir xil. Assotsiativlik orqali i qadam natijasi d0 T^i bo‘ladi. Ikkilik darajalash n ning bitlarini ko‘rib, kerakli ikki darajalarni ko‘paytiradi. Shunday qilib tez variant ham xuddi oddiy DP hisoblaydigan natijani beradi.

</details>

## Murakkablik va kengaytmalar

AC qurish O(sigma V+L), odatiy DP O(nV sigma), qo‘shimcha xotira O(V) ikkita qatlam uchun. Matritsa usuli O(V³ log(n+1)) vaqt va O(V²) xotira oladi. V katta bo‘lsa bu usul qimmat, shuning uchun faqat n katta degan sabab bilan matritsa tanlamang. Masalan, V o‘n ming bo‘lsa, zich matritsaning o‘zi yuz million element saqlaydi. Sparse o‘tishlar oddiy DP ga mos, ammo matritsa kvadratlanganda zichlashishi mumkin. Dasturdagi matritsa kichik holatlar soni uchun mo‘ljallangan. Alifbo a va b; umumiy alifbo uchun ichki harf sikli kengaytiriladi.

Kamida bitta taqiqlangan namuna uchrashi kerak bo‘lsa, jami sigma^n dan xavfsizlar sonini ayirish mumkin. Aynan k ta uchrash kerak bo‘lsa, DP ga uchrashlar soni o‘lchamini qo‘shib, har holatning output miqdorini hisoblash kerak; ustma-ust mosliklarni alohida sanash shartiga e’tibor bering. Ma’lum bir prefiks bilan boshlanishi kerak bo‘lgan satrlar uchun avval prefiksni avtomatdan o‘tkazib boshlang‘ich holatni tanlaymiz. Bitta mos satrni tiklash uchun sonlar o‘rniga mavjudlik DP yoki ota ko‘rsatkichlar saqlanishi mumkin. Leksikografik k-chi xavfsiz satr uchun qolgan uzunlik bo‘yicha davomlar sonini hisoblab, alifbo tartibida bloklarni tashlaymiz; bu yerda modulo o‘rin tanlashni buzadi, k gacha to‘yintirilgan aniq sanash kerak.

## Tuzoq bloklari

- **Bad merosi:** terminal bo‘lmagan tugun ham failure zanjirida terminal bo‘lsa yomon.
- **Qatlamlar:** joriy dp ni joyida yangilash bitta iteratsiyada bir nechta harf qo‘shib yuboradi.
- **Matritsa:** bir holatga ikki harf olib borsa T elementini ikkiga tenglang, boolean yetmaydi.
- **Modul:** Java da ko‘paytirish long, yig‘indi har qadamda modul bo‘yicha kamaytiriladi.
- **Bo‘sh satr:** n nol bo‘lsa, bo‘sh taqiq yo‘qligida javob bir; terminal bo‘sh namuna alohida holat.

## Olimpiada patternlari

- **Taqiqlangan qism satrlar:** keyingi belgi uchun yetarli tarix AC holati.
- **Uzunligi n bo‘lgan satrlar soni:** holat va uzunlik bo‘yicha DP tabiiy.
- **Juda katta uzunlik, kam holat:** matritsa darajalash variantini baholang.
- **Kamida bir uchrash:** to‘ldiruvchi hodisa orqali jami minus xavfsiz natijani oling.

## Tanlov tahlili: DP, matritsa va oddiy formula

Agar taqiqlangan namunalar faqat bitta harfdan iborat bo‘lsa, avtomat qurish shart emas. Masalan a taqiqlangan ikkilik alifboda har pozitsiyada faqat b yozish mumkin, demak istalgan uzunlik uchun javob bir. Agar ikkala harf ham taqiqlangan bo‘lsa, faqat bo‘sh satr yaroqli. Bu oddiy misollar bad qiymatlarini tekshirish uchun yaxshi. Taqiqlangan so‘z uzunligi n dan katta bo‘lsa, u hech qachon uchramaydi; barcha ikkilik satrlar soni ikki darajali n ga teng. Dasturda ushbu holat uchun maxsus optimallashtirish bo‘lmasa ham oddiy DP to‘g‘ri natija beradi, chunki chuqur terminalga yetish uchun yetarli belgi yo‘q. Biroq juda katta lug‘atda imkonsiz uzunlikdagi namunalarni avval olib tashlash hisobni tezlashtirishi mumkin.

Oddiy DP bilan matritsa darajalashni amalda tanlashda n va V ni birgalikda baholang. Masalan n ming va V yuz bo‘lsa, ikki harfli o‘tishlar uchun oddiy DP taxminan ikki yuz ming amal bajaradi. Zich matritsa ko‘paytirishi esa bitta kvadratlashning o‘zida millionga yaqin ko‘paytirishni talab qiladi. Aksincha n juda katta, V o‘n atrofida bo‘lsa, bir necha o‘n matritsa kvadrati kifoya. Faqat katta n uchun matritsa har doim afzal degan xulosa chiqarmang; holatlar sonining kubi ham muhim.

## Testlash mashqi

Kichik n uchun ikkilik satrlarni to‘liq yarating va har birida taqiqlangan namunalarni oddiy substring qidiruvi bilan tekshiring. Shu etalon orqali failure merosidagi xatoni ham aniqlash mumkin. Masalan `aba` va `b` taqiqlanganida b bor istalgan satr bekor qilinadi, hatto avtomat `ab` kabi terminal bo‘lmagan holatga kelgan bo‘lsa ham. Yana bo‘sh lug‘atni sinang: barcha yo‘llar ruxsat etilgan va javob ikki darajali n ga teng. Matritsa variantini kichik n da brute force bilan, kattaroq n da oddiy DP bilan solishtirish mumkin. Juda katta n da oddiy taqiq uchun mustaqil tez darajalash formulasi yaxshi qo‘shimcha etalon bo‘ladi.
