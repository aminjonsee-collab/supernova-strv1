# Qavslar ketma-ketligi: balans, stek va sanash

## Dars maqsadi va intuitiv g‘oya

Idishlarni bir-birining ichiga joylaganingizni tasavvur qiling. Oxirgi qo‘yilgan idishni birinchi olib chiqishingiz kerak, aks holda ichki idishlar to‘sqinlik qiladi. Qavslar ketma-ketligida ham eng oxirgi ochilgan, hali yopilmagan qavs birinchi yopilishi kerak. Bu stek (stack) deb ataladigan ma'lumotlar tuzilmasining LIFO (last in, first out) qoidasiga mos keladi. Qavslar masalalari satrlar, stek, greedy, kombinatorika va dinamik dasturlash o‘rtasidagi ajoyib bog‘lanishdir.

`(()())` to‘g‘ri, `())(` noto‘g‘ri ketma-ketlik. Ikkalasida ham ochuvchi va yopuvchi qavslar soni teng bo‘lishi mumkin, lekin faqat umumiy sonni solishtirish yetarli emas. Har yopuvchi qavsga undan oldin mos ochuvchi qavs topilishi kerak. Agar qavs turlari ko‘p bo‘lsa, tartib yanada muhim: `([)]` da har bir turdan ochuvchi va yopuvchi soni teng, ammo qavslar kesishib ketgan. Darsda bir turdagi balans tekshiruvi, ko‘p turdagi stek algoritmi, Catalan sonlari va to‘g‘ri ketma-ketliklarni sanash usullarini o‘rganamiz.

## Qat'iy ta'riflar

To‘g‘ri qavslar ketma-ketligi (regular bracket sequence) rekursiv aniqlanadi: bo‘sh satr to‘g‘ri; agar A to‘g‘ri bo‘lsa, `(A)` ham to‘g‘ri; agar A va B to‘g‘ri bo‘lsa, AB ham to‘g‘ri. Ko‘p turli qavslarda `[A]` va `{A}` ham ruxsat etiladi. Bu ta'rif ichma-ich joylashish va ketma-ket birlashtirishni birgalikda ifodalaydi. Har to‘g‘ri satrda qavslar soni juft bo‘ladi, ammo juft uzunlikning o‘zi yetarli shart emas.

Balans (balance) — prefiksdagi ochuvchi qavslar sonidan yopuvchi qavslar soni ayirilgan qiymat. Faqat oddiy yumaloq qavslar uchun satr to‘g‘ri bo‘lishi bilan quyidagi ikki shart ekvivalent: har bir prefiks balansi manfiy emas, butun satr balansi nol. Ochuvchi qavs balansni birga oshiradi, yopuvchi qavs birga kamaytiradi. Manfiy balans ko‘rilsa, oldinda unga mos ochuvchi yo‘q degani.

Stek — oxirgi qo‘shilgan elementni birinchi olib tashlaydigan tuzilma. Push element qo‘shadi, pop oxirgi elementni olib tashlaydi, peek oxirgi elementni olib tashlamay ko‘rsatadi. Python list oxiridan append va pop ishlatish mumkin. Java ArrayDeque<Character> push, pop va peek usullariga ega. Bo‘sh stekdan pop chaqirish xato, shuning uchun yopuvchi qavs kelganda avval bo‘shlikni tekshiramiz.

Qavslar chuqurligi (nesting depth) — bir vaqtning o‘zida nechta ochilgan, hali yopilmagan qavs borligi. Bir turda bu maksimal balansga, ko‘p turda maksimal stek uzunligiga teng. Uzunligi 2n bo‘lgan to‘g‘ri qavslar satri n juft qavsga ega; n ni satr uzunligi bilan adashtirmang. Sanash masalalarida odatda aynan juftlar soni beriladi.

## Misol 1: stek bilan tekshirish

`([{}])` satrida barcha qavs turlari ishtirok etadi. Stekni chapdan o‘ngga yozamiz, eng o‘ng element tepa hisoblanadi. Har ochuvchi qavs stekka kiradi, yopuvchi qavs esa aynan mos ochuvchi qavsni chiqarishi kerak.

