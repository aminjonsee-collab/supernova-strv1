# Klassik Booth algoritmi — minimal siklik siljish

## Maqsad va intuitiv g‘oya

Sizga aylana shaklida joylashtirilgan harflar berilgan deb tasavvur qiling. Aylanada tabiiy boshlanish nuqtasi yo‘q: istalgan harfdan boshlab hamma harfni soat yo‘nalishida o‘qish mumkin. Masalan, bilaguzukda yozilgan harflarni boshqa joydan o‘qish yangi chiziqli satr beradi, lekin bilaguzuk o‘zgarmaydi. Ikki bilaguzuk bir xil ekanini bilish uchun barcha boshlanishlarni solishtirish qimmatga tushishi mumkin. Har bir aylanani leksikografik eng kichik ko‘rinishga keltirsak, ikkita oddiy satrni taqqoslash kifoya. Bunday vakil kanonik rotatsiya (canonical rotation) deyiladi. Bu masala nafaqat aylanalarda, balki siklik grafik yo‘llari, takrorlanuvchi naqshlar va davriy ma’lumotlar bilan ishlashda ham uchraydi.

Booth algoritmi har bir nomzodni boshidan tekshirmaydi. KMP darsidagi xos chegara (proper border) tushunchasidan foydalanib, avval mos kelgan belgilar haqida ma’lumotni saqlaydi. Yangi belgi kichikroq bo‘lib chiqsa, shu belgi bilan tugaydigan moslik yangi istiqbolli boshlanishni ko‘rsatadi. Kattaroq bo‘lib chiqsa, ushbu boshlanish yaroqsiz deb chiqariladi. Ko‘pincha birgina taqqoslash butun bir nomzodlar guruhini yo‘qqa chiqaradi. Ushbu darsda ikki xil chiziqli yechimni ajratamiz: avvalgi ikki nomzodli algoritm va klassik failure jadvaliga asoslangan Booth. Ular bir xil natija qaytaradi, lekin ichki invariantlari boshqa. Kodlarni bir-biriga aralashtirib yubormaslik kerak.

## Ta’riflar va indekslar

Uzunligi n bo‘lgan s satrining k-rotatsiyasi R(k)=s[k:n]+s[0:k], bunda k nol bilan n−1 orasida. Leksikografik tartibda ikki teng uzunlikdagi satrning birinchi farqli belgisi natijani belgilaydi. Farq bo‘lmasa ikkala rotatsiya teng. Masala R(k) qiymatlari orasidan eng kichigini olish; agar indeks ham so‘ralsa eng kichik optimal indeks kabi qo‘shimcha talabni shartdan o‘qing. Bizning dasturlarimiz satrni chiqaradi. Bo‘sh satrni bo‘sh natija deb qabul qilamiz. Alifbo kichik lotin harflari, shu sabab Java va Python tartibi bir xil. Unicode belgilaridagi kod birligi masalasi bu yerda aralashmaydi.

Ikki nusxa t=s+s yaratamiz. Har bir rotatsiya t ning k dan boshlanadigan n uzunlikdagi bo‘lagi bo‘ladi. Modulo bilan har safar indeksni o‘rash o‘rniga oddiy ketma-ket intervaldan foydalanamiz. Barcha boshlanishlarni t ichida ko‘rish mumkinligi har birini alohida nusxalash kerakligini anglatmaydi. Masalan, uzunligi yuz ming bo‘lgan satr uchun barcha rotatsiyalarni ro‘yxatga qo‘yish o‘n milliard belgilik ma’lumot yaratishi mumkin. Hatto ularni ketma-ket yaratsak ham vaqt kvadratik bo‘ladi. Ikki nusxa esa faqat ikki yuz ming belgi talab qiladi.

## Ikki nomzodli yechim

Ikkita turli boshlanish i va j ni tutamiz. Ularning mos kelgan prefiksi uzunligi h. t[i+h] va t[j+h] farqlansa, katta belgiga ega nomzod yutqazadi. Masalan, birinchi nomzod yutqazsa, i dan i+h gacha bo‘lgan barcha boshlanishlar ham rad etiladi. i ni h+1 ga oshiramiz. Agar ikki ko‘rsatkich bir joyga tushib qolsa, bittasini oldinga suramiz. Mos belgilar bo‘lganda h ni oshiramiz. Bir nomzod n ga yetganda yoki n belgi to‘liq mos kelganda qolgan kichik indeks natija uchun yetarli. Bu usul avvalgi arxivdagi booth dasturida saqlangan.

