# Edit Distance va Hirschberg algoritmi

## Intuitiv g‘oya

Matn muharriri bir so‘zni boshqasiga aylantirayotganda belgini o‘chirishi, yangi belgi kiritishi yoki mavjud belgini almashtirishi mumkin. Masalan, `kitten` so‘zidan `sitting` so‘ziga o‘tish uchun k ni s ga, e ni i ga almashtiramiz va oxiriga g qo‘shamiz. Bu uchta amal. Faqat birinchi kelgan mos belgini tanlash har doim optimal emas: hozirgi kichik xato keyin ko‘p o‘chirishlarga olib kelishi mumkin. Dinamik dasturlash hamma zarur variantlarni prefikslar bo‘yicha tekshiradi. Tahrir masofasi (edit distance), aniqrog‘i Levenshtein masofasi, eng kam birlik narxli amallar sonidir.

Bu darsning ikkinchi maqsadi masofani bilish bilan amallarni bilish orasidagi farqni tushunish. Dasturdan faqat uch sonini chiqarish so‘ralishi mumkin, ammo ayrim masalalarda qanday qilib o‘zgartirish kerakligi ham talab qilinadi. Oddiy jadval buni bajaradi, lekin katta satrlarda juda ko‘p xotira talab qiladi. Hirschberg usuli bo‘lib yechish (divide and conquer) va ikki yo‘nalishli DP qatorlari yordamida optimal yo‘lni to‘liq jadvalsiz tiklaydi. Klassik Hirschberg LCS uchun taqdim etilgan; shu kesim g‘oyasini birlik narxli Levenshtein tekislashiga qo‘llaymiz.

## Holat va rekurrent formula

D[i][j] S ning i uzunlikdagi prefiksini T ning j uzunlikdagi prefiksiga aylantirish narxi. Bo‘sh prefiksga aylantirish uchun i ta belgi o‘chiriladi; bo‘sh prefiksdan j ta belgi qo‘shiladi. Shuning uchun D[i][0]=i va D[0][j]=j. Oxirgi amal uch turdan biri: S ning oxirgi belgisini o‘chirish, T ning oxirgi belgisini kiritish, yoki oxirgi ikki belgini moslashtirish. Mos belgilar narxi nol, turli belgilar narxi bir. Bitta diagonaldagi moslashtirish almashtirishni ifodalaydi, ikki belgini joy almashtirish alohida bitta amal emas. Damerau–Levenshtein masofasida qo‘shimcha transpozitsiya bo‘lishi mumkin, ammo bu darsdagi formula uni hisoblamaydi.

```text
D[i][0] = i; D[0][j] = j
for i = 1 ... n:
    for j = 1 ... m:
        cost = (S[i-1] != T[j-1])
        D[i][j] = min(D[i-1][j]+1, D[i][j-1]+1, D[i-1][j-1]+cost)
```

<details><summary>DP va tekislashning to‘g‘rilik isboti</summary>

Tekislash (alignment) ikkita bir xil uzunlikdagi qator bo‘lib, har ustun ikki belgi yoki bitta belgi va bo‘shliqdan iborat. Ikkalasi bir vaqtda bo‘shliq bo‘la olmaydi. Bo‘shliqlarni olib tashlaganda asl S va T qayta hosil bo‘ladi. Birinchi qator bo‘shlig‘i kiritish, ikkinchi qator bo‘shlig‘i o‘chirish, turli ikki belgi almashtirish bo‘ladi. Har tekislash haqiqiy tahrirlar ketma-ketligini beradi. Aksincha optimal tahrirlar ketma-ketligini asl belgilarning tartibi saqlangan tekislashga keltirish mumkin: bir belgini qayta-qayta almashtirish yoki avval kiritib keyin o‘chirish kabi ortiqcha amallar olib tashlanadi; asl belgilar o‘z tartibini o‘zgartirmaydi. Demak eng qisqa tekislash narxi masofaga teng.

Tekislashni (0,0) dan (n,m) ga yo‘l deb ko‘ramiz. Vertikal qadam birinchi satr belgisini iste’mol qiladi, gorizontal qadam ikkinchi satr belgisini, diagonal ikkalasini. Qadam og‘irliklari yuqoridagi narxlar. Har yo‘lning oxirgi qadami uch imkoniyatdan biri. Oldingi qism optimal bo‘lmasa, uni arzonroq yo‘lga almashtirib butun narxni kamaytirish mumkin. Induksiya i+j bo‘yicha barcha oldingi kataklar to‘g‘riligini faraz qiladi, oxirgi qadamlarning minimumi esa barcha yo‘llarni qamrab oladi. Shunday qilib rekurrent formula to‘g‘ri. Bazaviy chegaralarda bitta turdagi qadam majburiy va narx prefiks uzunligiga teng.