| i | Belgi | Amal | Stek (pastdan tepaga) |
|---:|---|---|---|
| 0 | ( | push | ( |
| 1 | [ | push | ( [ |
| 2 | { | push | ( [ { |
| 3 | } | { ni pop | ( [ |
| 4 | ] | [ ni pop | ( |
| 5 | ) | ( ni pop | bo‘sh |

Natija YES. Maksimal chuqurlik 3. Endi `([)]` ni tekshiramiz: dastlab `( [` stekka kiradi. Keyingi `)` uchun tepa `[` bo‘lib turibdi; u `(` emas. Darhol NO qaytaramiz. Stekning ichida pastroqda mos `(` mavjudligi yordam bermaydi, chunki undan oldin `[` yopilishi kerak. Yopuvchi qavsni o‘qiganda stek bo‘sh bo‘lsa ham darhol NO. Satr tugagach stek bo‘sh bo‘lmasa, ayrim ochuvchilar yopilmagan.

## Misol 2: ikki va uch juft qavsni sanash

Bitta juft uchun faqat `()` mavjud. Ikki juft uchun `(())` va `()()` mavjud. Uch juft uchun beshta satr bor: `((()))`, `(()())`, `(())()`, `()(())`, `()()()`. Bularni hosil qilishda birinchi ochuvchi qavsning qayerda yopilishini ko‘rib chiqish mumkin. Birinchi juft ichida i ta to‘liq juft, undan keyin n−1−i ta juft bo‘ladi.

| n | Birinchi juft ichidagi i | Ichki variantlar × qolgan variantlar | Jami C[n] |
|---:|---|---|---:|
| 0 | — | bo‘sh satr | 1 |
| 1 | 0 | 1×1 | 1 |
| 2 | 0, 1 | 1×1 + 1×1 | 2 |
| 3 | 0, 1, 2 | 1×2 + 1×1 + 2×1 | 5 |
| 4 | 0, 1, 2, 3 | 1×5 + 1×2 + 2×1 + 5×1 | 14 |

Bu ketma-ketlik Catalan sonlari deb ataladi. C[0]=1 bo‘lishining sababi bo‘sh satr ham bitta to‘g‘ri variant. Agar C[0]=0 deb qo‘ysak, formuladagi barcha boshlang‘ich ko‘paytmalar nol bo‘lib qoladi. Sanash algoritmida mod 10^9+7 ishlatamiz, chunki Catalan sonlari juda tez o‘sadi. n kichik bo‘lganda haqiqiy sonni chiqarish mumkin, katta n uchun masala talabiga mos modul kerak.

## Algoritmlar va psevdokod

Ko‘p turli qavslarni tekshirish algoritmi quyidagicha. Ochuvchi qavsni stekka qo‘shamiz; yopuvchi qavs uchun moslik tekshiriladi. Darsdagi kirish alifbosi faqat oltita qavs belgisidan iborat.

```text
stack ← bo‘sh
har c ∈ s uchun:
    agar c ochuvchi bo‘lsa: push(c)
    aks holda:
        agar stack bo‘sh: NO
        agar top(c) ga mos ochuvchi emas: NO
        pop()
agar stack bo‘sh: YES
aks holda: NO
```

Catalan dinamik dasturlash (dynamic programming, DP) dasturi C[0]=1 dan boshlanadi. C[t] ni hisoblashda undan kichik barcha qiymatlar tayyor bo‘ladi. Har i uchun ichki va tashqi qismlarning mustaqil variantlarini ko‘paytiramiz.

```text
C[0] ← 1
har t = 1..n uchun:
    C[t] ← 0
    har i = 0..t−1 uchun:
        C[t] ← (C[t] + C[i] * C[t−1−i]) mod M
C[n] ni chiqar
```

Masala n juft uchun sonni so‘rasa, jadval n+1 elementli bo‘ladi. Faqat bir turdagi qavslar sanaladi. Qavslar turlari k bo‘lsa, har bir shakldagi n juftning har biri mustaqil k xil tur olishi mumkin, shuning uchun umumiy variantlar soni C[n]·k^n bo‘ladi, agar shart boshqa cheklov bermasa.

## To‘g‘rilik isboti

<details><summary>Stek invariantining va Catalan formulasining isboti</summary>

Stek invariantimiz: hozirgacha o‘qilgan prefiksda hali yopilmagan ochuvchi qavslar asl tartibida stekda saqlanadi. Bo‘sh prefiksda stek bo‘sh. Ochuvchi qavs kelganda yangi yopilmagan qavs oxiriga qo‘shiladi, invariant saqlanadi. Yopuvchi kelganda to‘g‘ri ketma-ketlikda eng oxirgi ochilgan qavsga mos kelishi zarur. Stek bo‘sh yoki tepa mos bo‘lmasa, shu prefiksni hech qanday keyingi belgilar to‘g‘rilay olmaydi. Mos bo‘lsa, ushbu juft yopiladi va tepa olib tashlanadi. Invariant yana saqlanadi. Yakunda stek bo‘sh bo‘lsa barcha ochuvchilar mos ravishda yopilgan. Har juft ichma-ich yoki alohida joylashgan; kesishuv yo‘q. Bu rekursiv ta'rifga mos to‘g‘ri satr. Stekda element qolsa, satr to‘liq emas. Demak tekshiruv zarur va yetarli.

Catalan formulasi uchun n>0 bo‘lgan har to‘g‘ri satr `(` bilan boshlanadi. Uning mos yopuvchisi yagona: balans birinchi marta nolga qaytgan joy. Shu juft ichida A to‘g‘ri ketma-ketlik, undan keyin B to‘g‘ri ketma-ketlik bor. Agar A da i juft bo‘lsa, B da n−1−i juft. A va B mustaqil tanlanishi mumkin, shuning uchun ushbu i uchun C[i]·C[n−1−i] variant. Turli i lar birinchi juftning turli yopilish joyiga ega va bir-birini takrorlamaydi.

Aksincha har bir to‘g‘ri A va B juftidan `(A)B` shaklida to‘g‘ri satr hosil bo‘ladi. Demak bu akslantirish bir qiymatli va barcha variantlarni qamrab oladi. Barcha i lar bo‘yicha yig‘indi Catalan rekurrent formulasini beradi. C[0]=1 boshlang‘ich holati bilan induksiya orqali barcha C[t] to‘g‘ri hisoblanadi. Modul ostida qo‘shish va ko‘paytirish haqiqiy natijaning qoldig‘ini saqlaydi.

</details>

## Murakkablik tahlili

Tekshiruvchi algoritm har belgini bir marta o‘qiydi. Har ochuvchi bir marta push qilinadi, ko‘pi bilan bir marta pop qilinadi. Umumiy vaqt O(n), eng yomon holatda O(n) yordamchi xotira: masalan, satrning birinchi yarmi ochuvchi qavslardan iborat bo‘lsa. Bir turdagi qavslar tekshiruvida stek o‘rniga bitta balans yetarli, yordamchi xotira O(1). Ko‘p turli qavslarda faqat balans soni turlar tartibini saqlamaydi.

Catalan DP da t uchun t ta ko‘paytma hisoblanadi. Jami 1+2+...+n = n(n+1)/2, vaqt O(n²), xotira O(n). n=2000 uchun taxminan ikki million iteratsiya, n=200000 uchun yigirma milliard iteratsiya: ikkinchi holatda DP mos emas. Catalan sonining yopiq formulasi C[n] = binom(2n,n)/(n+1). Tub modul M va 2n<M bo‘lsa, factorial hamda teskari elementlar yordamida O(n) tayyorgarlik bilan hisoblash mumkin. n+1 modulga bo‘linadigan holatda oddiy teskari element mavjud emas; boshqa usul kerak. Java da modul ostidagi ikki qiymat ko‘paytmasi long da hisoblanishi zarur; int overflow noto‘g‘ri natija beradi.

## Variantlar va kengaytmalar

Catalan formulasini boshqa usul bilan ham tushunish mumkin. n ta ochuvchi va n ta yopuvchi qavsdan iborat barcha satrlar soni binom(2n,n). Noto‘g‘ri satrlar birinchi marta balans −1 bo‘lgan prefiksga ega. Shu prefiksdagi ochuvchi va yopuvchilarni almashtirish orqali n+1 ochuvchi va n−1 yopuvchili satrga bir qiymatli akslantirish mumkin. Teskari yo‘l birinchi marta balans +1 bo‘lgan prefiksni almashtiradi. Demak noto‘g‘ri variantlar soni binom(2n,n+1), to‘g‘ri variantlar ayirmasi Catalan formulasini beradi. Bu akslantirish usuli (reflection principle) kombinatorika masalalarida foydali.

Qavs satrini ma'lum prefiks bilan davom ettirish so‘ralsa, joriy balans va qolgan joylar soni bilan DP tuzish mumkin. `dp[pos][bal]` — pos ta belgi qo‘yilganda bal balans bilan kelish soni. Ochuvchi qo‘shilganda bal+1, yopuvchi faqat bal>0 bo‘lsa bal−1. Yakuniy javob dp[2n][0]. Bu ikki o‘lchamli DP qo‘shimcha shartlar, maksimal chuqurlik yoki majburiy pozitsiyalar bo‘lsa qulay. Faqat oldingi qator kerak bo‘lganda xotirani ikki qatorga qisqartirish mumkin.

Eng uzun to‘g‘ri qavsli qism satr boshqa vazifa. Indekslar steki yordamida mos yopilishdan keyin oxirgi noto‘g‘ri pozitsiyaga nisbatan uzunlikni hisoblash mumkin. Dinamik qavs satrida interval to‘g‘riligini tekshirish uchun segment daraxtida jami balans va minimal prefiks balansini saqlash mumkin. Ikki interval birlashtirilganda sum = sumA+sumB, minPref = min(minA,sumA+minB). Bu formula satrlar va ma'lumotlar tuzilmalari moduliga tabiiy ko‘prik bo‘ladi.

## Tuzoqlar

- **Tuzoq 1:** Ochuvchi va yopuvchi qavslarning umumiy soni teng bo‘lishi yetmaydi. `)(` qarshi misol.
- **Tuzoq 2:** Ko‘p turdagi qavslar uchun alohida balanslar ham yetmaydi. `([)]` kesishib ketgan.
- **Tuzoq 3:** Bo‘sh stekdan pop qilmang; avval isEmpty yoki `not stack` tekshiruvi kerak.
- **Tuzoq 4:** Catalan DP da C[0]=1, nol emas. n juftlar soni, satr uzunligi 2n.
- **Tuzoq 5:** Modulli ko‘paytirishni Java int da hisoblab keyin long ga aylantirish kech; oldindan long ishlating.

## Olimpiada patternlari

- Qavs yoki teglarning mos yopilishini tekshirish: stek.
- Bir turdagi qavslar uchun chuqurlik yoki yaroqlilik: balans va minimal prefiks.
- Berilgan juftlar sonidan barcha to‘g‘ri ketma-ketliklar soni: Catalan yoki balans DP.
- Qavslar tez-tez o‘zgaradi va interval so‘rovlari bor: segment daraxti, jami va minimum prefiks.

## Mustaqil tahlil

`(()`, `())`, `()[]`, `({[]})`, `([)]` va bo‘sh satrni qo‘lda tekshiring. Har xato qaysi indeksda aniqlanganini yozing. Bo‘sh satr to‘g‘ri deb olinishi rekursiv ta'rif va Catalan boshlang‘ich holati bilan bir xil. O‘quv dasturida bo‘sh satr haqiqiy bo‘sh qator shaklida kiritiladi. Keyin n=5 uchun C[n] ni jadval bilan hisoblang: kutilgan qiymat 42. Kichik n uchun barcha 2^(2n) ta qavs satrini generatsiya qilib, balans orqali to‘g‘rilarini sanash mustaqil oracle bo‘la oladi. Bu usul katta n uchun yaroqsiz, ammo DP formulasi va chegara holatlarini tekshirish uchun juda yaxshi.

Oxirgi mashq: bitta qavs turidan foydalanilgan satrni chapdan o‘ngga ko‘rib, minimal va maksimal balansni saqlang. To‘g‘ri satrda minimum nol yoki undan katta, yakuniy balans nol. Maksimum chuqurlikni beradi. Ko‘p turli qavslarda nima uchun bu yetarli emasligini stek misoli bilan tushuntiring. Ushbu dars bilan asoslar modulini yakunlaymiz; keyingi modulda prefiks funksiyasi va KMP orqali satrlarni tez moslashtirishga o‘tamiz.

## Tekshirish va sanashni bir-biridan ajratish

Berilgan qavs satrining to‘g‘ri ekanini aniqlash bilan barcha mumkin bo‘lgan to‘g‘ri satrlarni sanash butunlay boshqa vazifalar. Birinchi holatda sizda bitta tayyor nomzod bor, ikkinchisida juda ko‘p nomzodni bilvosita hisoblash kerak. Shuning uchun tekshirish chiziqli vaqt olsa, sanash uchun kombinatorik formula yoki DP ishlatiladi. Agar n kichik bo‘lsa, barcha variantlarni rekursiv yaratish ham mumkin, ammo n o‘sganda variantlar soni juda tez ortadi. Variantlarni chiqarish so‘ralgan masalada chiqish hajmining o‘zi katta bo‘lishi mumkin; faqat sonni chiqarish esa ancha tez hisoblanadi. Masala aynan nimani so‘rayotganini aniqlamasdan bir usulni ikkinchisiga qo‘llamang. Bu farq palindromlar va qism satrlar haqidagi keyingi mavzularda ham uchraydi.
