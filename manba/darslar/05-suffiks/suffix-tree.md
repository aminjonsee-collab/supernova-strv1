# Suffiks daraxti va Ukkonen algoritmi

## Intuitiv g‘oya

Trie darsida bir nechta so‘zning umumiy prefikslari bitta yo‘l bo‘ylab saqlanganini ko‘rdik. Endi bitta uzun matnning barcha suffikslarini trie ga joylashtirsak, har qanday qism satr ildizdan boshlangan yo‘l bo‘ladi. Matn ichida namuna borligini belgilar bo‘yicha yurib tekshirish mumkin. Biroq oddiy suffiks trie eng yomon holatda kvadratik tugun talab qiladi, chunki har suffiksning uzunligi har xil va ko‘p yo‘llar shoxlanmaydi. Shoxlanmaydigan yo‘llarni birlashtirib, qirralarga bir belgi o‘rniga butun interval qo‘ysak, daraxt ancha ixcham bo‘ladi. Bu siqilgan trie g‘oyasi suffiks daraxti (suffix tree) deb ataladi.

Daraxtni shahar yo‘llari xaritasi sifatida tasavvur qiling. Faqat chorrahalar va manzillarni tugun sifatida saqlash yetarli; ikki chorraha orasidagi har bir metr uchun tugun kerak emas. Qirra ustida bir necha belgi bo‘lishi mumkin. Ularni alohida nusxalash ham shart emas, chunki hammasi asl matndan olingan. Har bir qirrani matndagi boshlanish va tugash indeksi orqali ifodalaymiz. Shunda uzoq qirra ham doimiy miqdorda xotira talab qiladi. Bu suffiks massivdan farqli ko‘rinish: massiv tartibni, daraxt esa umumiy prefikslarning iyerarxiyasini ifodalaydi.

## Qat’iy ta’riflar

Satr s oxiriga unda uchramaydigan yagona `$` belgisi qo‘shamiz va t=s+$ deb belgilaymiz. N=|t|. Sentinel sabab hech bir to‘liq suffiks boshqasining prefiksi bo‘lolmaydi. Shuning uchun har suffiks alohida bargda tugaydi. Suffiks daraxti — t ning barcha N ta suffiksi joylashgan trie ning siqilgan shakli. Ildizdan boshqa har bir ichki tugunda kamida ikki farzand mavjud. Har bir qirra `t[l:r+1]` ni ifodalaydi, bu darsdagi Ukkonen kodida qirra oxiri kiradi. Boshqa darslardagi yarim ochiq intervaldan bu farqni unutmang. Har tugundan chiquvchi qirralarning birinchi belgisi turlicha. Ildizdan tugungacha qirra yozuvlarini birlashtirsak, o‘sha tugunning yo‘l yorlig‘i hosil bo‘ladi.

Barglar soni N. Ichki tugunlar soni I bo‘lsa, barcha qirralar soni N+I−1. N≥2 bo‘lganda ildiz ham kamida ikki farzandga ega, demak qirralar soni kamida 2I. Bundan I≤N−1 va jami tugunlar soni ko‘pi bilan 2N−1. N=1 bo‘lsa faqat ildiz va sentinel bargi mavjud. Shuning uchun qat’iy alifbo uchun daraxt O(N) xotira talab qiladi. Bu isbot faqat tugun sonini beradi, qirralar yorlig‘ini nusxalab saqlasak xotira baribir kvadratik bo‘lishi mumkin; interval ko‘rinishi shart.

## Suffiks massiv va LCP orqali qurish

Avval oddiyroq offline usulni o‘rganamiz. Sentinel qo‘shilgan matnning SA va LCP massivlarini hisoblaymiz. Suffikslar leksikografik tartibda daraxtga qo‘shiladi. Yangi suffiks avvalgi suffiks bilan h belgigacha umumiy prefiksga ega. Oldingi bargdan ildizga tomon yurib yo‘l chuqurligi h bo‘lgan joyga yetamiz. Stekda ildizdan oxirgi barggacha tugunlar saqlanadi. Chuqurligi h dan katta tugunlarni chiqaramiz. Agar tepadagi chuqurlik h dan kichik bo‘lsa, eski yo‘lning qirrasi h nuqtada bo‘linadi, ichki tugun yaratiladi. Oldingi oxirgi farzand yangi tugunga ko‘chiriladi. Keyin yangi suffiks bargi h chuqurlikdagi tugunga ulanadi.

<details><summary>Offline stek algoritmining isboti</summary>