<details><summary>Nomzodlar blokini chiqarish isboti</summary>

Faraz qilaylik, i va j dan boshlangan bo‘laklarning dastlabki h belgisi teng, keyingi belgida i tomoni kattaroq. Har qanday d nol bilan h orasida bo‘lsa, i+d va j+d dan boshlangan rotatsiyalar dastlabki h−d belgida teng bo‘ladi. Keyingi taqqoslash yana o‘sha katta va kichik belgilarni uchratadi. Shunday qilib i+d nomzodi j+d dan qat’iy katta. Ikki nusxali tasvirda j+d asl uzunlikdan chiqsa, uning ekvivalentini modulo n orqali olish mumkin. Qat’iy katta rotatsiya global minimum bo‘la olmaydi. Demak chiqarilgan blokda optimal boshlanish yo‘q. Algoritm har safar faqat bunday isbotlangan bloklarni chiqaradi va qolgan eng kichik qiymatni saqlaydi. Agar ikkita rotatsiya n belgida teng bo‘lsa, ular bir xil aylana bo‘ylab o‘qilgan davriy so‘zning vakillari; tekshirilmagan boshlanishlarning barchasi oldingi chiqarishlar bilan qamrab olinadi yoki shu davr orqali allaqachon ko‘rilgan nomzodga mos keladi. Shu tufayli tenglikda to‘xtash mumkin.

Murakkablik uchun mos kelgan h ta belgi va undan keyingi bitta farqni keyingi h+1 qadamli surilishga yuklaymiz. i va j kamaymaydi, har birining umumiy siljishi chiziqli. Oxirida farqsiz eng ko‘pi n ta taqqoslash qoladi. Shunday qilib jami taqqoslashlar soni O(n). Ikki nusxa uchun O(n) yordamchi xotira ishlatiladi, modulo orqali ikki nusxani yaratmaslik ham mumkin.

</details>

## Klassik Booth: failure jadvali

Klassik usulda k hozirgi nomzod, j navbatdagi o‘qilayotgan belgi, f esa nomzodning chegaralar jadvali. f[q] nomzodning q+1 uzunlikdagi prefiksining eng uzun xos chegarasi oxirgi indeksini beradi. Bo‘sh chegara uchun qiymat −1. Bu oddiy prefiks funksiyasidan bitta kichik: f[q]=pi[q]−1, lekin jadval o‘zgaruvchi nomzodga nisbatan saqlanadi. Barcha qiymatlar dastlab −1. j ni birdan ikki nusxaning oxirigacha yuritamiz. i=f[j−k−1] yordamida davom ettirilishi mumkin bo‘lgan eng uzun chegarani topamiz. Agar navbatdagi belgi chegaraning davomiga mos kelmasa, i=f[i] bilan kichikroq chegaraga o‘tamiz.

Muhim qo‘shimcha qadam: agar t[j] taqqoslanayotgan t[k+i+1] dan kichik bo‘lsa, mos chegarani tugatgan suffiks j−i−1 indeksdan boshlanadi. Shu indeks yangi k bo‘ladi. Agar i bo‘sh chegaraga yetgan bo‘lsa, faqat t[j] bilan t[k] taqqoslanadi, kichik bo‘lsa k=j. Endi jadvalning j−k katagi yoziladi. Mos belgi topilganda i+1, mos kelmaganda −1. Eski jadvalning mos chegaragacha bo‘lgan prefiksi yangi nomzod uchun ham to‘g‘ri qoladi, chunki yangi nomzod avvalgi prefiks bilan shu uzunlikda teng boshlangan. Bu o‘zgaruvchi boshlanishli KMP kabi ishlaydi.

```text
k = 0; f[] = -1
for j = 1 ... 2*n-1:
    i = f[j-k-1]
    while i != -1 and t[j] != t[k+i+1]:
        if t[j] < t[k+i+1]: k = j-i-1
        i = f[i]
    if t[j] != t[k+i+1]:
        if t[j] < t[k+i+1]: k = j
        f[j-k] = -1
    else: f[j-k] = i+1
return t[k:k+n]
```

<details><summary>Chegara zanjiri invariantining asoslanishi</summary>