</details>

## Birinchi misol: abc ni ac ga aylantirish

| i / j | ε | a | c |
|---|---:|---:|---:|
| ε | 0 | 1 | 2 |
| a | 1 | 0 | 1 |
| b | 2 | 1 | 1 |
| c | 3 | 2 | 1 |

Jadval oxiridagi bir qiymat minimal tahrir soni. (3,2) da c bilan c mos, diagonal (2,1) ga nol narxda o‘tamiz. (2,1) da b ni o‘chirish bilan (1,1) ga qaytamiz. (1,1) da a bilan a mos. Tekislashning birinchi qatori `abc`, ikkinchisi `a-c`. Teskari yurishdan chiqqan belgilarni teskari tartibdan normal tartibga qaytarish kerak. Amallarni chapdan o‘ngga bajarganda joriy indeks siljishini ham hisobga oling: o‘chirishdan keyin navbatdagi belgi shu indeksga keladi, kiritishdan keyin esa oldinga yuriladi.

## Hirschberg: o‘rta kesim

S ni o‘rtadan ajratamiz: S1 va S2. T ni qaysi j da ajratishni bilmaymiz. Optimal yo‘l i=mid qatoridan hech bo‘lmasa bir marta o‘tishi kerak, chunki i har qadamda ko‘pi bilan birga ortadi. F[j] — S1 dan T ning j uzunlikdagi prefiksiga masofa, B[j] — S2 dan T ning j dan boshlanuvchi suffiksiga masofa. Oldinga DP F ning hamma qiymatlarini bitta qatorga beradi. Orqaga hisob uchun S2 va T ni teskari yo‘nalishda o‘qiymiz, olingan R massivida B[j]=R[m−j]. Endi F[j]+B[j] eng kichik bo‘lgan j ni tanlaymiz.

```text
align(S interval, T interval):
    agar biri bo‘sh: bo‘shliqlar bilan tekisla
    agar birining uzunligi 1: eng arzon bitta moslashtirishni tanla
    mid = S intervalining o‘rtasi
    F = oldinga oxirgi qator(S chap, T)
    R = teskari oxirgi qator(S o‘ng, T)
    j = argmin(F[j] + R[m-j])
    vaqtinchalik qatorlarni bo‘shat
    align(S chap, T chap)
    align(S o‘ng, T o‘ng)
```

<details><summary>Hirschberg kesimi va murakkablik isboti</summary>

Har bir j uchun F[j] narxli optimal chap yo‘l va B[j] narxli optimal o‘ng yo‘lni ulash mumkin, demak global optimal masofa bu yig‘indidan katta emas. Aks tomondan istalgan optimal yo‘l i=mid qatoridagi biror j dan o‘tadi. Uning chap qismi F[j] dan, o‘ng qismi B[j] dan arzon bo‘la olmaydi. Shu sababli global optimal narx barcha yig‘indilar minimumidan kichik emas. Tenglik kelib chiqadi. Minimumni beruvchi har qanday kesim optimal yo‘lni tiklash uchun yetarli. Rekursiya S uzunligini ikki qismga bo‘lgani sabab tugaydi. Bitta belgi qolganida uni mos belgiga qo‘yish, agar moslik yo‘q bo‘lsa bitta almashtirish qilish va qolgan belgilar uchun bo‘shliq ishlatish optimal. Hech qanday diagonal ishlatmaslik bitta o‘chirish va barcha kiritishlarni talab qilib, arzonroq bo‘la olmaydi.

