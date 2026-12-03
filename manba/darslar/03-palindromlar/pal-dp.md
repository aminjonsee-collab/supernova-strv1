# Palindromlar ustida dinamik dasturlash

## Intuitiv g‘oya: katta masalani ichki bo‘laklarga ajratish

Palindromik masalalar doimo bitta uzluksiz intervalni tekshirish bilan tugamaydi. Ba’zan ayrim belgilarni olib tashlab eng uzun palindromik qism ketma-ketlikni topish, ba’zan butun satrni imkon qadar kam palindromik bo‘laklarga ajratish kerak. Birinchi masalada belgilarni tanlash, ikkinchisida kesish joylarini tanlash muhim. Har ikkala holatda oldingi kichik masalalarning optimal javoblari qayta ishlatiladi. Dinamik dasturlash (dynamic programming, DP) bu takroriy hisoblashni bitta jadval yoki massivga jamlaydi. Tasavvur qiling, satrning chap va o‘ng tomonida ikkita eshik bor. Har qadamda ikkala eshikdan mos belgilarni olishingiz yoki bittasini tashlab, ichkaridagi kichikroq masalaga o‘tishingiz mumkin. Eng yaxshi tanlov har doim hozirgi juftlikka qarab aniqlanmaydi; barcha kerakli kichik holatlarni bilish lozim.

`bbbab` satrida eng uzun palindromik qism ketma-ketlik `bbbb`, uzunligi to‘rt. Biroq bunday uzluksiz bo‘lak yo‘q: oxirgi `b` dan oldin `a` mavjud. Eng uzun palindromik qism satr esa `bbb` yoki `bab`, uzunligi uch. Bu farq masala shartini to‘g‘ri o‘qishni talab qiladi. Manacher uzluksiz palindromlarni topadi, lekin belgilarni tashlab ketishga ruxsat berilgan masalada bevosita ishlamaydi. Dinamik dasturlashda esa chegaralar oralig‘idagi tanlovlar to‘g‘ri ifodalanadi.

## Uch xil holatning ta’rifi

Birinchi holat `pal[l][r]` yopiq intervalning palindrom ekanligini bildiradigan mantiqiy qiymat. Bitta belgi yoki bo‘sh ichki interval palindrom hisoblanadi. Uzunlik kamida ikki bo‘lsa, `pal[l][r] = (s[l]==s[r]) and pal[l+1][r-1]`. Ikkinchi holat `d[l][r]` shu intervaldagi eng uzun palindromik qism ketma-ketlik (longest palindromic subsequence, LPS) uzunligidir. `d[l][l]=1`, bo‘sh interval uchun qiymat nol. Chekka harflar teng bo‘lsa, ichkaridagi optimal javobga ikki qo‘shamiz. Teng bo‘lmasa, chap yoki o‘ng chekkadan bittasini tashlab, ikkita kichik intervalning maksimal qiymatini olamiz.

Uchinchi holat `f[r]` yarim ochiq `[0,r)` prefiksini palindromik qism satrlarga bo‘lishning minimal bo‘laklar soni. `f[0]=0`. Har bir oxirgi bo‘lakning boshlanishi `l` bo‘lishi mumkin, faqat `[l,r)` palindrom bo‘lsa. Shunda nomzod `f[l]+1`. Barcha yaroqli `l` bo‘yicha minimum tanlanadi. E’tibor bering: LPS jadvalida yopiq interval ishlatdik, prefiks uzunligida esa o‘ng chegara kirmaydi. Bu tanlovlar har bir formula uchun qulay bo‘lsa-da, kodda ularni aralashtirmaslik kerak. Minimal bo‘laklar soni minimal kesishlar sonidan birga katta, bo‘sh satr uchun ikkisini alohida nol deb belgilash mumkin.

## Psevdokod: interval DP

