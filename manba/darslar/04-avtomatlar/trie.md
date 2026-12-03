# Trie — prefiks daraxti

## Intuitiv g‘oya

Kutubxonadagi kitoblarni nomining birinchi harfi bilan ajratamiz. Har bir javonda yana ikkinchi harf bo‘yicha kichik bo‘limlar mavjud bo‘lsa, kerakli nomning dastlabki uchta harfini bilgan odam barcha kitoblarni tekshirishga majbur bo‘lmaydi. Prefiks daraxti (trie, talaffuzi tray) shu g‘oyani satrlarga tatbiq qiladi. Daraxtning ildizi bo‘sh prefiksga mos keladi, qirralar esa harflar bilan belgilangan. Bir xil boshlanadigan so‘zlar umumiy yo‘lni ishlatadi. Masalan, `car`, `cat` va `care` so‘zlari dastlabki ikki qirrani bo‘lishadi. `car` tuguni bir vaqtning o‘zida tugallangan so‘zni ham, `care` so‘zining boshlanishini ham ifodalashi mumkin.

HashSet yordamida aniq so‘z borligini tez tekshirish mumkin, ammo so‘rovda berilgan prefiks bilan boshlanadigan barcha so‘zlar soni so‘ralsa, oddiy hash lug‘ati yetarli emas. Har bir prefiksni alohida kalit sifatida yaratish ham satr nusxalarini saqlashga olib keladi. Trie esa har qirraga bitta belgini yozadi. Matn uzunliklari yig‘indisi katta bo‘lganda va so‘rovlar ko‘p bo‘lganda aynan umumiy prefikslarni qayta ishlatish katta foyda beradi. Muhim jihat shuki, trie umumiy qism satrlarni emas, lug‘atdagi so‘zlarning prefikslarini ixcham ifodalaydi. Satr ichidagi ixtiyoriy uchrashni qidirish uchun keyingi darsda ushbu daraxtni avtomatga aylantiramiz.

## Ta’rif va saqlanadigan qiymatlar

Alifbo o‘lchamini sigma, kiritilgan so‘zlar uzunliklari yig‘indisini L deb belgilaymiz. Har tugunga ildizdan yagona yo‘l mavjud. Shu yo‘ldagi belgilarni ketma-ket yozsak, tugunning satri hosil bo‘ladi. Bir tugundan bir xil harf bilan boshlanadigan ikkita qirra chiqmaydi. Ildizdan tashqari har bir tugunning aynan bitta otasi bor. Shuning uchun tugun soni V bo‘lsa, qirra soni V minus birga teng. Bir yangi belgi ko‘pi bilan bitta tugun yaratadi; bundan V ≤ L+1 kelib chiqadi. Dublikatlar yangi yo‘l yaratmaydi, faqat tegishli hisoblagichlarni o‘zgartiradi.

`go[v][c]` — v holatdan c belgili farzand; yo‘l yo‘q bo‘lsa maxsus qiymat. `end[v]` — aynan shu tugunda tugagan so‘zlarning soni. `cnt[v]` — shu tugun orqali o‘tgan so‘zlar soni, boshqacha aytganda shu prefiks bilan boshlanuvchi lug‘at elementlarining takrorlari bilan miqdori. Terminal belgi (terminal flag) faqat mavjudlik kerak bo‘lsa mantiqiy qiymat bo‘lishi mumkin; dublikatlarni sanash kerak bo‘lsa butun son zarur. Ildizdagi hisoblagich barcha so‘zlarni sanaydi. Bo‘sh so‘zga ruxsat berilgan formatda ildiz terminal ham bo‘lishi mumkin. Har doim masala shartidan to‘plam va multito‘plam farqini aniqlaymiz.

## Qo‘shish va so‘rov algoritmi

So‘z qo‘shishda ildizdan boshlaymiz. Birinchi harf uchun qirra bo‘lmasa yaratamiz, bo‘lsa undan foydalanamiz. Keyingi harflarda aynan shu jarayon takrorlanadi. Har tashrifda prefiks hisoblagichi bittaga ortadi. So‘z tugaganda terminal chastotasi ortadi. Bu oxirgi amal barcha prefikslar mustaqil so‘z deb xato belgilanishining oldini oladi. So‘rovda hech qanday qirra yaratmaymiz: kerakli belgi uchun qirra topilmasa javob darhol nol bo‘ladi. Aks holda oxirgi tugun kerakli ma’lumotni beradi. Prefiks so‘rovi va aniq so‘z so‘rovi bir xil yo‘ldan yuradi, faqat yakunda boshqa hisoblagichni o‘qiydi.