Saralangan suffikslarning prefiks guruhlari uzluksiz interval hosil qiladi. Yangi suffiks avval ko‘rilgan barcha suffikslar bilan eng katta umumiy prefiksni bevosita oldingi suffiks orqali oladi. Aks holda kattaroq umumiy prefiksli oldingi suffiks va yangi suffiks orasida oldingi qo‘shni ham shu prefiksni ulashishi kerak edi. Demak mavjud daraxtdagi eng uzun mos yo‘l uzunligi h. Stekdagi yo‘l aynan oldingi suffiksga tegishli bo‘lgani uchun h nuqtani shu yo‘ldan topish mumkin. h da tugun bo‘lmasa, qirra bo‘linishi eski yo‘l yorlig‘ini saqlaydi va faqat yangi shoxlanish yaratadi. Yangi bargning qolgan qismi boshqa qirra bilan birinchi belgida farqlanadi. Induksiya bo‘yicha eski suffikslar saqlanadi va yangi suffiks aniq qo‘shiladi. Har ichki tugun va barg stekka ko‘pi bilan bir marta qo‘shilib, bir marta chiqariladi; SA va LCP tayyor bo‘lsa qurish O(N). Arxivdagi eski dastur qirralar sonini hisoblash uchun chuqurlik va ota ma’lumotlarini yetarli saqlaydi.

</details>

## Birinchi misol: aba$

| r | suffiks | h | amal | jami qirra |
|---|---|---|---|---|
| 0 | $ | 0 | ildizga barg | 1 |
| 1 | a$ | 0 | ildizga barg | 2 |
| 2 | aba$ | 1 | a qirrasi bo‘linadi, yangi barg | 4 |
| 3 | ba$ | 0 | ildizga barg | 5 |

Yakuniy ildizdan `$`, `a`, `ba$` qirralari chiqadi. `a` tugunidan `$` va `ba$` qirralari chiqadi. To‘rtta barg, bitta ildizdan tashqari ichki tugun, beshta qirra mavjud. Qirra matni bir xil bo‘lsa ham turli ota tugunlardan chiqishi mumkin. `ba$` qirrasi ikki joyda mavjud, chunki ularning to‘liq yo‘l yorlig‘i har xil. Bu DAG emas, har bir ildizdan tashqari tugunda bitta ota bor. Suffiks havolalari alohida yordamchi aloqalar, daraxt qirralari soniga kiritilmaydi.

## Ukkonen: nega onlayn algoritm?