```text
for i = 0 .. n-1:
    d[i][i] = 1
for k = 2 .. n:
    for l = 0 .. n-k:
        r = l+k-1
        if s[l] == s[r]: d[l][r] = 2 + d[l+1][r-1]
        else: d[l][r] = max(d[l+1][r], d[l][r-1])
```

Bo‘sh interval qiymati nol deb olinadi. Hisoblash uzunlik o‘sishi bo‘yicha bajariladi: biror holat faqat o‘zidan kichik uzunlikdagi holatlarga bog‘liq. Bu jadvalni boshqa tartibda to‘ldirish ham mumkin: chap chegarani katta indeksdan kichik tomonga, o‘ng chegarani esa chapdan o‘ngga o‘tkazish. Bir o‘lchamli optimallashtirishda `d[j]` yangilanishidan oldin pastki qator qiymatini saqlaydi, `d[j-1]` esa joriy qatorning yangilangan qiymati. Ichki diagonalning eski qiymati yo‘qolib ketmasligi uchun vaqtinchalik `prev` o‘zgaruvchi ishlatiladi. Yangilanishdan oldin `old=d[j]` olib, yangi qiymat hisoblangach `prev=old` qilamiz. Shu tarzda keyingi ustun uchun diagonal tiklanadi. Birinchi amaliy dastur bu optimallashtirishni qo‘llaydi.

## To‘g‘rilik isboti

<details><summary>Optimal qism tuzilishi va bo‘laklar DP isboti</summary>

LPS uchun interval uzunligi bo‘yicha induksiya qilamiz. Bo‘sh va bitta belgili holatlar aniq. Chekka harflar farqli bo‘lsa, palindromik qism ketma-ketlik ikkalasini bir vaqtning o‘zida ishlata olmaydi: ular tanlangan ketma-ketlikning birinchi va oxirgi belgilariga aylanadi, palindrom bo‘lish uchun esa teng bo‘lishi kerak. Demak kamida bitta chekka tashlanadi, optimal javob ikki kichik interval maksimumidan oshmaydi. Har ikkala kichik interval javobi katta intervalda ham yaroqli, shuning uchun maksimumga tenglik mavjud.

Chekka harflar teng bo‘lsa, ichki intervalning optimal palindromiga ularni qo‘shish orqali uzunligi ikki ko‘p bo‘lgan yaroqli javob olamiz. Teskari yo‘nalishda katta intervaldagi optimal qism ketma-ketlikni olaylik. Agar ikkala chekkani ishlatsa, ularni olib tashlaganda ichkarida palindrom qoladi. Agar faqat bitta chekkani ishlatsa va uzunligi kamida ikki bo‘lsa, uning mos boshqa chetini haqiqiy tashqi chekkaga almashtirish mumkin: tartib saqlanadi va belgilar teng. Agar hech bir chekkani ishlatmasa, uning o‘zi ichki intervalga tegishli va ikki qo‘shimcha harf bilan yanada uzun yaroqli javob hosil bo‘ladi. Uzunligi birdan oshmaydigan optimal javob teng ikkita tashqi belgi mavjudligida optimal bo‘la olmaydi. Shu sabab optimal javobni ikkala chekka ishlatiladigan ko‘rinishga keltirish mumkin. Natija ichki optimumga ikki qo‘shilgan qiymatga teng.

Bo‘laklar masalasida har qanday optimal bo‘linishning oxirgi palindromi `[l,r)` shaklida bo‘ladi. Undan oldingi bo‘laklar `f[l]` dan ko‘p bo‘lsa, ularni optimal prefiks bo‘linish bilan almashtirib javobni yaxshilash mumkin edi. Demak optimal javob taklif qilingan minimum ichidagi nomzodlardan biri. Har bir nomzod esa yaroqli bo‘linish hosil qiladi. Prefiks uzunligi bo‘yicha induksiya formula to‘g‘riligini ko‘rsatadi.

</details>

## Minimal bo‘laklar: xotirani tejash