```text
insert(s):
    v = root; cnt[v] += 1
    for c in s:
        if go[v][c] yo‘q: go[v][c] = new_node()
        v = go[v][c]; cnt[v] += 1
    end[v] += 1
query(p):
    v = root
    for c in p:
        if go[v][c] yo‘q: return 0
        v = go[v][c]
    return cnt[v] yoki end[v]
```

## Birinchi misol: takrorlar bilan qurish

Lug‘atga navbat bilan `a`, `ab`, `ab`, `abc` va `ba` ni qo‘shamiz. Tugun identifikatori yaratish tartibida beriladi. Har qatorda faqat o‘zgargan hisoblagichlar yozilgan. Ildiz ham har kiritishda oshishini unutmang.

| Kiritilgan so‘z | Yaratilgan tugunlar | Yo‘l | Yo‘ldagi cnt | Oxirgi end |
| --- | --- | --- | --- | --- |
| a | 1: a | 0 → 1 | 1,1 | 1 |
| ab | 2: ab | 0 → 1 → 2 | 2,2,1 | 1 |
| ab | yo‘q | 0 → 1 → 2 | 3,3,2 | 2 |
| abc | 3: abc | 0 → 1 → 2 → 3 | 4,4,3,1 | 1 |
| ba | 4: b; 5: ba | 0 → 4 → 5 | 5,1,1 | 1 |

`a` tuguniga uchta turli davom mos keladi, lekin to‘rtta element bor: a, ab, ab, abc. `ab` tuguni hisoblagichi uchga teng, chunki abc ham undan o‘tadi. Uning terminal qiymati esa ikkita. `b` tugunida terminal nol bo‘lsa ham, `ba` lug‘atda borligi sababli prefiks hisoblagichi birga teng. Shu kichik farq ko‘p imtihon masalalarida asosiy talab bo‘ladi.

## Ikkinchi misol: so‘rovni yurib ko‘rish

Yuqoridagi daraxt o‘zgarmaydi. Endi bir nechta so‘rovlarni ko‘ramiz; qirra yo‘q bo‘lganda qolgan belgilarni tekshirish kerak emas.

| So‘rov | Tekshirilgan yo‘l | cnt | end | Sabab |
| --- | --- | --- | --- | --- |
| a | 0 → 1 | 4 | 1 | a va uning davomi |
| ab | 0 → 1 → 2 | 3 | 2 | ab ikki marta, abc bir marta |
| ac | 0 → 1 → yo‘q | 0 | 0 | c qirrasi mavjud emas |
| b | 0 → 4 | 1 | 0 | ba bor, b so‘z emas |
| ε | 0 | 5 | 0 | bo‘sh prefiks hammasiga mos |

Agar `abc` ni o‘chirsak, uning yo‘lidagi har bir hisoblagich bittaga kamayadi, terminal chastotasi nolga tushadi. `ab` yo‘li qolishi kerak. Tugunlarni haqiqatan xotiradan o‘chirish shart emas, hisoblagichi nol bo‘lgan qirralarni so‘rovda faol emas deb ko‘rish mumkin. Bunday usul tugunlar sonini tarixiy qo‘shishlar bilan chegaralaydi, joriy lug‘at hajmi bilan emas. Xotira cheklovi qat’iy bo‘lsa bo‘sh tugunlarni qayta ishlatish yoki xavfsiz ajratish alohida loyiha qaroridir.

## To‘g‘rilik isboti

<details><summary>Invariant va induksiya orqali isbot</summary>

Daraxt invariantini quyidagicha olamiz: har kiritilgan so‘zning har bir prefiksi ildizdan yagona yo‘lga ega; cnt qiymati o‘sha prefiks bilan boshlanuvchi elementlar soniga teng; end qiymati aynan o‘sha satrning kiritilish miqdoriga teng. Bo‘sh lug‘atda ildizdan boshqa tugun yo‘q, barcha hisoblagichlar nol. Shuning uchun invariant bajariladi.