Ko‘rilgan prefiks ichida hozirgi nomzod bilan hali qat’iy yutqazmagan keyingi boshlanishlar aynan uning ko‘rilgan bo‘lagi bilan to‘liq mos kelgan suffikslardir. Ularning moslik uzunliklari xos chegaralar zanjirini tashkil qiladi. Yangi belgida avval eng uzun chegara tekshiriladi, chunki u eng erta keyingi nomzodga mos keladi. Teng bo‘lganda chegaraning uzayishi yoziladi; qisqaroq mumkin bo‘lgan chegaralar yangi eng uzun chegaraning chegaralari bo‘lib qoladi. Kattaroq yangi belgi bilan tugagan alternativ boshlanish minimumdan chiqadi. Kichikroq yangi belgi bilan tugagan alternativ boshlanish esa oldingi nomzodni chiqaradi. Bundan keyin faqat qolgan chegaralar orqali tenglik yoki kichikroq nomzod qidiriladi. Shuning uchun f bo‘ylab yurish barcha hali raqobatlashishi mumkin bo‘lgan boshlanishlarni ifodalaydi; mos bo‘lmagan boshlanishlar avvalroq birinchi farqli belgida chiqarilgan. Induksiya j ning har bir qadamida invariantni saqlaydi. To‘liq ikki nusxa o‘qilganda har bir asl boshlanishning kamida n ta belgisi mavjud; agar u minimumdan qat’iy katta bo‘lsa, birinchi farqda yo‘q qilingan. Qolgan teng nomzodlar bir xil rotatsiyani beradi.

Vaqt isboti uchun j ning har ortishi yangi belgi uchun bitta qadamligini ko‘ramiz. Chegara uzunligi faqat bittaga uzayadi, failure bo‘ylab qaytish esa uni kamida bittaga kamaytiradi. Nomzodning o‘zgarishida saqlanadigan chegara avvalgi mos prefiksdan olinadi, yangidan katta chegarani qurish yo‘q. Demak barcha qaytishlar soni barcha uzayishlardan ko‘p emas, jami vaqt O(n). f va t chiziqli xotira talab qiladi. Ushbu isbotda eng muhim faraz erta qaytmaslik va taqqoslashni to‘liq bajarishdir.

</details>

## Birinchi qo‘lda misol: baca

| k | Rotatsiya | Qaror |
|---:|---|---|
| 0 | baca | Boshlang‘ich |
| 1 | acab | Birinchi belgi a kichik |
| 2 | caba | Birinchi belgi c katta |
| 3 | abac | a teng, b kichik |

Ikki nomzodli usulda dastlab b va a taqqoslanib nol tashlanadi. So‘ng a va c taqqoslanib ikki tashlanadi. Bir va uch indekslaridagi a lar teng, keyingi c va b farqli. Demak bir indeks ham optimal emas, uch qoladi. Klassik algoritm ham shu minimumni failure chegaralari orqali aniqlaydi. Natija abac, boshlanish uchinchi nol asosli indeks. Jadvaldagi barcha rotatsiyalar o‘quv uchun; optimal kod ularni saqlamaydi.

## Ikkinchi qo‘lda misol: aaba

| j | Belgi | k (qadamdan keyin) | Izoh |
|---:|---|---:|---|
| 1 | a | 0 | Chegara uzunligi bir |
| 2 | b | 0 | Kichikroq chegara topilmaydi |
| 3 | a | 0 | Yangi chegara |
| 4 | a | 0 | Chegara uzaydi |
| 5 | a | 3 | b o‘rniga a, yangi boshlanish |
| 6 | b | 3 | Moslik yo‘q, jadval yangilanadi |
| 7 | a | 3 | Oxirgi belgi |