Offline usul avval butun satrni bilishi va SA qurishi kerak. Ukkonen algoritmi (Ukkonen's algorithm) esa belgilar chapdan o‘ngga kelganda har fazada joriy prefiksning implicit suffiks daraxtini yangilaydi. Implicit daraxtda ba’zi suffikslar qirra ichida tugashi mumkin. Oxirgi sentinel fazasida hammasi alohida bargga chiqadi. Har yangi belgi qo‘shilganda avvalgi barcha suffikslar uzayadi; har birini alohida yurib yangilash qimmat. Ukkonen uchta mexanizm yordamida bu ishni ixcham bajaradi: ochiq barg oxiri, suffiks havolasi va faol nuqta. Shu sabab haqiqiy onlayn algoritm qurilishi mumkin.

Ochiq barg (open leaf) ning qirra oxiri `pos`, ya’ni joriy faza indeksi bilan birga o‘sadi. Kodda `end=-1` belgisi ishlatiladi, qirra uzunligi `pos-start+1`. Eski barglarni aylanib yurish kerak emas. Ichki tugun qirralarining oxiri qat’iy. Faol nuqta (active point) uch qiymatdan iborat: active node v, active edge matn indeksi, active length qirra ichida nechta belgi o‘tilgani. Agar length nol bo‘lsa faol nuqta tugunning o‘zi. `rem` hali ochiq tarzda yakunlanmagan suffiks kengaytmalari sonini bildiradi. Har yangi fazada rem birga ortadi, haqiqiy barg yaratib bo‘lgach birga kamayadi.

Suffiks havolasi (suffix link) ichki tugun yorlig‘i `ax` bo‘lsa, `x` yorlig‘iga ega tugunga o‘tish imkonini beradi. Agar x bo‘sh bo‘lsa ildiz. Birinchi belgini tashlash orqali keyingi suffiksni boshidan yurmasdan topamiz. Bunday havolaning mavjud bo‘lishi ichki tugun kamida ikki xil keyingi belgi bilan davom etishidan kelib chiqadi: ax ikki xil davomga ega bo‘lsa, x ham o‘sha ikki davomga ega. Havola qurilish paytida yangi bo‘linishlar orasida ketma-ket bog‘lanadi. Qirra ichidan o‘tish uchun skip/count usuli qo‘llanadi: active length qirra uzunligidan kam bo‘lmasa, qirra uzunligini ayirib butun qirrani sakrab o‘tamiz. Belgilar mosligi oldingi fazalardan kafolatlangan.

## Uchta kengaytirish qoidasi

Birinchi qoida: suffiks ochiq bargda tugagan bo‘lsa, umumiy pos oshishi bilan u avtomatik kengayadi. Ikkinchi qoida: kerakli keyingi belgi mavjud bo‘lmasa, yangi barg yaratiladi. Agar faol nuqta qirra ichida bo‘lsa, qirra ikki intervalga ajratilib, yangi ichki tugunga eski davom va yangi barg ulanadi. Uchinchi qoida: keyingi belgi allaqachon mos bo‘lsa, faol uzunlik birga oshadi va faza to‘xtaydi. Qolgan qisqaroq suffikslarning kengaytmalari ham daraxt yo‘llari sifatida mavjud; ular uchun yangi tugun kerak emas. Rem keyingi fazaga olib o‘tiladi.

```text
har pos uchun:
    rem += 1; oldingi split = yo‘q
    while rem > 0:
        faol nuqtani skip/count bilan normallashtir
        agar kerakli qirra yo‘q: barg yarat
        aks holda keyingi belgi mos: length++; break
        aks holda: split qil va barg yarat
        oldingi split havolasini kerakli tugunga ulash
        rem -= 1
        agar ildizda va length>0: length--; edge=pos-rem+1
        aks holda tugun ildiz emas: suffix link bo‘yicha o‘t
```

## Ikkinchi misol: aaa$

| pos | belgi | rem boshlanishi | amal | rem yakuni |
|---|---|---|---|---|
| 0 | a | 1 | ildizda ochiq barg | 0 |
| 1 | a | 1 | mavjud a mos, qoida 3 | 1 |
| 2 | a | 2 | mavjud a mos, qoida 3 | 2 |
| 3 | $ | 3 | aa chuqurlikda split va $ barg | 2 |
| 3 | $ | 2 | a chuqurlikda split va $ barg | 1 |
| 3 | $ | 1 | ildizda $ barg | 0 |

Oxirgi fazada `aa` va `a` ichki tugunlari yaratiladi. `aa` ning suffix linki `a`, `a` niki ildiz. Daraxtda to‘rtta barg, ikkita ildizdan tashqari ichki tugun bor; jami olti qirra. Sentinel yangi belgi bo‘lgani sabab qoida 3 orqali fazani erta tugatish mumkin emas. Shu sabab barcha rem kengaytmalari tugaydi. Laboratoriya har bir fazada rem, faol tugun, qirra va uzunlikni chiqaradi; oxirida qirralarning interval yorliqlari ham ko‘rsatiladi.

<details><summary>Onlayn invariant va murakkablik asoslari</summary>

Faza boshlanishida avvalgi prefiksning har bir suffiksi daraxtda yo‘l sifatida mavjud. Ochiq barglarni umumiy oxir orqali uzaytiramiz. Qolgan rem suffikslar uchun faol nuqta tekshiriladigan eng uzun navbatdagi suffiksning oxirini ifodalaydi. Agar yangi belgi yo‘q bo‘lsa, barg yoki split orqali aynan kerakli yangi yo‘l paydo bo‘ladi, eski yo‘llar saqlanadi. Agar belgi mavjud bo‘lsa, joriy kengaytma allaqachon yo‘l; uning har bir suffiksi ham kengaytirilgan prefiksning qism satri, shu paytgacha saqlangan daraxtda mavjud. Ukkonen qoidasi bo‘yicha qisqaroq kengaytmalar ham mavjudligi sabab faza to‘xtashi to‘g‘ri. Keyingi fazada rem saqlanib qoladi. Split yaratilsa uning suffix linki keyingi qisqaroq kengaytmada hosil bo‘lgan ichki tugunga yoki mavjud aniq tugunga ulanadi. Ildiz holatidagi length kamayishi va edge siljishi birinchi belgini olib tashlashni ifodalaydi. Boshqa holda suffiks havolasi shu ishni bajaradi; skip/count faol nuqtani mos qirraga keltiradi. Sentinel tugagach har suffiks noyob bargda tugaydi, invariant aniq suffiks daraxtini beradi.

Qat’iy alifboda qirra topish O(1). Har muvaffaqiyatli qoida 2 yangi barg beradi, barglar soni N dan oshmaydi. Qoida 3 bir fazada ko‘pi bilan bir marta, jami N marta. Faol length faqat qoida 3 da birga ortadi, ildiz tuzatishi yoki skip/count uni kamaytiradi. Har skip kamida birga kamaytirgani sabab jami skiplar O(N). Har boshqa kengaytma rem ni kamaytiradi yoki fazani tugatadi. Suffiks havolalaridan o‘tish ham kengaytma soni bilan chegaralanadi. Shu bilan umumiy O(N) vaqt olinadi. Qirra oxirini har barg uchun qayta yozish, qirra yorlig‘ini nusxalash yoki har safar ildizdan boshlash bu hisobni buzadi. Lug‘at asosidagi Python o‘tishlari uchun odatiy o‘rtacha doimiy vaqt farazi, Java massivli qat’iy alifbo uchun bevosita indekslash ishlatiladi.

</details>

## Qidiruv, qo‘llanishlar va amaliy cheklovlar

Namuna p ni daraxtda qidirish uchun ildizdan boshlaymiz va keyingi belgiga mos qirrani tanlaymiz. Qirra intervalini p bilan taqqoslaymiz; p qirra ichida tugasa ham moslik topilgan. Namuna uzunligi m bo‘lsa, tekshirilgan belgilar soni O(m). Mos nuqta ostidagi barglar uchrash boshlanishlarini bildiradi. Barg indeksini `N−yo‘l chuqurligi` orqali tiklash mumkin; barcha uchrashlarni chiqarish uchun qo‘shimcha natija hajmiga proporsional vaqt ketadi. Har ichki tugun ostidagi barglar soni oldindan hisoblangan bo‘lsa, uchrashlar sonini tez olish mumkin.

Eng chuqur ichki tugun takrorlanadigan bo‘lakni ifodalaydi, chunki ostida kamida ikki barg bor. Turli qism satrlarni qirralar uzunligini yig‘ish orqali ham sanash mumkin: har qirradagi har pozitsiya bitta noyob yo‘l yorlig‘i, ammo sentinel bilan tugaydigan N ta bo‘lakni ayirish kerak. Ikki satrni turli sentinel bilan birlashtirib, barglarni manbasi bo‘yicha ranglasak, ikki rang ostida mavjud eng chuqur tugun umumiy bo‘lakni beradi. Biroq ushbu masalalar SA yoki SAM orqali ko‘pincha sodda yechiladi. Ukkonen kodi murakkab, xatolarni topish qiyin va Java da 27 ustunli massiv har tugun uchun ko‘proq xotira sarflaydi. Bu darsdagi dasturlar o‘quv formatida daraxt qirralar sonini chiqaradi; qidiruv interfeysi nazariy kengaytma.

## Tuzoqlar va olimpiada patternlari

- **TUZOQ:** sentinel kirishda uchramasligi shart; sentinel fazasini unutish barglarni to‘liq yaratmaydi.
- **TUZOQ:** qirra oxiri kiradigan indeks, uzunlik end−start+1.
- **TUZOQ:** ochiq barg oxirini har safar nusxalash chiziqli vaqtni buzadi.
- **TUZOQ:** split dan so‘ng eski farzandning start qiymati faol uzunlikka siljishi shart.
- **TUZOQ:** suffix linkni daraxtdagi ota bilan adashtirmang; ular boshqa tushunchalar.

“Onlayn suffiks indeksi”, “ko‘plab prefiks yo‘llari”, “siqilgan trie”, “takrorlanishlarni iyerarxik tahlil qilish” kabi patternlar bu tuzilmani eslatadi. Amalda shart faqat turli qism satrlar sonini so‘rasa SAM, leksikografik tartib so‘rasa SA, statik namuna qidirish uchun esa SA yoki Aho–Corasick ham ko‘rib chiqiladi. Ukkonen o‘rganishdan olinadigan eng muhim bilim murakkab holatni invariant yordamida kichik yangilanishga aylantirishdir.

## Mustaqil mashq

`ab`, `aaaa`, `banana` uchun avval oddiy suffiks trie ni chizing, keyin bir farzandli yo‘llarni siqing. Ukkonen laboratoriyasi bilan qirralar sonini solishtiring. Har barg yo‘lini birlashtirib, aynan bitta suffiksga tengligini tekshiring. Ichki tugunlar kamida ikki farzandli, bir tugundan chiquvchi qirralarning birinchi belgisi farqli ekanini nazorat qiling. Suffiks havolasining yorlig‘i eski yorliqdan birinchi belgini tashlaganiga mos kelishini ham tekshiring. Faqat qirralar sonining teng chiqishi barcha qirralar to‘g‘ri ekanini anglatmaydi; shu sabab strukturaviy testlar muhim.
