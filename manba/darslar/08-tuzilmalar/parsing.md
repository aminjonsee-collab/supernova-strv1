# Rekursiv tushish bilan parsing

## Maqsad va intuitiv g‘oya

Arifmetik ifoda satr ko‘rinishida berilgan bo‘lsa, uning qiymatini qanday hisoblash mumkin? Masalan, 2+3*4 ifodasini chapdan o‘ngga ketma-ket hisoblasak yigirma chiqadi, ammo odatiy arifmetika bo‘yicha to‘g‘ri javob o‘n to‘rt. Chunki ko‘paytirish qo‘shishdan oldin bajariladi. Qavslar bu tartibni o‘zgartirishi mumkin. Manfiy sonlar, ko‘p xonali sonlar va bo‘sh joylar vazifani yana murakkablashtiradi. Ifodaning tuzilishini anglamasdan belgilarni bir xil darajadagi amallar deb qarash yetarli emas. Rekursiv tushish (recursive descent parsing) bu muammoni ifodaning grammatikasiga mos funksiyalar yordamida hal qiladi.

Masalani til o‘rganishga o‘xshatish mumkin. Gap so‘zlardan, so‘zlar harflardan tashkil topadi, lekin gapni faqat harflar ro‘yxati sifatida tushunib bo‘lmaydi. Arifmetik ifoda ham kichik grammatik bo‘laklarga ajraladi. Har bir bo‘lak uchun alohida vazifa belgilaymiz. Masalan, sonni o‘qiydigan funksiya faqat raqamlar bilan shug‘ullanadi, ko‘paytmalarni o‘qiydigan funksiya esa sonlar va qavsli ifodalar orasidagi ko‘paytirishlarni birlashtiradi. Eng tashqi funksiya qo‘shish va ayirishni bajaradi. Qavs ichida xuddi shu qoida boshidan ishlaydi. Shuning uchun rekursiya bu vazifada sun’iy emas, tabiiy tanlov hisoblanadi.

## Grammatika va tokenlar

Grammatika (grammar) yaroqli token ketma-ketliklarini aniqlovchi qoidalar to‘plami. Terminal belgi kirishda uchraydigan raqam, operator yoki qavs kabi element. Noterminal (nonterminal) esa boshqa qoidalarga yoyiladigan nom. Masalan Expr butun ifodani, Term ko‘paytmani, Atom eng kichik ifoda birligini ifodalaydi. Lexer yoki tokenizator belgilar oqimini tokenlarga ajratadi. Bizning kichik grammatikada son tokenini parserning o‘zida o‘qish yetarli, lekin katta tilda lexer odatda alohida bo‘ladi. Bo‘sh joy tokenlar orasida o‘tkazib yuboriladi, son ichida esa bo‘lishi mumkin emas. Shuning uchun 12 va 1 2 bir xil kirish emas.

Quyidagi EBNF yozuvida yulduzcha takrorlashni, vertikal chiziq muqobil qoidalarni bildiradi. Bu yozuvdagi yulduzcha grammatika metabelgisi bo‘lishi ham mumkin, tirnoq ichidagi yulduzcha esa kirishdagi ko‘paytirish operatoridir. Number kamida bitta ASCII raqamdan iborat. Atom son yoki qavs ichidagi Expr. Unary darajasida nolta yoki ko‘proq musbat va manfiy ishoralar, undan keyin atom keladi. Term bir yoki bir necha Unary bo‘lagini ko‘paytirish bilan bog‘laydi. Expr bir yoki bir necha Term ni qo‘shish yoki ayirish bilan bog‘laydi. Start qoidasida oxirgi token iste’mol qilingan bo‘lishi talab qilinadi.

```text
Start  := Expr EOF
Expr   := Term (('+' | '-') Term)*
Term   := Unary ('*' Unary)*
Unary  := ('+' | '-')* Atom
Atom   := Number | '(' Expr ')'
Number := Digit Digit*
Digit  := '0' | '1' | ... | '9'
```

Operatorlar ustuvorligi (precedence) qoidalar chuqurligida ifodalanadi. Expr ichida Term to‘liq hisoblanadi, shuning uchun ko‘paytirish tashqi qo‘shishdan oldin bajariladi. Unary Term dan ham chuqurroq, demak manfiy ishora o‘z operandiga avval qo‘llanadi. Qavs ichida Atom yana Expr ni chaqiradi; natijada qavsdagi barcha operatorlar bir butun operandga aylanadi. Assotsiativlik (associativity) bir xil ustuvorlikdagi amallar qanday guruhlanishini bildiradi. Ayirish chapga assotsiativ: 8−3−2 ifodasi (8−3)−2, natija uch. Agar rekursiv tarzda o‘ngdan hisoblasak 8−(3−2) natija yetti bo‘lar edi. Shu sabab Expr va Term ichida takrorlash sikli ishlatiladi. Unary ishoralarni esa paritet orqali birlashtirish mumkin: manfiy ishoralar soni toq bo‘lsa natija manfiy, aks holda musbat.

