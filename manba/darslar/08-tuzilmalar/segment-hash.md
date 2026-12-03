# Segment daraxtida ikki modulli hash

## Maqsad va intuitiv g‘oya

Tasavvur qiling, musobaqada sizga ikki yuz ming belgidan iborat matn berildi. Har bir amalda bitta harf almashtiriladi yoki berilgan oraliq teskari o‘qilganda ham o‘zgarmasligi so‘raladi. Birinchi fikr juda tabiiy: chap va o‘ng chegaradan boshlab belgilarni taqqoslaymiz. Bu usul aniq, lekin barcha harflar bir xil bo‘lsa har bir so‘rov deyarli butun matnni ko‘rib chiqadi. Ikki yuz ming so‘rov ham uzun bo‘lsa, vaqt chegarasidan chiqamiz. Manacher algoritmi statik matnda juda qulay edi, ammo bitta harf o‘zgarganda uning ko‘plab radiuslari birdan o‘zgarishi mumkin. Demak, har bir o‘zgarishdan keyin butun tayyorgarlikni qaytarish o‘rniga mahalliy ma’lumotni tuzatish kerak.

Buni kutubxonadagi daftarlar misolida tushunaylik. Har bir daftar ketma-ket sahifalarni ifodalaydi, daftar ustida esa shu sahifalarning qisqa nazorat kodi yozilgan. Ikki qo‘shni daftar birlashtirilganda ularning nazorat kodlaridan yangi kod olinadi. Sahifa o‘zgarsa, faqat shu sahifani o‘z ichiga olgan katta daftarlarning kodini qayta hisoblaymiz. Segment daraxti (segment tree) aynan shunday ierarxiya yaratadi. Hash esa uzun satrni bitta yoki ikkita kichik son orqali ifodalaydi. Bu son satrning o‘zi emas; u tezkor ehtimoliy taqqoslash vositasi.

## Matematik ta’riflar

Satrni s, uzunligini n deb belgilaymiz. Indekslar noldan boshlanadi. Yarim ochiq interval [l,r) chap chegarani oladi, o‘ng chegarani olmaydi. Uzunligi r−l ga teng. Har bir kichik lotin harfini birdan yigirma oltigacha musbat songa aylantiramiz. Asos B, modul M tanlanadi. Oldinga hash quyidagi polinom qiymatidir: H(x) = Σ c[i] B^(|x|−1−i) mod M. Teskari hash R(x) = H(reverse(x)). Bo‘sh satrning ikkala hashi nol, uzunligi nol. Hashning darajalari oldindan hisoblanadi: P[0]=1, P[i+1]=P[i]B mod M. Darajalarni har bir so‘rov davomida yangidan hisoblashga hojat yo‘q.

Tugun uchun uch turdagi ma’lumot kerak: uzunlik, oldinga hash va teskari hash. Ikki modulli variantda ikkita oldinga va ikkita teskari hash saqlanadi. Birinchi modul 1000000007, ikkinchi modul 1000000009, asos 911382323. Bu qiymatlar dasturdagi tanlov bo‘lib, boshqa mos qiymatlar ham ishlatilishi mumkin. Modullar har bir ko‘paytirishdan keyin alohida qo‘llanadi. Ikki hash tengligi xato musbat javob ehtimolini kamaytirish uchun xizmat qiladi, lekin qat’iy deterministik kafolat emas. Ayniqsa asos doimiy va raqib tomonidan ma’lum bo‘lsa, tasodifiy kolliziya haqidagi sodda ehtimol hisoblari avtomatik ravishda tatbiq etilmaydi.

## Birlashtirish formulasi va daraxt qurilishi

Chap bo‘lak x, o‘ng bo‘lak y bo‘lsin. Ularning ketma-ket yozilishi xy. Oldinga hash uchun H(xy)=H(x)P[|y|]+H(y) mod M. Sababi x ning har bir darajasi y uzunligiga ortadi. Teskari yo‘nalishda esa reverse(xy)=reverse(y)reverse(x), shuning uchun R(xy)=R(y)P[|x|]+R(x) mod M. Uzunliklar qo‘shiladi. Ushbu uch formula har bir modul uchun mustaqil bajariladi. Birlashtirish (merge) amalini chapdan o‘ngga bajarish juda muhim; bu amal kommutativ emas. Masalan, ab va ba satrlarining polinomlari odatda teng emas.

