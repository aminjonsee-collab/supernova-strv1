# Qism ketma-ketlik avtomati

## Intuitiv g‘oya va masala

Kitob ichidan ma’lum tartibda kelgan harflarni topmoqchisiz. Birinchi harfni topish uchun sahifani boshidan o‘qiysiz, keyingi harfni esa birinchi topilgan joydan keyin qidirasiz. Eng erta mos joyni tanlash keyingi harflar uchun eng katta imkoniyatni qoldiradi. Agar bitta so‘rov bo‘lsa, matnni bir marta chapdan o‘ngga ko‘zdan kechirish kifoya. Lekin matn o‘zgarmas va minglab turli so‘rovlar keladigan bo‘lsa, har safar butun matnni o‘qish qimmat. Qism ketma-ketlik avtomati (subsequence automaton) oldindan har bir pozitsiyadan har bir harfning navbatdagi uchrashini hisoblaydi. Shunda bir so‘rov faqat namuna belgilarini o‘qish bilan tugaydi.

Masala: uzunligi n bo‘lgan S satri va q ta P namunasi berilgan. Har P uchun u S ning qism ketma-ketligimi, shuni aniqlang. Qism ketma-ketlikda belgilar uzluksiz bo‘lishi shart emas; indekslar qat’iy o‘sadi. Bu KMP yoki Aho–Corasick masalasidan farq qiladi: u algoritmlar uzluksiz qism satrlarni qidiradi. Suffix automaton ham aynan uzluksiz bo‘laklar tilini ifodalaydi. Masalan, `ac` namuna `abc` satrining qism ketma-ketligi, lekin qism satri emas. Ushbu darsdagi avtomat bunday namunani qabul qiladi.

## Holatlar va o‘tishlar

Holat v keyingi belgi qidirilishi mumkin bo‘lgan eng kichik indeksni bildiradi. Boshlang‘ich v=0. Agar oxirgi tanlangan belgi i indeksda bo‘lsa, yangi holat i+1. v=n bo‘lganda hali hech qanday yangi belgini tanlab bo‘lmaydi, ammo bo‘sh davom qabul qilinadi. Har bir v dan c harfi bo‘yicha o‘tish eng kichik i≥v va S[i]=c bo‘lgan indeksni topadi; natija i+1. Agar bunday i bo‘lmasa, o‘tish −1, ya’ni muvaffaqiyatsizlik. Barcha 0..n holatlar qabul qiluvchi, chunki namunani shu joyda tugatish mumkin. −1 yaroqsiz holat, undan keyingi belgilar ham natijani tuzata olmaydi.

Go jadvalini o‘ngdan chapga quramiz. n qatori barcha harflar uchun −1. v qatorida dastlab v+1 qatorini nusxalaymiz; bu S[v] dan boshqa harflarning eng erta uchrashi o‘zgarmaganini bildiradi. S[v] harfi uchun natijani v+1 ga almashtiramiz, chunki uning eng yaqin uchrashi aynan v. Qatorlar mustaqil massiv bo‘lishi kerak. Python da ro‘yxatga tayinlash nusxa yaratmaydi; Java da massiv havolalari bilan ham shu muammo yuz beradi. Nusxa olish xarajati alifbo hajmiga teng. Har qatorda bitta harf qiymati o‘zgaradi, qolganlari nusxalanadi.

```text
go[n][har bir c] = -1
for v = n-1 ... 0:
    go[v] = go[v+1] nusxasi
    go[v][S[v]] = v+1
for P namuna:
    v = 0
    for c in P:
        v = go[v][c]
        if v == -1: break
    return v != -1
```

<details><summary>Jadval va greedy strategiyasining matematik isboti</summary>

Avval jadval to‘g‘riligini v bo‘yicha teskari induksiya bilan isbotlaymiz. v=n holatida hech qanday indeks mavjud emas, barcha o‘tishlar muvaffaqiyatsiz. v+1 qatori to‘g‘ri deb faraz qilaylik. c=S[v] bo‘lsa, qidiruv intervalining eng birinchi indeksi v mos, shuning uchun v+1 holatiga o‘tish to‘g‘ri. c boshqa harf bo‘lsa, v indeksida moslik yo‘q; qidiruv v+1 dan boshlanishi bilan aynan bir xil. Nusxa qilingan o‘tish to‘g‘ri. Demak barcha qatorlar to‘g‘ri.