Oddiy usulda barcha palindromik intervallar uchun mantiqiy jadval tuzamiz, keyin prefiks DP sini bajarib `O(n²)` vaqt va xotira sarflaymiz. Ammo ikkinchi dastur markazdan kengaytirishdan foydalanadi. `f[r]=r` bilan boshlaymiz: har bir belgi alohida palindrom. Markazlar chapdan o‘ngga tartib bilan ko‘riladi. Har safar `[l,r]` yopiq palindrom hosil bo‘lsa, `f[r+1]=min(f[r+1],f[l]+1)` qilamiz. Nega `f[l]` allaqachon yakuniy? Uning optimal bo‘linishidagi barcha intervallar `l` dan oldin tugaydi. Ularning geometrik markazi ham `l` dan kichik. Joriy palindromning markazi esa `l` dan kam emas. Shu sabab barcha kerakli oldingi yangilanishlar avval bajarilgan. Bitta markazdan ichkaridan tashqariga kengayish ham bu dalilni buzmaydi: `f[l]` ga hissa qo‘shuvchi bo‘laklar joriy markazda bo‘la olmaydi. Natijada faqat bitta DP massivi saqlanadi.

Agar bo‘laklarning o‘zi kerak bo‘lsa, `parent[r]` ga eng yaxshi oxirgi bo‘lakning boshlanishini yozish mumkin. Yakunda `r=n` dan boshlab `r=parent[r]` orqali nolga tushamiz va olingan bo‘laklar ro‘yxatini teskari tartibga aylantiramiz. Boshlang‘ich `f[r]=r` uchun `parent[r]=r-1` bo‘lishi kerak. Tenglik qoidasini alohida belgilash zarur. LPS ketma-ketligini tiklashda esa ikki o‘lchamli jadval qulayroq: teng chekkalarni natijaning ikki tomoniga yozamiz, farqli bo‘lsa katta qiymatli qo‘shni holatga yuramiz. Bitta massiv optimallashtirishida eski qarorlar yo‘qoladi, shuning uchun tiklash qo‘shimcha hisoblash yoki xotira talab qiladi.

## Sanash masalalari va murakkablik

Palindromik bo‘linishlar soni uchun `ways[0]=1` va yaroqli oxirgi bo‘lak bo‘yicha `ways[r]+=ways[l]` ishlatiladi. Bu yerda minimum emas yig‘indi kerak. Bir xil yozilgan bo‘laklar turli kesish joylari bilan farqlanishi mumkin. Palindromik qism ketma-ketliklarning indeks tanlovlari soni uchun `C[l][r]` bo‘sh bo‘lmagan tanlovlar soni deylik. Chekkalar teng bo‘lsa, `C[l+1][r]+C[l][r-1]+1`; farqli bo‘lsa, `C[l+1][r]+C[l][r-1]-C[l+1][r-1]`. Sababi birinchi ikki to‘plamning kesishmasi ichki tanlovlar, teng chekkalarda esa ikkalasi ishlatilgan yangi tanlovlar soni ichki palindromlar soniga bir qo‘shilgan qiymat. Bitta belgi uchun bir, bo‘sh interval uchun nol. Bu formula turli matnlarni emas, indeks tanlovlarini sanaydi. Turli palindromik qism ketma-ketliklar soni murakkabroq: ichkaridagi birinchi va oxirgi teng harflarning joylashuvini hisobga olish kerak. Sonlar tez o‘sadi, shuning uchun masaladagi modulga rioya qilinadi.

LPS uchun `O(n²)` vaqt, ikki o‘lchamli jadval bilan `O(n²)` xotira, optimallashtirilgan dasturda `O(n)` xotira. Minimal bo‘laklar markaz usulida ham `O(n²)` vaqt va `O(n)` xotira. Bir xil harflar eng yomon holatni beradi. Juda katta satrda minimal bo‘linish uchun Eertree series link kabi ilg‘or usullar mavjud, lekin oddiy radius yig‘indisi bu optimallashtirishni bermaydi. Kichik testlar uchun barcha indeks niqoblarini tekshirish LPS oracle, barcha kesishlarni yoki rekursiv bo‘linishlarni sinash esa minimal bo‘lak oracle bo‘ladi.