Har rekursiv tugunda S uzunligi a, T uzunligi b bo‘lsa, ikki qatorning jami ishi O(ab+b). Farzandlarning maydonlari yig‘indisi ko‘pi bilan ceil(a/2)·b; a kamida ikki bo‘lsa, bu ab ning ko‘pi bilan uchdan ikki qismi. Demak barcha darajalardagi katak ishlari geometrik yig‘indi bilan O(nm). Nol uzunlikli bazalar va chiqish yozish O(n+m) vaqt talab qiladi. Qatorlarni alohida funksiya ichida yaratib, kesimni qaytargach bo‘shatamiz. Interval indekslaridan foydalanamiz, rekursiv satr nusxalarini saqlamaymiz. Bir vaqtda O(m) ishchi qator, O(log(n+1)) rekursiya steki, O(n+m) chiqish saqlanadi. Xotira hisobida chiqishni alohida ko‘rsatish shart; faqat masofa kerak bo‘lsa, oddiy ikki qatorli DP qisqaroq satrga mos O(min(n,m)+1) xotira beradi.

</details>

## Ikkinchi misol: kesimni qo‘lda hisoblash

S=`abc`, T=`ac`, mid=1, S1=`a`, S2=`bc`. F qatori a dan bo‘sh satr, a, ac ga masofalarni beradi. R qatori `cb` dan `ca` prefikslariga masofalar bo‘lib, R ni teskari indekslaymiz. Kesim j=1 tanlanadi. Keyin `a` bilan `a`, `bc` bilan `c` alohida yechiladi. Natija yana `abc` va `a-c`. Bu juda kichik misol bo‘lsa ham, global kesimni mahalliy eng yaxshi F qiymatining o‘zi bilan emas, ikkala qism yig‘indisi bilan tanlash zarurligini ko‘rsatadi.

| j | T chap | F[j] | B[j] | Jami |
|---|---|---:|---:|---:|
| 0 | ε | 1 | 1 | 2 |
| 1 | a | 0 | 1 | 1 |
| 2 | ac | 1 | 2 | 3 |

## Tuzoqlar va olimpiada patternlari

- **Tuzoq 1.** Birinchi qator va ustunni nol qilish. Bu LCS bazasi; tahrir masofasida kiritish va o‘chirish narxi bor.
- **Tuzoq 2.** Teskari qatorni R[j] bilan qo‘shish. T suffiksi uzunligi m−j, shuning uchun aynan R[m−j] kerak.
- **Tuzoq 3.** Rekursiya ichida ikkita qatorni saqlab qolish. Kesim alohida funksiyada hisoblanmasa, ayrim T intervallari kichraymaydi va xotira ortadi.
- **Tuzoq 4.** Bo‘shliq belgisini asl alifboda ham ishlatish. Dastur a–z va bo‘sh satrni qabul qiladi, defis faqat tekislash belgisi.
- **Tuzoq 5.** Har qanday optimal tekislashni aynan bitta namuna bilan taqqoslash. Teng narxli turli yo‘llar bor, test asl satrlar tiklanishi va amallar narxini tekshirishi kerak.

Olimpiadada so‘zlarni o‘zgartirishning minimal narxi, genetik ketma-ketliklarni tekislash, ikki fayl orasidagi tahrirlar va cheklangan xotirada optimal yo‘lni chiqarish kabi belgilar bu usulga ishora qiladi. Faqat o‘chirish va kiritish ruxsat etilsa, masofa n+m−2LCS. Almashtirish bir birlik bo‘lsa, bu formula umumiy holatda noto‘g‘ri: a ni b ga bir almashtirish bilan o‘zgartirish mumkin. Narxlar turlicha bo‘lsa, DP qadam og‘irliklari o‘zgaradi, Hirschberg kesim dalili esa o‘zgarmaydi; orqaga yo‘nalishda narxlar izchil qo‘llanishi va bazalar moslashtirilishi kerak.

Kichik masofa chegarasi k berilgan bo‘lsa, faqat |i−j|≤k bo‘lgan diagonal bandni tekshirish mumkin: har bir birlik kiritish yoki o‘chirish diagonal farqini birga o‘zgartiradi. Shu banddan chiqib ketgan yo‘lning narxi k dan katta bo‘ladi. Bunday optimallashtirish hamma masofani hisoblash emas, berilgan chegaragacha qaror qilish uchun foydali. Kichik k va juda uzun matn bo‘lsa, oddiy kvadratik algoritmni ishlatishdan oldin shu shartni qidiring.

## Amaliy dasturlar va laboratoriya