Induksiya qadamida yangi so‘zni ko‘ramiz. Uning mavjud prefiksi avvalgi daraxtda aynan bitta yo‘l bilan ifodalanadi. Yo‘q qirra yaratilganda boshqa so‘zning yo‘li o‘zgarmaydi; yangi prefiks uchun boshqa tugun mavjud bo‘lishi mumkin emas, chunki ildizdan yo‘l deterministik. Yangi so‘z aynan o‘z prefikslariga bitta hissa qo‘shadi, algoritm ham shu yo‘ldagi hisoblagichlarni oshiradi. Faqat oxirgi tugunda to‘liq so‘z tugaydi, end ham faqat shu yerda ortadi. Demak induksiya yakunida barcha invariantlar saqlanadi.

So‘rov mavjud yo‘l bilan tugasa, invariantga ko‘ra oxirgi tugun hisoblagichi to‘g‘ri. Biror belgi uchun qirra mavjud bo‘lmasa, so‘rovning shu qismini prefiks sifatida olgan birorta kiritilgan so‘z yo‘q. To‘liq so‘rov bilan boshlanadigan element ham bo‘lishi mumkin emas. Shu sabab nol javobi to‘g‘ri.

</details>

## Murakkablik va amaliy tanlov

Har bir harf bo‘yicha bitta o‘tish bajariladi. Qat’iy kichik alifbo va massiv ko‘rinishidagi o‘tishlarda qurish O(L), barcha so‘rovlar O(Q), bu yerda Q so‘rov satrlarining uzunliklari yig‘indisi. Tugunlar uchun sigma o‘lchamli massivlar ishlatilsa yordamchi xotira O(sigma V). Sigma yigirma olti bo‘lganda bu asimptotik chiziqli, ammo doimiy koeffitsiyent katta: Java int massivining o‘zi tugunga yuzdan ortiq bayt talab qilishi mumkin, obyekt xarajatlari bundan tashqari. Python dict faqat haqiqiy qirralarni saqlaydi; hash xaritasi amallari o‘rtacha doimiy, lekin eng yomon holat kafolati boshqa. Xotira va tezlikni benchmarkda ko‘rib tanlang. Agar lug‘at o‘zgarmasa, saralangan satrlar va ikki chegarali binary search ham prefiks sonini topa oladi. Trie har doim eng kam xotirali yechim emas.

## Variantlar va kengaytmalar

Dinamik lug‘atda o‘chirishdan oldin terminal mavjudligini tekshiramiz. Aks holda mavjud bo‘lmagan so‘zni o‘chirish hisoblagichlarni manfiy qilib qo‘yadi. Har tugunda maksimal baho saqlansa, prefiks bo‘yicha eng ommabop tavsiyani qaytarish mumkin; o‘chirishda maksimumni qayta hisoblash yoki multito‘plam ishlatish zarur. Leksikografik chiqarishda farzandlar harflar bo‘yicha o‘sish tartibida ko‘riladi, terminal esa farzandlardan oldin chiqariladi, chunki qisqaroq prefiks o‘z davomidan oldinda turadi. Juda uzun bitta zanjirlarni bir qirraga birlashtirish radix trie deyiladi; bunda qirra bitta belgini emas, satr bo‘lagini saqlaydi. So‘rovda qirraning ichki belgilarini ham tekshirish kerak.

Butun sonlar uchun binary trie ishlatiladi: bitlar yuqoridan pastga qarab qirralarni belgilaydi. Maksimal XOR so‘rovida imkon bo‘lsa joriy bitga teskari qirra tanlanadi, chunki katta bit barcha kichik bitlar yig‘indisidan ustun. Bu satr trie bilan bir xil tuzilma, ammo alifbo ikkita bitdan iborat. Ushbu variant prefiks so‘zlarni sanash dasturining bevosita vazifasi emas, boshqa olimpiada masalalariga ko‘prikdir.

## Tuzoq bloklari

- **Terminal va barg:** terminal tugunning farzandi bo‘lishi mumkin. Faqat barglarni so‘z deb hisoblasangiz, `a` va `ab` birga kelganda a yo‘qoladi.
- **Dublikat:** boolean belgi lug‘at multito‘plam bo‘lsa yetarli emas. Aniq chastota uchun end, prefiks chastotasi uchun cnt kerak.
- **Nol indeks:** ildiz nol, yo‘q qirrani ham nol bilan ifodalash mumkin, chunki hech qanday oddiy trie qirrasi ildizga qaytmaydi. Avtomat tuzilganda esa bu shartni qayta tekshiring.
- **Rekursiya:** uzun bitta so‘z chuqurligi juda katta bo‘lishi mumkin; Python rekursiya limiti va Java stack overflow sabab iterativ usul qulay.
- **Kiritish:** bo‘sh prefiks ruxsat etilsa token bo‘yicha o‘qish bo‘sh qatorni yo‘qotadi. Formatga mos qatorli o‘qish ishlating.

