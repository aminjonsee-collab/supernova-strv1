# Leksikografik tartib va satrlarni saralash

## Dars maqsadi va intuitiv g‘oya

Lug‘atda so‘z qidirganda har bir so‘zning uzunligini hisoblab tartiblamaymiz. Avval birinchi harfni, u teng bo‘lsa ikkinchisini, keyin uchinchisini ko‘ramiz. Birinchi farqli belgi ikki so‘zning qaysi biri oldin turishini aniqlaydi. Bu leksikografik tartib (lexicographic order) deb ataladi. Olimpiadada eng kichik satr, minimal suffiks, k-chi satr, prefikslar diapazoni kabi ko‘plab masalalar shu ta'rifga tayanadi.

Tartibni tushunishning muhim tomoni — satrlarni sonlar kabi taqqoslab bo‘lmasligi. Masalan, raqamlar matn sifatida saralansa, `10` satri `2` dan oldin turadi. Son sifatida esa 10 kattaroq. Yoki `abc` va `abcd` ni taqqoslaganda birinchi uch belgi teng, lekin qisqaroq satr birinchi turadi. Bu darsda bunday qoidalarni qat'iy shakllantirib, saralashning haqiqiy murakkabligini hisoblaymiz va umumiy prefiks orqali takroriy ishni kamaytirish yo‘llarini o‘rganamiz.

## Qat'iy ta'riflar

Alifbodagi barcha belgilar uchun qat'iy to‘liq tartib berilgan bo‘lsin. Ikki satr a va b ni olaylik. Ularning eng uzun umumiy prefiksi (longest common prefix, LCP) — ikkala satr boshidan ketma-ket teng keladigan maksimal belgilar soni. k shu uzunlik bo‘lsin. Agar k ikkala satr uzunligidan kichik bo‘lsa, a va b orasidagi tartib a[k] va b[k] orasidagi tartibga teng. Agar k satrlardan birining uzunligiga teng bo‘lsa, qisqaroq satr kichik hisoblanadi. Ikkalasi bir vaqtda tugasa, satrlar teng.

Prefiks (prefix) satr boshidan boshlangan uzluksiz qism. Suffiks (suffix) oxirigacha davom etadigan uzluksiz qism. `banana` ning `ban` prefiksi, `ana` esa suffiksi. `ana` satr ichida boshqa joyda ham uchrashi mumkin, ammo suffiks bo‘lishi uchun aynan oxirida tugashi kerak. Saralashda prefikslar va suffikslar alohida ahamiyatga ega: bitta prefiksga ega satrlar tartiblangan ro‘yxatda uzluksiz blokni hosil qiladi.

Python `sorted` va list `.sort()` kichik ASCII harflar uchun kerakli leksikografik tartibni beradi. Java `Arrays.sort(String[])` String ning tabiiy tartibidan foydalanadi; `compareTo` natijasi manfiy, nol yoki musbat bo‘ladi. Manfiy son a kichik, musbat son a katta degani. Natija har doim −1 yoki 1 bo‘lishi shart emas. Unicode kod nuqtalari bo‘yicha Python va UTF-16 birliklari bo‘yicha Java tartibi ayrim belgilar uchun farq qilishi mumkin. Dars kodlarida a–z alifbosi shart qilingan.

## Misol 1: birinchi farqli belgi

Quyidagi satrlarni saralaymiz: `aba`, `ab`, `baa`, `aa`, `abc`, `ab`. Taqqoslash qoidalarini ketma-ket qo‘llaymiz. Boshida a kelganlar b bilan boshlangan `baa` dan kichik. a guruhida ikkinchi harfi a bo‘lgan `aa`, ikkinchi harfi b bo‘lganlardan oldin keladi. `ab` esa `aba` va `abc` ning to‘liq prefiksi, shuning uchun ulardan oldin.

| Taqqoslanayotgan satrlar | LCP | Hal qiluvchi shart | Natija |
|---|---:|---|---|
| aa, aba | 1 | a < b | aa kichik |
| ab, aba | 2 | ab tugadi | ab kichik |
| aba, abc | 2 | a < c | aba kichik |
| abc, baa | 0 | a < b | abc kichik |
| ab, ab | 2 | ikkalasi tugadi | teng |