## Tuzoqlar va olimpiada patternlari

- Qism satr va qism ketma-ketlikni farqlang; ular bir xil javob berishi shart emas.
- `prev` ni eski qiymat bilan yangilang; aks holda diagonal joriy qatorga aylanib ketadi.
- Bo‘sh intervalga nol, bitta belgiga bir qiymat bering.
- Bo‘laklar soni bilan kesishlar sonini aralashtirmang, ayniqsa bo‘sh satrda.
- Sanashda bir xil matn va bir xil indeks tanlovi boshqa obyektlar ekanini unutmang.

Belgilarni o‘chirib palindrom olish yoki minimal qo‘shish masalalarida LPS foydali: minimal o‘chirish va standart minimal qo‘shish soni `n-LPS`. Butun satrni uzluksiz simmetrik bo‘laklarga ajratish so‘ralsa prefiks DP ishlating. Barcha palindromik bo‘linishlarni sanashda minimumni yig‘indiga almashtiring. Agar masalada haqiqiy optimal satrni chiqarish so‘ralsa, uzunlik hisoblash yetarli emas: parent yoki to‘liq DP jadvali orqali yo‘lni tiklash rejalashtirilishi kerak.

## Qadamma-qadam ishlangan misollar

### Misol 1: Qism satr va qism ketma-ketlik farqi

Kirish satri: `bbbab`. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| l | r (yopiq) | Bo‘lak | Pal? | DP qiymati | Izoh |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | b | Ha | 1 | Bitta belgi. |
| 1 | 1 | b | Ha | 1 | Bitta belgi. |
| 2 | 2 | b | Ha | 1 | Bitta belgi. |
| 3 | 3 | a | Ha | 1 | Bitta belgi. |
| 4 | 4 | b | Ha | 1 | Bitta belgi. |
| 0 | 1 | bb | Ha | 2 | Chekkalar teng: ichki optimumga ikki qo‘shamiz. |
| 1 | 2 | bb | Ha | 2 | Chekkalar teng: ichki optimumga ikki qo‘shamiz. |
| 2 | 3 | ba | Yo‘q | 1 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 3 | 4 | ab | Yo‘q | 1 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 0 | 2 | bbb | Ha | 3 | Chekkalar teng: ichki optimumga ikki qo‘shamiz. |
| 1 | 3 | bba | Yo‘q | 2 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 2 | 4 | bab | Ha | 3 | Chekkalar teng: ichki optimumga ikki qo‘shamiz. |
| 0 | 3 | bbba | Yo‘q | 3 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 1 | 4 | bbab | Yo‘q | 3 | Chekkalar teng: ichki optimumga ikki qo‘shamiz. |
| 0 | 4 | bbbab | Yo‘q | 4 | Chekkalar teng: ichki optimumga ikki qo‘shamiz. |
| 0 | 0 | b | Ha | 1 | Prefiks [0,1) uchun minimal bo‘laklar soni; oxirgi palindrom b. |
| 0 | 1 | bb | Ha | 1 | Prefiks [0,2) uchun minimal bo‘laklar soni; oxirgi palindrom bb. |
| 0 | 2 | bbb | Ha | 1 | Prefiks [0,3) uchun minimal bo‘laklar soni; oxirgi palindrom bbb. |
| 3 | 3 | a | Ha | 2 | Prefiks [0,4) uchun minimal bo‘laklar soni; oxirgi palindrom a. |
| 2 | 4 | bab | Ha | 2 | Prefiks [0,5) uchun minimal bo‘laklar soni; oxirgi palindrom bab. |