## Algoritm va kursor invarianti

Bitta umumiy kursor i keyingi o‘qilishi kerak bo‘lgan belgini ko‘rsatadi. peek funksiyasi bo‘sh joylarni o‘tkazib, keyingi belgini qaytaradi, lekin tokenning o‘zini iste’mol qilmaydi. Atom sonni o‘qiganda raqamlar tugaguncha kursorni siljitadi. Ko‘p xonali sonni qiymat = qiymat × 10 + yangi raqam formulasi bilan yig‘adi. Agar ochuvchi qavs uchrasa, kursor bir qadam siljiydi, Expr chaqiriladi va albatta yopuvchi qavs talab qilinadi. Boshqa belgi kelsa sintaksis xatosi qaytariladi. Term ko‘paytirish bor ekan navbatdagi Unary qiymatini olib oldingi qiymatga ko‘paytiradi. Expr esa qo‘shish yoki ayirish operatori bor ekan navbatdagi Term ni hisoblaydi.

```text
atom():
    agar '(' bo‘lsa: consume; v = expr(); expect(')'); return v
    kamida bitta raqamni o‘qi va qiymatini qaytar
unary():
    ishoralar paritetini hisobla
    return sign * atom()
term():
    v = unary()
    while peek() == '*': consume; v = v * unary()
    return v
expr():
    v = term()
    while peek() in {'+', '-'}:
        op = consume(); x = term(); v = apply(op,v,x)
    return v
start():
    v = expr(); expect(EOF); return v
```

Dastur hisobni modul 1000000007 bo‘yicha bajaradi. Qo‘shish, ayirish va ko‘paytirish modular arifmetikada mos keladi: operandlarni oldin qisqartirish yakuniy qoldiqni o‘zgartirmaydi. Ko‘p xonali son juda katta bo‘lsa ham, har raqam qo‘shilganda modul olish mumkin. Java da manfiy qoldiqni musbat oraliqqa keltirish uchun ayirish natijasiga modul qo‘shamiz, chunki ikkala operand normallashtirilgan. Python da musbat modul bilan qoldiq avtomatik ravishda manfiy bo‘lmaydi. Bo‘lish operatori ushbu grammatikaga kiritilmagan; oddiy butun bo‘lish va modular invers bir xil amal emas. Yangi operator qo‘shishda uning semantikasini oldindan aniqlash kerak.

## Birinchi qadamma-qadam misol

Ifoda 2+3*4. Dastlab Expr Term ni chaqiradi, Term Unary va Atom orqali ikkini o‘qiydi. Keyingi token qo‘shish bo‘lgani uchun Term shu yerda tugaydi. Expr qo‘shishni iste’mol qiladi va ikkinchi Term ni chaqiradi. Ikkinchi Term avval uchni o‘qiydi, keyin ko‘paytirish operatorini ko‘rib to‘rtni o‘qiydi. Term natijasi o‘n ikki bo‘ladi. Expr ikki va o‘n ikkini qo‘shadi. EOF tekshiruvi ortiqcha token yo‘qligini tasdiqlaydi.

| Funksiya | Iste’mol qilingan | Keyingi token | Qiymat |
|---|---|---|---:|
| Atom | 2 | + | 2 |
| Term | 2 | + | 2 |
| Expr | + | 3 | 2 |
| Atom | 3 | * | 3 |
| Atom | 4 | EOF | 4 |
| Term | 3*4 | EOF | 12 |
| Expr | 2+3*4 | EOF | 14 |

Bu jadvalda Term nega qo‘shishni o‘qimasligi aniq ko‘rinadi. Har bir funksiya faqat o‘z grammatikasiga tegishli tokenlarni iste’mol qiladi. Agar Term ham qo‘shishni iste’mol qilsa, operatorlar ustuvorligi yo‘qoladi. Shuningdek, funksiya qaytganidan keyin kursorni orqaga surish kerak emas: barcha o‘qilgan tokenlar o‘z vazifasini bajargan.

## Ikkinchi qadamma-qadam misol

Ifoda 12 - -3 * (2+4). Birinchi Term o‘n ikkini o‘qiydi. Expr birinchi minusni ikkita operand orasidagi ayirish deb biladi. Ikkinchi minus esa yangi Term ichidagi Unary qoidaga tegishli bo‘lib, uchni manfiy qiladi. Qavs ichidagi Expr olti qiymatini qaytaradi. Ko‘paytirish natijasi manfiy o‘n sakkiz. Tashqi ayirish esa o‘n ikkidan manfiy o‘n sakkizni ayiradi. Natija o‘ttiz. Jadval oddiy butun qiymatlarni ko‘rsatadi, dastur esa har bosqichda modular ekvivalentni saqlaydi.