Endi eng erta mos indeksni tanlashning optimal ekanligini ko‘rsatamiz. Namunaning birinchi k belgisi uchun greedy algoritm topgan oxirgi indeks g_k bo‘lsin. Istalgan yaroqli tanlovning oxirgi indeksi h_k. k=1 da g_1 eng kichik mos indeks, shuning uchun g_1≤h_1. k−1 uchun g≤h deb faraz qilsak, h_k indeksi g_{k−1} dan ham qat’iy keyin va kerakli belgiga teng. Greedy eng kichik shunday indeksni tanlagani sabab g_k≤h_k. Induksiya barcha prefikslarga tegishli. Agar greedy navbatdagi belgi uchun mos indeks topa olmasa, undan kechroq tugagan hech qanday boshqa tanlov ham uni topa olmaydi. Aks holda barcha topilgan indekslar qat’iy o‘suvchi haqiqiy tanlovni tashkil qiladi. Shu sababli avtomat yaroqli namunaning mavjudligini aniq hal qiladi. Bu dalil tanlovni keyingi imkoniyatlarni buzmaydigan eng erta indeksga almashtirish (exchange argument) shaklida ham tushuniladi.

</details>

## Birinchi misol: abcabc satri

Jadvalda holat qiymati tanlangan indeks emas, undan keyingi qidiruv boshlanishi. Shu farqni barcha ustunlarda kuzating. a, b, c alifbosini ko‘rsatamiz, qolgan harflar barcha qatorlarda −1.

| v | a | b | c |
|---:|---:|---:|---:|
| 0 | 1 | 2 | 3 |
| 1 | 4 | 2 | 3 |
| 2 | 4 | 5 | 3 |
| 3 | 4 | 5 | 6 |
| 4 | −1 | 5 | 6 |
| 5 | −1 | −1 | 6 |
| 6 | −1 | −1 | −1 |

`acb` namunasi v=0 dan a orqali 1 ga, c orqali 3 ga, b orqali 5 ga o‘tadi. Tanlangan indekslar 0,2,4. Barcha indekslar o‘suvchi, demak javob YES. `baaa` namunasi b orqali 2 ga, a orqali 4 ga o‘tadi; keyingi a mavjud emas, javob NO. `cc` namunasi 3 va 6 holatlarida tugaydi, aynan n holatida tugash muvaffaqiyatli. Bo‘sh namuna hech qanday o‘tish qilmaydi, boshlang‘ich 0 holatda qabul qilinadi.

## Ikkinchi misol: siyrak pozitsiyalar usuli

Alifbo juda katta yoki matn uzun bo‘lsa, har indeks uchun barcha harflar jadvali qimmat. Buning o‘rniga har harf uchun uning uchragan indekslari ro‘yxatini saqlaymiz. S=`banana` uchun a=[1,3,5], b=[0], n=[2,4]. P=`ana` so‘rovini ko‘rib chiqamiz. Har safar saralangan ro‘yxatdan v dan kichik bo‘lmagan birinchi indeksni ikkilik qidiruv (binary search, lower bound) bilan topamiz. Bu indeksdan keyingi holatga o‘tamiz. Jadval bilan bir xil greedy yo‘lni olamiz, faqat o‘tishni oldindan barcha v uchun saqlamaymiz.

| Qadam | Belgi | Eski v | Ro‘yxat | Tanlangan indeks | Yangi v |
|---|---|---:|---|---:|---:|
| 1 | a | 0 | 1,3,5 | 1 | 2 |
| 2 | n | 2 | 2,4 | 2 | 3 |
| 3 | a | 3 | 1,3,5 | 3 | 4 |