Yakuniy tartib: `aa`, `ab`, `ab`, `aba`, `abc`, `baa`. Takroriy satrlar saqlanadi, chunki saralash noyoblashtirish emas. Agar shartda har bir noyob satrni bir marta chiqarish so‘ralsa, bundan keyin yonma-yon teng satrlarni ajratish yoki set ishlatish mumkin. Faqat saralashning o‘zi takrorlarni o‘chirmaydi.

## Misol 2: suffikslar va umumiy prefiks

`banana` satrining barcha bo‘sh bo‘lmagan suffikslarini yozamiz. Har bir suffiks o‘z boshlanish indeksi bilan ifodalanadi. Ularni saralaganimizda tartib faqat boshlang‘ich harfga emas, keyingi harflarga ham bog‘liq.

| Boshlanish indeksi | Suffiks | Saralangan o‘rni |
|---:|---|---:|
| 0 | banana | 3 |
| 1 | anana | 2 |
| 2 | nana | 5 |
| 3 | ana | 1 |
| 4 | na | 4 |
| 5 | a | 0 |

Saralangan indekslar: [5, 3, 1, 0, 4, 2]. Yonma-yon suffikslar LCP qiymatlari mos ravishda 1, 3, 0, 0, 2. E'tibor bering, `a`, `ana`, `anana` bir blokda turadi. Bu xususiyat keyinchalik suffiks massiv (suffix array) yordamida qism satr qidirishga asos bo‘ladi. Lekin hozircha barcha suffiksni alohida satr qilib yaratish faqat kichik misol uchun mos: uzunligi n satrda barcha suffikslar jami n(n+1)/2 ta belgi talab qiladi.

## Algoritm va psevdokod

Oddiy saralash algoritmi taqqoslovchi (comparator) yordamida tartiblaydi. Quyidagi funksiyada qism satr nusxalari yaratilmaydi, faqat indekslar yuritiladi.

```text
compare(a, b):
    i ← 0
    while i < len(a) va i < len(b):
        agar a[i] < b[i]: qaytar −1
        agar a[i] > b[i]: qaytar +1
        i ← i + 1
    qaytar len(a) va len(b) taqqoslanishi
```

Standart saralash kutubxonasi bu qoidani allaqachon bajaradi, shuning uchun oddiy masalada comparator yozish shart emas. O‘quv uchun uni qo‘lda yozib ko‘rish foydali. Masala maxsus alifbo, masalan `b < a < c` tartibini bersa, har bir harfga rank tayinlab, comparator ichida rank larni taqqoslaymiz. Ikkinchi amaliy dastur maxsus tartib emas, balki saralangan so‘zlar orasidagi eng katta umumiy prefiks uzunligini topadi: saralashdan keyin faqat qo‘shni juftlarni tekshirish yetarli.

## To‘g‘rilik isboti

<details><summary>Nega qo‘shni satrlarni tekshirish yetarli?</summary>

Birinchi taqqoslash isboti: i qadamda a[0:i] va b[0:i] teng. Agar keyingi belgilar farq qilsa, leksikografik ta'rif bo‘yicha aynan shu belgilar tartibni hal qiladi. Agar belgilar teng bo‘lsa, umumiy prefiks birga uzayadi va invariant saqlanadi. Sikl satrlardan biri tugaganda, ikkalasining umumiy qismi to‘liq teng. Ta'rifga ko‘ra, qisqaroq satr kichik yoki ikkalasi teng. Shuning uchun compare barcha holatda to‘g‘ri tartib beradi.

Endi bir xil p prefiksga ega barcha satrlar saralangan ro‘yxatda uzluksiz joylashishini isbotlaymiz. a va c satrlari p bilan boshlangan, a ≤ b ≤ c bo‘lsin. Agar b p bilan boshlanmasa, u p ning biror indeksida farq qiladi yoki p dan oldin tugaydi. Birinchi farqda b belgisi p belgisidan kichik bo‘lsa, b ikkala a va c dan kichik; katta bo‘lsa ikkalasidan katta. Agar b oldin tugasa, yana ikkalasidan kichik. Har uch holat a ≤ b ≤ c ga zid. Demak b ham p bilan boshlanadi.