Daraxtning barglari haqiqiy belgilarni ifodalaydi. Iterativ variantda size ni n dan kichik bo‘lmagan eng yaqin ikkilik daraja qilib olamiz. Barglar size indeksidan boshlanadi. Ortiqcha barglar bo‘sh satrni bildiradi, ularning uzunligi bir emas, nol. Ichki tugunlar oxiridan ildizga qarab quriladi. Har bir tugunning ikki farzandi allaqachon hisoblangan bo‘ladi. Ildiz butun satrni ifodalaydi. Yangilashda size+i bargiga yangi kod yozib, ota tugunlarga qarab har safar ikki farzandni birlashtiramiz. Boshqa tugunlar o‘zgarmaydi, chunki ularning oraliqlarida yangi belgi yo‘q.

Interval so‘rovi uchun ikki yig‘uvchi ishlatamiz: left va right. Dastlab ikkalasi bo‘sh. Chap chegara o‘ng farzandga to‘g‘ri kelsa, u tugunni left oxiriga biriktiramiz va chegarani suramiz. O‘ng chegara toq bo‘lsa uni avval kamaytiramiz, so‘ng topilgan tugunni right boshiga biriktiramiz. Keyin ikkala indeksni ikkiga bo‘lamiz. Uchrashganda left va right ni aynan shu tartibda birlashtirish javob beradi. O‘ngdan topilgan bo‘laklar teskari tartibda kelgani uchun right boshiga qo‘shiladi. Aks holda hash noto‘g‘ri matnni ifodalaydi.

```text
build:
    barglarni harf yoki bo‘sh tugun bilan to‘ldir
    ichki tugunlarni pastdan yuqoriga merge qil
update(i,c):
    bargni almashtir
    ildizgacha merge ni qayta bajar
query(l,r):
    left = right = empty
    l += size; r += size
    while l < r:
        if l toq: left = merge(left, tree[l]); l++
        if r toq: r--; right = merge(tree[r], right)
        l //= 2; r //= 2
    return merge(left,right)
```

## Birinchi qo‘lda misol: qurish va yangilash

Qo‘lda hisoblash uchun haqiqiy dasturdagi katta sonlarni emas, B=3, M=101 ni olamiz. a=1, b=2, c=3. Satr abca bo‘lsin. Jadvalda darajalar kichik, shuning uchun har bir ko‘paytirish sababini kuzatish oson. Birinchi ikki barg ab oldinga besh, teskari yetti bo‘ladi. Keyingi ca oldinga o‘n, teskari olti. Ildiz oldinga ellik besh, teskari oltmish bir. Ikkala qiymat teng emas, demak satr palindrom emas. Bu misolda modul natijalarni o‘zgartirmaydi, lekin kattaroq qiymatlarda albatta qisqartirish kerak.

| Amal | Bo‘lak | Uzunlik | H | R |
|---|---|---:|---:|---:|
| Barglar | a,b,c,a | 1 tadan | 1,2,3,1 | 1,2,3,1 |
| Merge | ab | 2 | 5 | 7 |
| Merge | ca | 2 | 10 | 6 |
| Ildiz | abca | 4 | 55 | 61 |
| 2-indeksni b qilish | ba | 2 | 7 | 5 |
| Yangi ildiz | abba | 4 | 52 | 52 |

Yangilashdan so‘ng chap ab tuguni o‘zgarishsiz qoldi. Faqat o‘ng ba va ildiz qayta hisoblandi. Endi oldinga va teskari polinom teng. Belgilarni qo‘lda tekshirsak ham abba palindrom ekanini ko‘ramiz. So‘rov [1,3) bb ni oladi, bu ham palindrom. [4,4) bo‘sh interval, ikkala hash nol va javob ha. Musobaqa sharti bo‘sh intervalga ruxsat bermasa, uni kiritishdan oldin rad qilish kerak.

## Ikkinchi qo‘lda misol: tartibni saqlash