Natija YES. `nnn` so‘rovida n indekslari 2 va 4 tanlanadi, uchinchi n yo‘q. Ikkilik qidiruv ro‘yxat oxirini qaytarsa, bu indeksga murojaat qilish mumkin emas. Java da lower bound ni ikki chegara bilan yozamiz: l=0, r=size, yarim ochiq qidiruv. Python da bisect_left aynan shu vazifani bajaradi. `bisect_right` dan foydalanish faqat holatni oxirgi tanlangan indeks sifatida belgilasak mos bo‘lardi. Bizning v keyingi ruxsat etilgan indeks, shu sabab left to‘g‘ri.

## Murakkablik va qo‘llanishlar

To‘liq avtomat qurilishi O(nσ+σ), xotira O((n+1)σ). q so‘rovning umumiy belgilar soni L bo‘lsa, javoblar O(L+q) vaqt. Pozitsiyalar usulida qurish O(n+σ), xotira O(n+σ), har belgi uchun O(log(n+1)) qidiruv. Matn uzunligi bir million va alifbo 26 bo‘lsa, Java int jadvalining faqat kataklari taxminan 104 million bayt egallaydi, qator obyektlari bundan tashqari. Pozitsiyalar usuli ancha kam xotira talab qiladi, biroq Java da Integer obyektlari ham xarajatga ega; juda katta masalada primitive massivlardan foydalanish mumkin. Python to‘liq jadvalida ro‘yxat havolalari va obyekt xarajatlarini ham hisobga olish kerak.

Bitta so‘rov uchun oddiy ikki ko‘rsatkich O(n+|P|) vaqt va doimiy yordamchi xotira bilan yetarli. Ko‘p qisqa so‘rovda to‘liq avtomat ko‘pincha qulay, katta alifboda yoki xotira cheklanganida siyrak variant afzal. Dinamik satrda belgilar o‘zgarsa, butun go jadvalini qayta qurish qimmat. Har harf uchun tartibli indekslar to‘plami saqlansa, bitta yangilashda eski harfdan indeksni o‘chirib yangi harfga qo‘shish mumkin. Java TreeSet ceiling amali orqali keyingi indeks topiladi. Python standart ro‘yxatida o‘rtadan kiritish chiziqli, shuning uchun yangilashlar ko‘p bo‘lsa boshqa tuzilma tanlash kerak.

## Tuzoqlar va olimpiada patternlari

- **Tuzoq 1.** Go qatorini nusxalamay havola bilan saqlash. Keyingi o‘zgarish oldingi barcha qatorlarni buzadi.
- **Tuzoq 2.** O‘tish natijasini i deb olish, keyingi safar aynan shu indeksdan yana foydalanish. Qat’iy o‘sish uchun i+1 kerak.
- **Tuzoq 3.** −1 holatida keyingi o‘tishni bajarish. Python manfiy indeksni oxirdan o‘qishi mumkin.
- **Tuzoq 4.** n holatini muvaffaqiyatsiz deb belgilash. Namuna aynan oxirgi belgida tugashi yaroqli.
- **Tuzoq 5.** Qism satr va qism ketma-ketlikni chalkashtirish, yoki bir xil satrni har so‘rov uchun qayta to‘liq skanerlash.

Olimpiada patternlari: bir matnga ko‘p tartibli tanlov so‘rovi; ketma-ketlikning eng erta tugash pozitsiyasi; eng qisqa prefiks ichida namunani topish; satrni takroriy bloklar sifatida ishlatib uzoq namunani hosil qilish. Oxirgi variantda go muvaffaqiyatsiz bo‘lganda yangi nusxaga o‘tish va nusxalar sonini sanash mumkin, ammo harf asl S da umuman bo‘lmasa yechim yo‘q. Bu avtomat ustida DP qilish ham mumkin: v dan boshlanadigan turli davomlar sonini hisoblasak, har bir birinchi harf uchun bitta kanonik eng erta o‘tish mavjud. O‘tishlar v ni qat’iy oshiradi, shuning uchun DAG hosil bo‘ladi. Shu xususiyat noyob qism ketma-ketliklarni sanash va leksikografik tanlashga olib keladi.

## Amaliy tekshirish