Barcha juftlar orasida maksimal LCP uzunligi K bo‘lsin. Agar kamida ikkita satr K uzunlikdagi bir xil prefiksga ega bo‘lsa, yuqoridagi blok xususiyatiga ko‘ra ularning orasida shu prefiksga ega qo‘shni juft ham bor. Demak qo‘shni juftlarning maksimal LCP si kamida K. Qo‘shni juftlar barcha juftlarning qism to‘plami, shuning uchun K dan katta bo‘lishi mumkin emas. Ikkala chegara teng, algoritm optimal javobni topadi. Bir yoki nol satr bo‘lsa, juftlik yo‘q; dars dasturida javob nol deb belgilanadi.

</details>

## Murakkablik tahlili

q ta satr, maksimal uzunlik L, jami uzunlik S bo‘lsin. Bitta taqqoslash birinchi farqli belgigacha davom etadi, eng yomon holatda O(L). O(q log q) ta taqqoslash qiluvchi saralash O(q L log q) vaqt oladi. Barcha satrlar `aaaa...` bilan boshlansa, qator taqqoslashlar katta umumiy prefiksni qayta-qayta o‘qishi mumkin. Random ma'lumotda erta farq ko‘p uchrashi ehtimoli bor, lekin eng yomon holatni kamaytirmaydi.

Kirishdagi satrlarni saqlash O(S) xotira talab qiladi. Saralash usulining qo‘shimcha xotirasi implementatsiyaga bog‘liq; q ta havola uchun O(q) yordamchi joyni rejalashtirish mumkin. Qo‘shni LCP larni tekshirish O(S) dan oshmaydi, chunki har taqqoslash xarajati ikki satrdan qisqaroqning uzunligi bilan chegaralangan va har satr ko‘pi bilan ikkita qo‘shni juftga kiradi. Demak ikkinchi dasturda saralash asosiy xarajat.

Agar q=100000, L=100000 bo‘lsa, barcha satrlar maksimal uzunlikda bo‘lishi shart emas; ko‘p masalalarda jami S ham cheklanadi. Murakkablikni baholashda shu jami cheklovni o‘qing. Suffix array masalasida n ta suffiksning uzunliklari juda katta, ularni nusxalamaslik va rank larni ishlatish zarur.

## Variantlar va kengaytmalar

Radix saralash (radix sort) raqamlar yoki cheklangan alifbodagi belgilar bo‘yicha guruhlashdan foydalanadi. Masalan, bir xil uzunlikdagi satrlarni oxirgi belgidan boshlab barqaror counting sort bilan tartiblash mumkin. Barqarorlik (stability) degani, kaliti teng elementlarning oldingi nisbiy tartibi saqlanadi. Har bosqichda pastroq ahamiyatli indekslar bo‘yicha avvalgi tartib saqlangani uchun oxirida to‘liq leksikografik tartib kelib chiqadi. Uzunligi turlicha satrlarda tugash belgisi yoki maxsus MSD usuli kerak.

Trie yordamida ham leksikografik tartibda chiqarish mumkin. Har bir tugunda so‘z tugashi belgilansa, avval tugunning o‘zidagi so‘z chiqariladi, keyin qirralar a dan z gacha tartibda yuriladi. Shunda qisqa prefiks uzun so‘zdan oldin turadi. Bu usulning vaqti alifbo va qirralarni saqlash turiga bog‘liq. Katta alifboda har tugunda barcha mumkin bo‘lgan belgilarni ko‘rib chiqish xotira va vaqtni oshiradi.

Saralangan ro‘yxatda ma'lum prefiksni qidirish binary search orqali amalga oshirilishi mumkin. Oddiy `lower_bound` birinchi p dan kichik bo‘lmagan satrni topadi; keyin prefiksga mos blokning o‘ng chegarasini topish kerak. `p + katta belgi` kabi nayrang faqat tanlangan alifbo va tartib haqidagi faraz to‘g‘ri bo‘lsa ishlaydi. Umumiy holatda prefiks bilan maxsus taqqoslash funksiyasi yoki p dan keyingi leksikografik chegara xavfsizroq.

## Tuzoqlar