Bu misol juda muhim: dastlabki aab prefiksi yaxshi ko‘rinsa ham, keyinroq aaab rotatsiyasi topiladi. Klassik Boothning dastlab chop etilgan erta chiqish sharti va keyingi tuzatishining ham kontrmisollari ma’lum. Shu sababli kodda j−k asosida erta chiqish yo‘q. Muallifning [izoh sahifasi](https://www.cs.ubc.ca/~ksbooth/PUB/LCS.shtml) ushbu muammoni tushuntiradi. alfa va aaba kabi satrlarni maxsus sinovlar qatoriga qo‘shdik.

## Amaliy kengaytmalar

Aylanma tenglik masalasida uzunliklar avval tekshiriladi. Teng bo‘lsa ikkala satrning kanonik rotatsiyasi olinadi. Bir xil natija ularning aylana bo‘yicha tengligini bildiradi: chunki har biri asl aylananing rotatsiyasi, teng vakildan teskari rotatsiya qilib birini ikkinchisiga olib o‘tish mumkin. Aksincha, agar satrlar rotatsiya orqali teng bo‘lsa, rotatsiyalar to‘plami bir xil, demak minimal vakil ham bir xil. Faqat tenglik kerak bo‘lsa KMP bilan ikkinchi satrni birinchining ikki nusxasida qidirish ham yetarli. Ko‘p aylanalarni guruhlashda esa kanonik vakilni hisoblash ancha qulay, chunki guruhlashni hash map yoki saralash yordamida bajarish mumkin.

Akslantirish ham ruxsat etilgan bilaguzukda asl satr va teskari satr uchun alohida minimal rotatsiyani hisoblab, ikkalasidan kichigini tanlaymiz. Bu faqat shartda aylantirish bilan birga oyna akslantirishga ruxsat berilganda to‘g‘ri. Minimal va maksimal rotatsiya masalalari o‘xshash, lekin barcha leksikografik taqqoslashlarni bir xil yo‘nalishda o‘zgartirish zarur. Teng optimal indekslar sonini bilish uchun minimal blokning davrini hisoblash mumkin. Agar eng kichik to‘liq davr p va n p ga bo‘linsa, aynan n/p rotatsiya bir xil minimal qiymatga ega. Noto‘liq davr bu formula uchun ishlamaydi.

## Tuzoqlar va olimpiada patternlari

- Tuzoq: ikki nusxada n dan uzun bo‘lakni natija sifatida chiqarish. Natija aynan n belgilik bo‘lishi shart, aks holda kanonik vakil xato.
- Tuzoq: f qiymatini pi bilan bir xil deb o‘ylash. Bo‘sh chegara −1, chegaraning uzunligi esa f+1. Indekslar noto‘g‘ri bo‘lsa manfiy indeks Python da yashirin xato beradi.
- Tuzoq: eski n bo‘yicha erta chiqishni ishlatish. Ayniqsa aaba kabi misollar bilan tekshiring.
- Tuzoq: nomzodlar teng bo‘lganda ikkisini birdan tashlab yuborish. Davriy so‘zda tenglik odatiy, kamida bitta vakil qolishi kerak.
- Tuzoq: barcha rotatsiyalarni saralash. Bu kichik brute force uchun yaxshi, katta kirishda xotira va vaqt muammosi paydo bo‘ladi.

Olimpiada patterni: aylana bo‘ylab o‘qilgan belgilar uchun eng kichik nomni topish talab qilinsa, minimal rotatsiya izlang. Pattern: ko‘p aylana obyektlarini tenglik bo‘yicha guruhlashda kanonik vakil kerak. Pattern: soat yo‘nalishi hamda teskari yo‘nalish teng sanalsa ikkita vakilni taqqoslang. Pattern: takrorlanuvchi blokning eng kichik tasviri so‘ralsa davr va rotatsiyani alohida aniqlang. Bu belgilarning hech biri avtomatik ravishda suffiks massiv qurish kerakligini anglatmaydi, chunki Booth ancha sodda chiziqli yechim beradi.

## Mashqlar va tekshiruv strategiyasi

Avval uzunligi bir bo‘lgan satr, bir xil harflar, qat’iy o‘suvchi va qat’iy kamayuvchi satrlarni qo‘lda tekshiring. Keyin ikkilik alifbodagi barcha kichik satrlarni hosil qilib, ikki nusxadan n ta bo‘lak olish orqali etalon javob yarating. Klassik usulni ham ikki nomzodli usulni ham etalon bilan solishtiring. Natija asl satr bilan bir xil uzunlikda va uning rotatsiyalaridan biri ekanini ham tekshiring. Faqat ikkita tez dastur natijasi bir xil bo‘lishi yetarli emas: ular bir xil chegaraviy xatoga ega bo‘lishi mumkin. Mustaqil sodda oracle shu sabab zarur. Katta davriy testlar chiziqli algoritmning amaliy xulqini ko‘rsatadi. Laboratoriyada jadvalning i va k ustunlarini kuzating; qaysi birinchi farq yangi nomzodga olib kelganini o‘zingiz tushuntirishga urining. So‘ng ikki nomzodli variantda aynan qaysi boshlanishlar chiqarilganini qog‘ozda belgilab chiqing. Shu ikki xil invariantni tushunganingizdan keyin shablonni yodlashga ehtiyoj kamayadi.