Satr abcdefgh bo‘lsin, size sakkiz. [1,7) so‘rovida segmentlarni tanlashni kuzatamiz. Dastlab fizik indekslar to‘qqiz va o‘n besh. Toq chap chegara b bargini beradi; o‘ng chegara kamaytirilganda g bargi olinadi. Keyingi qatlamda cd va ef tugunlari tanlanadi. Agar ef ni g dan keyin qo‘shsak, oyna bc d g e f shakliga buziladi. To‘g‘ri tartib ef ning oldinda turishidir. Buni sonli hash natijasi tasodifan to‘g‘ri chiqishini kutmasdan, bo‘lak matnlarini yozib isbotlash mumkin.

| Qadam | l,r | Chap tanlov | O‘ng tanlov | left | right |
|---|---|---|---|---|---|
| Boshlanish | 9,15 | — | — | ε | ε |
| Barglar | 10,14 | b | g | b | g |
| Ota qatlam | 5,7 | cd | ef | bcd | efg |
| Tugash | 3,3 | — | — | bcd | efg |
| Birlashtirish | — | — | — | bcdefg | — |

## To‘g‘rilik isboti

<details><summary>Assotsiativlik, yangilash va so‘rov invariantlari</summary>

Polinom ta’rifidan H(xy) formulasi kelib chiqadi, chunki x harflarining darajalariga y uzunligi qo‘shiladi. Uchta bo‘lakni olsak, H((xy)z) = H(x)P[|y|+|z|]+H(y)P[|z|]+H(z). H(x(yz)) ham aynan shu ifodadir. Teskari hash uchun x va z o‘rni almashadi, natija yana bir xil. Uzunlik qo‘shish assotsiativ. Shunday qilib tugunlar va merge amali monoid (monoid) hosil qiladi: bo‘sh tugun neytral, amal assotsiativ. Bu natija daraxtning turli shakllarda bo‘laklarni guruhlashiga ruxsat beradi. Kommutativlik kerak emas va mavjud ham emas.

Qurilish to‘g‘riligi barglar bo‘yicha induksiya bilan olinadi. Barg haqiqiy bitta belgi yoki bo‘sh satrni ifodalaydi. Farzandlar to‘g‘ri bo‘lsa, merge ularning tartibli birikmasini to‘g‘ri ifodalaydi. Yangilashdan keyin o‘zgarmagan tugunlarning matni o‘zgarmaydi. O‘zgargan bargdan ildizgacha induksiya qayta tiklanadi. So‘rovda dastlab left va right bo‘sh, o‘rtada butun so‘ralgan interval mavjud. Har qadamda o‘rtaning eng chap segmenti left oxiriga yoki eng o‘ng segmenti right boshiga ko‘chadi. Ular bir-biriga kesishmaydi va hech bir belgi yo‘qolmaydi. Qolgan segmentlar butun ota tugunlarga yig‘iladi. O‘rta bo‘sh bo‘lganda left+right aynan asl interval. Demak hisoblangan hashlar to‘g‘ri. Agar satr palindrom bo‘lsa, teskari matn aynan shu satr bo‘ladi, hashlar albatta teng. Agar hashlar farqli bo‘lsa palindrom emasligi aniq. Teskari yo‘nalish faqat kolliziya bo‘lmasa haqiqiydir; bu cheklov isbotdan yashirilmaydi.

</details>

## Murakkablik va muqobil variantlar

Size odatda n dan ikki baravardan kichik. Daraxtdagi tugunlar soni size ning ikki baravari, demak qurish va xotira chiziqli. Darajalar massivi ham chiziqli. Bitta bargdan ildizga logaritmik qadam bor. So‘rov har qatlamda ko‘pi bilan ikkita tugunni tanlaydi, qatlamlar soni logaritmik. Ikki modul faqat doimiy koeffitsiyentni oshiradi. Har so‘rov yoki yangilash uchun O(log(n+1)), umumiy vaqt O(n+q log(n+1)). Kirish qatorlari va chiqish matnini saqlovchi dastur qo‘shimcha O(q) yoki kirish uzunligicha xotira olishini ham unutmaslik kerak.