- **Tuzoq 1:** Java compareTo natijasi aynan −1 bo‘lishi shart emas; `< 0` ni tekshiring.
- **Tuzoq 2:** Bir satr ikkinchisining prefiksi bo‘lsa, uzunrog‘ini kichik deb olmang. `ab < aba`.
- **Tuzoq 3:** Raqamli satr tartibi son tartibidan farq qiladi: `10 < 2` matn sifatida.
- **Tuzoq 4:** Comparator tranzitiv bo‘lishi kerak. Tasodifiy yoki o‘zgaruvchan global holatga bog‘liq comparator saralashni buzadi.
- **Tuzoq 5:** n ta suffiksni nusxalab saqlash kvadratik xotira oladi. Katta n da suffix array usuliga o‘ting.

## Olimpiada patternlari

- Eng kichik yoki eng katta satr: leksikografik ta'rif va greedy qarorlarni tekshirish.
- Eng uzun umumiy prefiksga ega ikki so‘z: saralash va qo‘shni juftlar.
- K-chi noyob so‘z yoki prefiks bo‘yicha so‘rov: tartiblangan ro‘yxat yoki Trie.
- Barcha suffikslarning tartibi, ko‘p qism satr so‘rovlari: suffiks massiv va LCP.

## Mustaqil tahlil

`a`, `aa`, `aaa`, `aab`, `b`, `ba` satrlarini qo‘lda tartiblang va qo‘shni LCP larni yozing. Keyin maksimal LCP ni barcha juftlarni tekshiruvchi sodda dastur bilan solishtiring. Bir xil prefiksli blok ichida bir satrni o‘chirib tashlasangiz, qolganlar orasida LCP qanday o‘zgarishini kuzating. Takroriy satr qo‘shilganda maksimal LCP butun satr uzunligiga teng bo‘lishi mumkin.

Maxsus alifbo uchun a va b ning rank larini almashtirib, oldingi ro‘yxatni qayta saralang. Nega oddiy sorted bunday shartga mos kelmasligini tushuntiring. Python da kalit sifatida rank lar ro‘yxatini qurish mumkin, ammo bu O(S) qo‘shimcha xotira oladi. Java da comparator ichida rank larni bevosita ko‘rish mumkin. Qaysi yo‘lni tanlasangiz ham, bir xil satrlar teng, uchta satr orasidagi tartib tranzitiv bo‘lishini tekshiring.

Yakuniy mashq sifatida `mississippi` suffikslarini kichik jadvalda yozing. Barcha qism satrlarni saralash bilan suffikslarni saralashni adashtirmang: suffikslar soni n, qism satrlar esa O(n²) bo‘lishi mumkin. Keyingi modullarda ushbu qimmat amallarni rank va LCP yordamida optimallashtiramiz.

## Saralashdan keyin diapazon bilan ishlash

Masala bir nechta so‘zdan iborat lug‘atni beradi va qidirilayotgan prefiks bilan nechta so‘z boshlanishini so‘raydi. Har so‘rov uchun barcha so‘zlarni ko‘rib chiqish mumkin, ammo so‘rovlar soni katta bo‘lsa, saralangan tartibning blok xususiyati yordam beradi. Masalan, `a`, `ab`, `aba`, `ac`, `b` orasida `ab` prefiksli so‘zlar ikkinchi va uchinchi o‘rinda turadi. Birinchi chegara prefiksdan kichik bo‘lmagan so‘z, ikkinchi chegara esa shu prefiksga mos blok tugagan joy. Ikkalasining ayirmasi so‘zlar sonidir. Agar prefiksning o‘zi lug‘atda bo‘lmasa ham, blok mavjud bo‘lishi mumkin: `ab` bo‘lmasa, `aba` hali mos. Qidiruvni aniq tenglikka almashtirib yubormang. Chegara bo‘sh blokni ham to‘g‘ri ko‘rsatishi kerak. So‘rov juda qisqa bo‘lsa, taqqoslash faqat bir necha belgida tugashi mumkin; uzun umumiy prefikslar esa narxni oshiradi. Bu masala Trie bilan ham yechiladi: prefiks bo‘yicha tugunga borib, uning ostidagi so‘zlar sonini olish mumkin. Qaysi usul yaxshiroq ekani jami so‘z uzunligi, so‘rovlar soni va xotira chekloviga bog‘liq.