Birinchi dastur ikki qatorli masofa, ikkinchi dastur Hirschberg bilan masofa va ikki tekislangan qatorni chiqaradi. Ularni bir xil kirishda sinang. Laboratoriya DP jadvali bo‘yicha har bir katakni va kesimlarning F, B qiymatlarini ko‘rsatadi. Bo‘sh satr, teng satr, butunlay farqli satr va bitta belgi qoladigan holatlarni alohida sinang. Optimal masofani mustaqil rekursiv oracle bilan kichik satrlarda hisoblash mumkin. Tiklangan yo‘lni tekshirishda birinchi qatordan defislarni olib tashlab S, ikkinchisidan olib tashlab T chiqishini, bo‘shliq jufti yo‘qligini va teng bo‘lmagan ustunlar soni masofaga tengligini tekshiring. Bu tekshiruv faqat umumiy qiymatni solishtirishga qaraganda kuchliroqdir.

## Chuqurroq tahlil: yo‘l kesimini tanlash va tahrirlar ketma-ketligi

Ikkinchi kichik misol sifatida `ab` va `ba` ni oling. S ning chap qismi a, o‘ng qismi b. F massivida bo‘sh T prefiksi uchun bir, b uchun bir, ba uchun bir turadi. B massivi b dan ba ga bir, a ga bir, bo‘sh satrga bir masofani saqlaydi. Har bir kesimning jami narxi ikki. Demak o‘rta kesim yagona emas. Eng kichik j tanlansa avval a o‘chiriladi, keyin b moslanadi va a kiritiladi. O‘rtadagi j tanlansa ikkita almashtirish hosil bo‘ladi. Har ikkisi ham optimal. Bu misol testda nima uchun aniq bitta tekislangan qatorni majburlash noto‘g‘ri ekanligini ko‘rsatadi.

| j | F | B | Jami |
|---|---:|---:|---:|
| 0 | 1 | 1 | 2 |
| 1 | 1 | 1 | 2 |
| 2 | 1 | 1 | 2 |

Amallarni haqiqiy satrga qo‘llash uchun tekislangan qatorlarni chapdan o‘ngga o‘qing. Joriy satr indeksini boshida nolga qo‘ying. Birinchi qatorda defis, ikkinchisida harf bo‘lsa, shu indeksga harfni kiriting va indeksni oshiring. Ikkinchi qatorda defis bo‘lsa, joriy belgini o‘chiring va indeksni o‘zgartirmang. Ikkala qatorda harf bo‘lsa, ular farqli bo‘lganda almashtiring, so‘ng indeksni oshiring. Induktiv invariant: shu paytgacha qayta ishlangan chiqish prefiksi aynan T ning tegishli prefiksiga teng, qolgan qism esa S ning hali iste’mol qilinmagan suffiksi. Shu sababli amallar haqiqatan yakunda T ni beradi. Biroq satrni har safar fizik nusxalash kvadratik xarajat keltirishi mumkin; masala amallarni chiqarishni so‘rasa, faqat indeks va amal yozish kifoya.

Hirschberg uchun kesim qatorlarini tekshirishda kichik to‘liq DP jadvali oracle bo‘la oladi. Har rekursiv tugunda minimum yig‘indi lokal to‘liq jadvalning oxirgi katagiga teng bo‘lishi shart. S ning uzunligi juda katta va T bitta belgidan iborat bo‘lsa, bazaviy holat alohida ishlashi kerak; aks holda uzun rekursiya yoki ortiqcha massivlar paydo bo‘ladi. Ushbu arxivdagi dastur T uzunligi m bo‘yicha ishchi qator ajratadi. Xotirani eng qisqa satrga moslash uchun dastlab S va T ni kerak bo‘lsa almashtirib, yakuniy tekislangan qatorlarni yana almashtirish mumkin. Narxlar simmetrik bo‘lgan birlik Levenshtein uchun bu to‘g‘ri; kiritish va o‘chirish narxlari farqli masalada narxlarni ham mos ravishda almashtirish zarur. Bunday optimallashtirishni alohida mashq sifatida bajarish foydali.

Agar ikkala satr juda uzun bo‘lsa, chiziqli xotira vaqt muammosini hal qilmaydi. Masalan, bir millionga bir million katak hisoblash baribir juda katta ish. Masalaning masofa chegarasi, satrlarning o‘xshashligi yoki maxsus alifbosi kabi shartlarni tekshirish zarur. Hirschberg asosan optimal yo‘l kerak va kvadratik hisoblash vaqtiga ruxsat bor, ammo kvadratik xotira yetmaydigan vaziyat uchun mos.