Statik satrda Manacher aniq javob beradi va ko‘p so‘rovda yaxshiroq tanlov. Prefiks hash ham statik holatda har interval uchun doimiy vaqt ishlatadi, lekin bitta yangilash prefikslarning ko‘pini buzadi. Fenwick daraxti (Fenwick tree) yordamida vaznlangan belgilar yig‘indisini saqlab, modul inverslari orqali ikki yo‘nalish hashini normallashtirish mumkin. Bu ham logaritmik vaqt beradi, lekin daraja va invers indekslari murakkabroq. Segment daraxti uzunlikni o‘zida saqlagani uchun birlashtirish tabiiy. Agar so‘rov ikki alohida oraliqning tengligini so‘rasa, avval uzunliklar tengligini tekshirib keyin oldinga hashlarni taqqoslaymiz. Agar LCP kerak bo‘lsa, tenglik predikati bilan ikkilik qidiruv qo‘shiladi va logaritmik so‘rov yana bir logaritmik omil oladi. Matnning uzunligi o‘zgaradigan qo‘shish yoki o‘chirish uchun oddiy indeksli daraxt yetarli emas; implicit treap kabi bo‘linib birlashadigan tuzilma kerak.

## Tuzoqlar

- Ortiqcha barglarni uzunligi bir deb olish polinom darajasini siljitadi. Neytral tugun uzunligi nol bo‘lishi shart.
- O‘ng yig‘uvchiga oxiridan qo‘shish kommutativ bo‘lmagan amalni buzadi. Turli harfli notekis intervallar bilan test qiling.
- Java da ikki int qiymatini ko‘paytirib keyin long ga o‘tkazish kech. Operandlardan biri oldindan long bo‘lishi kerak; tanlangan modullar bilan ikki long ko‘paytmasi sig‘adi.
- Hash tengligini matematik satr tengligi deb e’lon qilish xato. Kichik modullarda kolliziya ataylab topilishi mumkin; katta ikkita modul ham mutlaq kafolat bermaydi.
- Bir asosli yopiq so‘rovni yarim ochiq indeksga aylantirishda faqat chap chegaradan bir ayiriladi. Yangilash indeksini ham alohida moslashtiring.

## Olimpiada patternlari va mashq

Bitta harfni almashtirish va oraliq palindromligini so‘rash belgilar tartibiga bog‘liq birlashtiriladigan invariantni bildiradi. Bunda oddiy chastota massivi yordam bermaydi: ab va ba bir xil chastotaga ega, ammo tartibi boshqa. Dinamik substring equality masalasi ham ayni tugunni qayta ishlatishi mumkin. Agar savollar oldindan ma’lum bo‘lsa ham yangilashlar ketma-ketlikni o‘zgartirishi sabab oddiy Mo tartibi ishlamaydi. Agar masala hash kolliziyasidan mutlaqo xoli javob talab qilsa, cheklovlar va alternativ aniq strukturalarni tahlil qilish kerak.

Laboratoriyada dastlab abca satri uchun butun intervalni tekshiring, keyin c ni b ga almashtiring. Qaysi tugunlar o‘zgarishini oldindan ayting. Keyin abcdefgh bilan [1,7) so‘rovini yozib, yig‘uvchilarning tartibini tekshiring. Ikkita bir xil so‘rov orasida hech qanday yangilash bo‘lmasa, natija ham aynan takrorlanishi kerak. Kichik tasodifiy satrlarda bevosita teskari satr bilan taqqoslash etalon bo‘la oladi. Dasturdagi katta modul uchun tekshiruvda noldan uzunlikgacha barcha chegaralarni sinab chiqing. Maxsus test sifatida bir belgili satr, bo‘sh interval, barcha harflari bir xil satr, ikki chekkani almashtirish va ikki daraja orasidagi uzunliklarni tanlang. Bir xil harf bilan qayta yangilash javobni o‘zgartirmasligi ham muhim invariant. Ikki modulli kodni o‘rgangach, qism satrlar tengligini tekshirish uchun yangi so‘rov turi qo‘shib ko‘ring; daraxtning asosiy tuzilishi o‘zgarmasligi kerak.


**QA kontrmisoli (v1.0).** `botghvyemeffiypjxjeicrjz` palindrom emas, lekin B = 911382323 va M = 1000000007 uchun oldinga va teskari hash 289731446 ga teng. Eski bir modulli segment daraxti bu so‘rovga YES qaytardi; ikki modulli Java va Python dasturlari NO qaytardi. Eski dastur ta’limiy variant sifatida saqlangan. Dasturdan foydalanishda ikki modulni tanlash ma’qul, lekin raqib kirishni tanlay olsa mutlaq aniqlikni kafolatlamang.