## Olimpiada patternlari

- **Ko‘p prefiks so‘rovlari:** umumiy boshlanishga ega elementlar soni talab qilinsa cnt bilan trie tanlang.
- **Avtomatik to‘ldirish:** prefiksga mos so‘zlarni leksikografik chiqarish yoki eng kichigini topish so‘ralsa farzandlar tartibiga e’tibor bering.
- **Onlayn lug‘at:** qo‘shish, o‘chirish va qidirish aralash kelsa hisoblagichlar yordam beradi; statik saralash bilan solishtiring.
- **Bitli optimallashtirish:** XOR minimumi yoki maksimumi, ma’lum bit prefiksi bilan sonlarni sanash uchun binary trie mos kelishi mumkin.

## Masala tahlili: qaysi usul amalda ma’qul?

Faraz qilamiz, lug‘atda yuz mingta so‘z bor va har so‘z uzunligi yigirmadan oshmaydi. So‘rovlar soni ham yuz mingta. Har so‘rov uchun lug‘atni to‘liq aylanib, har so‘zning prefiksini tekshirish milliardlab taqqoslashga olib keladi. Aniq qidirish uchun hash xarita juda yaxshi variant bo‘lar edi, lekin so‘rovlar qisqa prefiks bo‘lsa, hash xarita yordamida barcha mos so‘zlar sonini bevosita bilmaymiz. Barcha prefikslarni hash xaritaga yozish fikri paydo bo‘lishi mumkin. Bunda har bir so‘z uchun uzunligi bir, ikki va undan katta bo‘lgan satrlarning nusxalari yaratiladi. Yigirma harfli so‘z prefikslarining umumiy uzunligi ikki yuz o‘n belgiga teng. Trie da esa yangi so‘z eng ko‘pi bilan yigirmata yangi qirra yaratadi. Umumiy prefikslar ko‘p bo‘lganda bundan ham kam qirra kerak bo‘ladi.

Statik lug‘atda boshqa yechim ham mavjud. So‘zlarni leksikografik saralaymiz. Berilgan prefiks bilan boshlanuvchi satrlar ketma-ket intervalni hosil qiladi, chunki ularning boshlanishi bir xil. Shu intervalning ikki chegarasini binary search bilan topish mumkin. Birinchi chegara prefiksdan kichik bo‘lmagan birinchi so‘z, ikkinchisi prefiksli intervaldan chiqadigan birinchi so‘z. Kichik lotin alifbosida p dan keyin barcha harflardan katta sentinel qo‘shilgan sun’iy kalit yordamida yuqori chegarani topish mumkin; umumiy Unicode tartibida sentinel shartini sinchiklab tekshirish lozim. Bu usul lug‘atni tez-tez yangilash talab qilinmasa yaxshi, chunki oddiy massivga qo‘shish va o‘chirish o‘rtada siljitish xarajatiga olib keladi.

## Kodni mustaqil tekshirish mashqi

Bir nechta juda qisqa so‘zlar uchun qog‘ozda ikkita natija yozing: har so‘rov uchun aynan teng bo‘lganlar soni va boshlanishi teng bo‘lganlar soni. Masalan `abc`, `abcd`, `x`, `abc` lug‘atida abc uchun javoblar ikki va uch, ab uchun nol va uch. Xuddi shu so‘rovlarni ikkala dars dasturiga bering. Keyin uchta so‘zni bir xil qilib kiriting. Daraxtdagi tugunlar soni so‘z uzunligidan ortiq ko‘paymasligi, lekin terminal va prefiks hisoblagichlari uchga teng bo‘lishi kerak. Boshqa testda ildizdan boshlab birorta qirra mos kelmaydigan so‘rov tanlang. Nol qaytishi va daraxtda yangi tugun ochilmasligi muhim. Brute force tekshiruvda har so‘zni mustaqil taqqoslash etalon bo‘la oladi; trie kodini ikkinchi marta ko‘chirib yozish esa bir xil mantiqiy xatoni takrorlashi mumkin.