**Natija:** LPS: 4; minimal bo‘lak: 2. Bitta belgili intervallarda LPS qiymati bir. bb intervalida ikki, bbb intervalida uch. To‘liq satr chekkalari b va b bo‘lib, ichki bba intervalining LPS qiymati ikki; shuning uchun to‘liq javob to‘rt. Optimal ketma-ketlik bbbb, lekin u uzluksiz emas. Minimal bo‘linish esa bb va bab shaklida ikki bo‘lakdan iborat. Bir bo‘lakka ajratib bo‘lmaydi, chunki to‘liq satr palindrom emas. Oxirgi prefiks qatorlarida DP qiymati endi LPS emas, minimal bo‘laklar sonini bildiradi; izoh ustunida farq yozilgan.

### Misol 2: Bo‘linish va ichki interval

Kirish satri: `aabccb`. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| l | r (yopiq) | Bo‘lak | Pal? | DP qiymati | Izoh |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | a | Ha | 1 | Bitta belgi. |
| 1 | 1 | a | Ha | 1 | Bitta belgi. |
| 2 | 2 | b | Ha | 1 | Bitta belgi. |
| 3 | 3 | c | Ha | 1 | Bitta belgi. |
| 4 | 4 | c | Ha | 1 | Bitta belgi. |
| 5 | 5 | b | Ha | 1 | Bitta belgi. |
| 0 | 1 | aa | Ha | 2 | Chekkalar teng: ichki optimumga ikki qo‘shamiz. |
| 1 | 2 | ab | Yo‘q | 1 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 2 | 3 | bc | Yo‘q | 1 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 3 | 4 | cc | Ha | 2 | Chekkalar teng: ichki optimumga ikki qo‘shamiz. |
| 4 | 5 | cb | Yo‘q | 1 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 0 | 2 | aab | Yo‘q | 2 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 1 | 3 | abc | Yo‘q | 1 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 2 | 4 | bcc | Yo‘q | 2 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 3 | 5 | ccb | Yo‘q | 2 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 0 | 3 | aabc | Yo‘q | 2 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 1 | 4 | abcc | Yo‘q | 2 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 2 | 5 | bccb | Ha | 4 | Chekkalar teng: ichki optimumga ikki qo‘shamiz. |
| 0 | 4 | aabcc | Yo‘q | 2 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 1 | 5 | abccb | Yo‘q | 4 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 0 | 5 | aabccb | Yo‘q | 4 | Chekkalar farqli: ikkita kichik interval maksimumi. |
| 0 | 0 | a | Ha | 1 | Prefiks [0,1) uchun minimal bo‘laklar soni; oxirgi palindrom a. |
| 0 | 1 | aa | Ha | 1 | Prefiks [0,2) uchun minimal bo‘laklar soni; oxirgi palindrom aa. |
| 2 | 2 | b | Ha | 2 | Prefiks [0,3) uchun minimal bo‘laklar soni; oxirgi palindrom b. |
| 3 | 3 | c | Ha | 3 | Prefiks [0,4) uchun minimal bo‘laklar soni; oxirgi palindrom c. |
| 3 | 4 | cc | Ha | 3 | Prefiks [0,5) uchun minimal bo‘laklar soni; oxirgi palindrom cc. |
| 2 | 5 | bccb | Ha | 2 | Prefiks [0,6) uchun minimal bo‘laklar soni; oxirgi palindrom bccb. |

**Natija:** LPS: 4; minimal bo‘lak: 2. Birinchi ikki a harfi aa palindromini beradi. Keyingi to‘rt belgi bccb ham palindrom. Butun satrning optimal bo‘linishi aa va bccb bo‘lib, jami ikki bo‘lak. Bir bo‘lak yaroqsiz, chunki chekka belgilar a va b farqli. LPS uchun hamma belgini ishlatib bo‘lmaydi; bccb to‘rt belgili optimal ketma-ketliklardan biri. Jadval qisqa intervallardan boshlanadi; har bir uzun intervalning hisoblashida undan kichik intervallar qiymati oldindan mavjud. Bitta massiv ishlatilsa, aynan shu bog‘lanishni diagonal o‘zgaruvchi saqlab turadi.