Birinchi dastur zich jadval, ikkinchisi pozitsiyalar ro‘yxati bilan ishlaydi. Kirishda birinchi qator S, ikkinchi qator q, keyingi q qator namunalardir. Har javob alohida YES yoki NO. Laboratoriyada jadvalni va so‘rovning o‘tishlarini kuzating. Mustaqil oracle uchun matnni oddiy chapdan o‘ngga skanerlang; juda kichik matnda barcha indeks tanlovlarini ham hosil qilib tekshirish mumkin. Bo‘sh S, bo‘sh P, faqat bir xil harflar, namuna matndan uzun bo‘lishi va matnda yo‘q harflarni alohida sinang. Bir xil so‘rovni bir necha marta berish natijani o‘zgartirmasligi kerak, chunki avtomat statik va har safar v noldan boshlanadi.

## Avtomat ustida DP: noyob davomlar va k-chi natija

Oldingi darsdagi noyob qism ketma-ketliklarni sanashni avtomat orqali ham bajarish mumkin. A[v] holatdan hosil qilinadigan turli davomlar soni, bo‘sh davom ham kirsin. Har qanday bo‘sh bo‘lmagan davomning birinchi belgisi c yagona. Agar go[v][c] mavjud bo‘lsa, eng erta uchrashdan keyingi har qanday davomni c bilan birlashtirish yaroqli. Greedy isbotiga ko‘ra keyinroq uchrashdan foydalanish yangi yozilish yaratmaydi: o‘sha yozilish eng erta uchrashdan ham hosil bo‘ladi. Turli c bilan boshlanuvchi davomlar o‘zaro kesishmaydi. Demak A[v]=1+sum(A[go[v][c]]) (mavjud o‘tishlar bo‘yicha). O‘tish holatni qat’iy oshiradi, shu sabab v=n dan nolga qarab hisoblash mumkin. A[n]=1. Natija A[0]−1. Qat’iy alifboda O(nσ) vaqt va O(nσ) jadval xotirasi, avvalgi last usuli esa faqat hisob soni kerak bo‘lsa ancha tejamkor.

| v | S[v:] | A[v] |
|---:|---|---:|
| 3 | ε | 1 |
| 2 | a | 2 |
| 1 | ba | 4 |
| 0 | aba | 7 |

Leksikografik k-chi turli qism ketma-ketlikni topishda ushbu A qiymatlari juda foydali. Har holatda harflarni kichikdan kattaga ko‘rib chiqamiz. Har c blokining hajmi A[go[v][c]], chunki c ning o‘zi ham (bo‘sh davom bilan) shu blokka kiradi. Agar k blokdan katta bo‘lsa, butun blok hajmini ayirib keyingi harfga o‘tamiz. Aks holda c ni chiqarib, k=1 bo‘lsa javob shu yerda tugaydi; k dan birni ayirib keyingi holatga o‘tamiz. Bu usul suffiks avtomatida k-chi substring topishga o‘xshaydi, lekin holatlar endpos sinflari emas, keyingi indekslardir. K katta bo‘lganda sanash uchun modul ishlatib bo‘lmaydi: modular qoldiq blok hajmidan kichik bo‘lishi mumkin. Uning o‘rniga A ni k gacha to‘yingan hisoblash (saturating arithmetic) bilan saqlang. Agar haqiqiy son k dan katta bo‘lsa, bizga uning aniq qiymati kerak emas. Faqat taqqoslash va tashlab o‘tish to‘g‘ri ishlashi kerak.

Bitta qism ketma-ketlik uchun eng qisqa qamrovchi interval so‘ralganida eng erta global tugash eng qisqa interval bo‘lishi shart emas. Masalan `abxxxxab` satrida `ab` uchun bir nechta optimal interval bor, `axxxxxbcabc` satrida `abc` ning eng erta tugashi uzunroq interval, keyingi `abc` esa qisqaroq. Shu sabab barcha mos boshlanishlar yoki teskari qidiruv bilan intervallarni siqish kerak. Oddiy subsequence automaton so‘rovi faqat mavjudlikni yoki eng erta tugashni hal qiladi. Masala shartidagi maqsadni to‘g‘ri aniqlash algoritm tanlashning asosiy bosqichidir. Laboratoriyada bir xil P ni turli v dan boshlab qo‘lda sinab ko‘ring va natijaning qanday o‘zgarishini kuzating.