| Bosqich | O‘qilgan bo‘lak | Grammatik daraja | Qiymat |
|---|---|---|---:|
| 1 | 12 | Number | 12 |
| 2 | - | Expr operatori | 12 |
| 3 | -3 | Unary | −3 |
| 4 | 2+4 | Qavs ichidagi Expr | 6 |
| 5 | -3*(2+4) | Term | −18 |
| 6 | 12-(-18) | Expr | 30 |

## To‘g‘rilik isboti

<details><summary>Grammatik induksiya va kursorning to‘g‘riligi</summary>

Har funksiya uchun ikki xossani isbotlaymiz: u tegishli grammatik bo‘lakni aynan iste’mol qiladi va uning matematik qiymatini qaytaradi. Atom sonni o‘qishda ketma-ket raqamlarni iste’mol qiladi. Har yangi raqamda o‘nlik yozuv formulasini ishlatgani uchun induksiya orqali son qiymati to‘g‘ri. Qavsli atomda ichki Expr to‘g‘ri ishlaydi degan induktiv farazdan foydalanamiz, chunki ichki ifoda tashqi ifodadan qisqaroq. Yopuvchi qavs talab qilinishi grammatikaga mos. Unary barcha ketma-ket ishoralarni o‘qib, ularning kompozitsiyasini paritet yordamida hisoblaydi. Term boshlang‘ich Unary qiymatini oladi; har takrorlashda to‘liq keyingi Unary ni ko‘paytiradi. Sikl invarianti: v hozirgacha iste’mol qilingan barcha ko‘paytuvchilar ko‘paytmasi. Keyingi token ko‘paytirish bo‘lmasa, Term qoidasining davom etishi mumkin emas. Expr uchun xuddi shu induksiya qo‘llanadi, lekin chapdan guruhlangan qo‘shish va ayirish qiymati saqlanadi. Bu operatorlarning ustuvorligi va chap assotsiativligini kafolatlaydi.

Sintaksis xatosi ham muhim. Agar atom kerak joyda raqam yoki qavs bo‘lmasa, grammatika davom etmaydi. Agar yopuvchi qavs yo‘q bo‘lsa, qavsli atom yakunlanmaydi. Agar tashqi Expr tugaganda ortiqcha token qolsa, Start qoidasi bajarilmagan bo‘ladi. Har qanday grammatik jihatdan to‘g‘ri va belgilangan chuqurlikdagi ifoda qoidalarga mos ravishda iste’mol qilinadi; yaroqsiz ifoda esa shu tekshiruvlardan birida rad etiladi. Parserning qaytish qiymati modul bo‘yicha matematik qiymatga teng, chunki barcha arifmetik amallar qoldiqlar halqasida mos. Shu bilan natija va sintaksis birgalikda isbotlanadi.

</details>

## Murakkablik va kengaytmalar

Kursor faqat oldinga harakat qiladi. Har raqam, operator va qavs ko‘pi bilan bir marta iste’mol qilinadi, peek tomonidan esa doimiy miqdorda qayta ko‘riladi. Bo‘sh joylar ham bir marta o‘tkaziladi. Shuning uchun vaqt O(n). Rekursiya chuqurligi qavslar sonining maksimal ichma-ich darajasiga bog‘liq, h deb belgilansa ishchi stek O(h+1). Binary operatorlar siklda o‘qilgani uchun juda uzun qo‘shish zanjiri stekni chuqurlashtirmaydi. Unary zanjiri ham sikl orqali hisoblanadi. Lekin minglab ichma-ich qavslar Python yoki Java stek chegarasiga yetishi mumkin. Kengaytirilgan dastur qavs chuqurligini yuz bilan cheklaydi; bundan chuqur kirish ERROR qaytaradi. Bu matematik grammatikaning emas, dastur resurs cheklovining bir qismi.

Katta parserda abstrakt sintaksis daraxti (abstract syntax tree) qurish mumkin. Bunda har operator tugun, son esa barg bo‘ladi. Keyin daraxtni alohida yurib hisoblash, soddalashtirish yoki postfiks ko‘rinishga aylantirish mumkin. Bunday usul odatda O(n) qo‘shimcha xotira talab qiladi. Rekursiyasiz muqobil Dijkstra shunting-yard algoritmi operator va operand steklaridan foydalanadi. Juda chuqur ifodalarda ushbu variant foydali. Darajaga ko‘tarish kabi o‘ng assotsiativ operatorni kiritishda alohida daraja va o‘ng operandni rekursiv o‘qish kerak. Masalan, daraja va unary orasidagi ustuvorlik turli tillarda farq qilishi mumkin; grammatika shu qarorni aniq ifodalashi lozim. Bizning parser faqat ko‘rsatilgan operatorlarni qabul qiladi, o‘zgaruvchilar, funksiyalar, kasrlar va to‘liq dasturlash tili sintaksisi yo‘q.

## Tuzoqlar

- Chap rekursiv Expr := Expr + Term grammatikasini bevosita funksiyaga aylantirish cheksiz rekursiya hosil qiladi. Takrorlash sikliga o‘tkazing.
- Faqat bir raqamni o‘qib qaytish ko‘p xonali sonlarni buzadi. Ketma-ket raqamlarni bitta token sifatida o‘qing.
- Barcha bo‘sh joylarni oldindan o‘chirib tashlash 1 2 ni 12 ga aylantirib yuboradi. Bo‘sh joyni tokenlar orasida o‘tkazing.
- EOF tekshiruvini unutish 2) yoki 3 4 kabi yaroqsiz kirishlarni qabul qilishga olib keladi.
- Modular ayirishning Java qoldig‘i manfiy bo‘lishi mumkin. Normallashtirish va long ko‘paytirishdan foydalaning.

## Olimpiada patternlari va mashq

Operatorlar ustuvorligi, ichma-ich qavslar, ifodaning qiymati yoki sintaksis tekshiruvi so‘ralganda grammatikani birinchi bo‘lib yozing. Faqat qavs balansi kerak bo‘lsa, oddiy stek yetadi, to‘liq parser ortiqcha. Matematik ifodani hisoblash uchun eval kabi tayyor funksiyadan foydalanish musobaqada xavfli: ruxsat etilgan grammatika boshqa bo‘lishi, modular arifmetika kerak bo‘lishi yoki kod bajarilishi mumkin. Darsdagi parser kirishni kod sifatida bajarmaydi, faqat belgilangan tokenlarni tahlil qiladi.

Laboratoriyada 8-3-2 va 8-(3-2) ifodalarini solishtiring. Ular operatorlar bir xil bo‘lishiga qaramay turli daraxt hosil qiladi. Keyin 2*-3, --5, (12+4)*3 misollarida Unary qoidaning ishlashini kuzating. Noto‘g‘ri kirish sifatida 1 2, (), 2+, (3, 4**5 va 9) ni sinang. Har birining qaysi grammatik bosqichda rad etilishini oldindan ayting. Tasodifiy testlarda avval matematik daraxtni yaratib, qiymatini mustaqil hisoblab, keyin undan qavsli satr yasash foydali. Shu tariqa parser natijasi etalon bilan solishtiriladi va operatorlar tartibi ham tekshiriladi. O‘zingiz yangi daraja qo‘shmoqchi bo‘lsangiz, avval grammatikani, keyin to‘g‘rilik invariantini va oxirida kodni yozing; bu tartib murakkab sintaksis xatolarini kamaytiradi.

## Qo‘shimcha tahlil: bitta token bilan qaror qilish

Bizning grammatikada Atom uchun son va qavs muqobillarining birinchi belgilari kesishmaydi. Shuning uchun keyingi bitta tokenni ko‘rib qaysi qoidaga kirishni aniqlash mumkin. Bu qaror uchun kelajakdagi butun satrni tekshirish yoki kursorni orqaga qaytarish talab etilmaydi. Masalan, ochuvchi qavs kelganida raqam o‘qish funksiyasini sinab, keyin xatodan qaytish kerak emas. Term tugaganida keyingi belgi yopuvchi qavs yoki qo‘shish bo‘lishi mumkin; uni yuqoridagi funksiya o‘z qoidasiga muvofiq ishlatadi. Shu tarzda har qatlam o‘z vazifasini bajaradi, boshqa qatlamning javobgarligiga aralashmaydi.

Xato joyini aniq ko‘rsatish uchun oddiy ERROR natijasi o‘rniga kursorning indeksi va kutilgan token haqida ma’lumot qaytarish mumkin. Masalan, ochilgan qavsdan keyin ifoda tugasa, xabar yopuvchi qavs kutilganini bildiradi. Bu o‘quv dasturi uchun foydali, chunki foydalanuvchi xatoning faqat mavjudligini emas, sababini ham ko‘radi. Musobaqada esa shart so‘ragan aniq format saqlanishi kerak. Agar kirish doimo to‘g‘ri deb kafolatlangan bo‘lsa ham chegaraviy tekshiruvlarni o‘rganish foydali: bir belgili son, boshida manfiy ishora, eng ichki qavs, oxiridagi bo‘sh joy va nol qiymat bir-biridan farqli yo‘llarni ishga tushiradi. Parserni testlashda har bir grammatik qoida kamida bir marta bajarilganiga ham e’tibor bering.
