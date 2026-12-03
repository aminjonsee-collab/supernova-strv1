# Trie ustida DP va o‘yinlar

## Intuitiv g‘oya

Ikki o‘yinchi navbatma-navbat so‘zning oxiriga bitta harf qo‘shadi. Har yangi satr lug‘atdagi hech bo‘lmasa bitta so‘zning prefiksi bo‘lishi shart. Yurish qila olmagan o‘yinchi yutqazadi. Bu o‘yin oddiy satr ustida o‘ynalayotgandek tuyuladi, lekin aslida har bir yurish trie qirrasi orqali bir pog‘ona pastga o‘tishdir. O‘yinchi barcha davomlarni tekshirishga majbur emas: raqibni yutqazadigan holatga olib boradigan hech bo‘lmasa bitta qirra mavjudligini bilish kifoya. Daraxtdagi har tugun joriy prefiksni va keyingi o‘yinchi uchun mumkin bo‘lgan davomlarni ifodalaydi. Daraxt chuqurligi ortib borgani sababli o‘yin tugashi kafolatlangan.

Tasavvur qiling, yo‘laklar tarmog‘ida ikki kishi navbat bilan keyingi xonani tanlaydi. Orqaga qaytish yo‘q. Oxirgi xonaga kirgan kishi yutadi, chunki navbatdagi odamga yo‘l qolmaydi. Bargdan ildizgacha natijalarni belgilasak, har bir xonada optimal qarorni bilamiz. Ushbu usul dinamik dasturlash (dynamic programming), ya’ni katta holatning javobini kichik holatlar javobidan hisoblashdir. Bir nechta token mustaqil ravishda bir xil yoki turli daraxtlarda yursa, oddiy yutuq qiymatining o‘zi yetarli bo‘lmaydi; Grundy sonlari va XOR orqali kombinatsiyalangan holatni baholaymiz.

## Holat va o‘yin qoidalari

Normal yakun (normal play) qoidasi: yura olmagan o‘yinchi yutqazadi. Har ikki o‘yinchi uchun yurishlar bir xil, yashirin ma’lumot va tasodif yo‘q. `win[v]` navbati kelgan o‘yinchi v tugunda optimal o‘ynasa yutishi mumkinligini bildiradi. Barg uchun qiymat yolg‘on. Terminal belgi ushbu modelda o‘yin tugashini bildirmaydi; so‘z lug‘atda bo‘lsa ham uning davomlari mavjud bo‘lsa yurish davom etadi. Masalada terminalda majburiy to‘xtash sharti bo‘lsa, terminal tugunni barg kabi ko‘rib qoidani o‘zgartirish lozim. Qoidalar farqi kichik tuyuladi, ammo javobni butunlay o‘zgartirishi mumkin.

O‘tish formulasi: win[v] = OR(not win[u]) barcha farzand u lar bo‘yicha. Agar hech bo‘lmasa bitta farzand raqib uchun yutqazadigan bo‘lsa, joriy o‘yinchi uni tanlaydi. Aks holda har qanday qadam raqibni yutadigan holatga olib boradi. Bo‘sh OR yolg‘on bo‘ladi, bu barg holatiga mos. Trie tugunlari ota oldin, farzand keyin yaratiladigan tartibda indekslanadi. Shu sabab teskari indekslar bo‘yicha yurish postorder, ya’ni farzandlar avval hisoblanadigan tartib vazifasini bajaradi. Umumiy grafda indekslar har doim bu xususiyatga ega emas; topologik tartibni alohida qurish kerak bo‘ladi.

## Grundy soni va bir nechta token

Bir holatning Grundy soni (Sprague–Grundy number) barcha keyingi holatlar Grundy qiymatlarining mex qiymatidir. Mex (minimum excluded) to‘plamda mavjud bo‘lmagan eng kichik manfiy bo‘lmagan butun son. Masalan, mex({0,2,3}) = 1, mex({1,2}) = 0, mex(bo‘sh to‘plam) = 0. Shundan `g[v]=0` aynan yutqazadigan holatga mos kelishi kelib chiqadi: agar farzandlar orasida nol bo‘lmasa, mex nol; nol bo‘lsa, mex musbat. Oddiy win DP ushbu xossaning faqat mantiqiy shaklidir.

Mustaqil tokenlar o‘yinida bir yurishda aynan bitta token bir qirra bo‘ylab siljiydi. Tokenlar bir-birini bloklamaydi, qirralar ishlatilganidan keyin yo‘qolmaydi, hatto bir xil tugunda ikki token turishi mumkin. Umumiy Grundy bahosi alohida tokenlar sonlarining bitli XOR yig‘indisi. XOR nol bo‘lsa yutqazish, aks holda yutish mumkin. Bu oddiy sonlar yig‘indisi emas. Masalan, ikkita qiymat bir bo‘lsa, har ikkala token alohida yutuqli, lekin umumiy holat yutqazadi. Birinchi o‘yinchi bittasini nolga tushiradi, raqib ikkinchisini nolga tushiradi va keyingi yurish qolmaydi.

```text
for v = V-1 .. 0:
    win[v] = any(not win[u] for child u)
    g[v] = mex({g[u] for child u})
answer = XOR(g[token] for each token)
```

## Birinchi misol: teskari DP

Lug‘at `a`, `ab`, `ac`, `b` dan iborat. Ildiz nol; a, ab, ac, b tugunlari tartib bilan bir, ikki, uch, to‘rt indekslarini olsin. Terminal bo‘lsa ham a da ikkita yurish bor.

| Tartib | Tugun | Farzand g | mex | win |
| --- | --- | --- | --- | --- |
| 1 | b | ∅ | 0 | LOSE |
| 2 | ac | ∅ | 0 | LOSE |
| 3 | ab | ∅ | 0 | LOSE |
| 4 | a | 0,0 | 1 | WIN |
| 5 | ε | 1,0 | 2 | WIN |

Ildizdagi o‘yinchi b ni tanlasa, raqibning yurishi qolmaydi. a ni tanlash esa raqibga ab yoki ac orqali o‘yinni tugatish imkonini beradi. Demak b optimal qaror. Grundy qiymati ikki bo‘lishining sababi ildizdan nol va bir qiymatli holatlarga o‘tish mumkinligi. Barcha Grundy sonlarini hisoblash faqat kim yutishini emas, keyin boshqa mustaqil o‘yin bilan birlashtirganda nimani tanlashni ham bilishga yordam beradi.

## Ikkinchi misol: XOR bilan tanlov

O‘sha daraxtda bir token ildizda, boshqasi a tugunida turgan bo‘lsin. Birinchi qiymat ikki, ikkinchisi bir. XOR natijasi uch. Yutuqli yurish topish uchun mumkin bo‘lgan davomlarning XORini tekshiramiz.

| Birinchi token | Ikkinchi token | Grundy jufti | XOR | Izoh |
| --- | --- | --- | --- | --- |
| ε | a | 2,1 | 3 | boshlanish |
| a | a | 1,1 | 0 | optimal yurish |
| b | a | 0,1 | 1 | raqib yutishi mumkin |
| ε | ab | 2,0 | 2 | raqib yutishi mumkin |
| a | ac | 1,0 | 1 | nolli holatdan raqibning yurishi |
| ab | ac | 0,0 | 0 | qolgan tokenni tugatish |

Ildizdagi tokenni a ga olib borish eng yaxshi qaror. Ikkinchi o‘yinchi qaysi tokenni bargga olib bormasin, birinchi o‘yinchi qolganini bargga olib boradi. Tokenlarning bir tugunda uchrashishi ushbu misolda ruxsat etilgan. Agar shartda to‘qnashish taqiqlangan bo‘lsa, o‘yinlar mustaqil emas va XOR formulasi ishlamasligi mumkin.

## Matematik isbot

<details><summary>Win, mex va XOR invariantlari</summary>

Daraxt balandligi bo‘yicha induksiya qilamiz. Balandligi nol tugunda yurish yo‘q, demak win yolg‘on va mex bo‘sh to‘plam uchun nol. Faraz qilamiz, barcha kichik balandlikdagi tugunlar to‘g‘ri hisoblangan. Joriy tugun uchun yutqazuvchi farzand bo‘lsa, u yerga borish raqibning optimal strategiyasiga qaramay g‘alabani ta’minlaydi. Bunday farzand bo‘lmasa barcha yurishlardan keyin raqib yuta oladi. Bu win formulasini isbotlaydi. Mex ta’rifiga ko‘ra nol farzandlarda bo‘lmasa g nol; bo‘lsa g musbat. Shunday qilib Grundy va win ning nolligi ekvivalent.

Endi mustaqil tokenlar uchun X barcha Grundy qiymatlarining XORi bo‘lsin. X nol bo‘lsa, har qanday yurish bir qiymatni boshqa qiymatga o‘zgartiradi. Mex ta’rifidan g[v] hech bir farzandning g qiymatiga teng emas. Demak yangi XOR avvalgi qiymat bilan yangi qiymatning XORiga teng va noldan farqli. Agar X musbat bo‘lsa, X ning eng katta bir bitini olamiz. Shu bitda kamida bitta tokenning g qiymati bir bo‘ladi. Uning qiymatini g XOR X ga o‘zgartirsak, eng yuqori farqli bit nol bo‘ladi va yangi qiymat eskisidan kichik. Mex ta’rifiga ko‘ra g dan kichik barcha manfiy bo‘lmagan sonlar farzandlar to‘plamida mavjud. Demak kerakli yurish mavjud va yangi umumiy XOR nolga aylanadi. O‘yin chekli bo‘lgani uchun bu ikki xossa optimal strategiyani isbotlaydi.

</details>

## Murakkablik va DP ning boshqa shakllari

Daraxtda qirralar soni V minus birga teng. Oddiy win uchun barcha qirralar bir marta ko‘riladi, vaqt O(V), xotira O(V). Grundy qiymati farzandlar sonidan oshmaydi: d ta qiymat orasida nol dan d gacha kamida bittasi yo‘q. Qat’iy alifboda mex uchun kichik mantiqiy massiv yetadi. Har tugunga alohida katta massiv ajratish o‘rniga uning farzand soniga mos belgilash yoki qayta ishlatiladigan kichik massiv tanlash mumkin. Tokenlarni prefiks bo‘yicha topish O(Q) vaqt oladi. Java dasturida int yetarli, chunki Grundy soni kichik alifbo bilan chegaralangan; Python da set orqali mex sodda yoziladi.

O‘yin bo‘lmagan DP masalalarida ham postorder foydali. Masalan, har terminal qiymati berilgan bo‘lsa, subtree bo‘yicha maksimal qiymat `best[v]=max(endValue[v], max(best[u]))` tarzida olinadi. Prefiksli so‘zlar soni ham terminal chastotasi va farzandlar yig‘indisidan hisoblanadi. Leksikografik k-chi so‘zni tanlash uchun subtree sonidan foydalanib butun tarmoqni tashlab o‘tish mumkin. Daraxt o‘zgarmasa bu qiymatlar bir marta hisoblanadi. Dinamik qo‘shishlarda faqat o‘zgargan yo‘l bo‘yicha DP ni ildizgacha yangilash mumkin, ammo har tugunda yangi mexni qayta ko‘rish kerak. O‘yin g‘alabasi faqat chuqurlik juft-toqligiga bog‘liq deb taxmin qilmang: tanlovli daraxtda turli uzunlikdagi tarmoqlar mavjud.

## Variantlar va kengaytmalar

Misère play qoidasi oxirgi yurishni bajargan o‘yinchini yutqazuvchi qiladi. Bitta token uchun barg qiymati endi yutuqli bo‘lib, o‘tish formulasi qoladi. Lekin bir nechta tokenli misère o‘yinlari uchun oddiy Grundy XOR qoidasi avtomatik ravishda tatbiq etilmaydi. Yana bir variantda bir necha raund bo‘ladi va keyingi raundni kim boshlashi avvalgi raund natijasiga bog‘liq. Bunday shartni bir martalik o‘yin bilan almashtirmang; g‘alaba yoki mag‘lubiyatni majburlay olish holatlari alohida hisoblanishi mumkin. O‘yin ta’rifida yurish bo‘lmasa kim yutishi, kim navbatni boshlashi, strategiya bir raund uchunmi yoki yakuniy natija uchunmi degan savollarni yozib oling. Darsdagi ikkita dastur normal play modelini aniq ifodalaydi.

## Tuzoq bloklari

- **Terminal emas, barg:** shartda yurish qolmaganda tugaydi deyilgan bo‘lsa, end qiymati o‘yinga ta’sir qilmaydi.
- **Indeks tartibi:** ota avval yaratilgan trie da teskari indeks ishlaydi; ixtiyoriy grafda buning kafolati yo‘q.
- **Mex:** minimal mavjud son emas, minimal mavjud bo‘lmagan son. Farzandlarning takroriy qiymatlari mexni o‘zgartirmaydi.
- **XOR:** faqat mustaqil, chekli, impartial normal o‘yinlarda ushbu teoremani ishlating.
- **Rekursiya:** maksimal chuqurlik katta bo‘lsa postorder iterativ hisoblash xavfsizroq.

## Olimpiada patternlari

- **Navbatma-navbat harf qo‘shish:** lug‘at prefiksini saqlash sharti trie o‘yiniga olib keladi.
- **Yutuqli strategiya:** hech bo‘lmasa bitta raqib uchun yutqazuvchi holat topish win DP belgisidir.
- **Mustaqil bir necha o‘yin:** bitta yurishda faqat bir komponent o‘zgarsa Grundy va XOR haqida o‘ylang.
- **Prefiks tanlovlari:** subtree sanog‘i yoki optimal qiymat bilan k-chi so‘z, eng yaxshi davomini topish mumkin.

## Qarshi misollar yordamida strategiyani tushunish

Faqat eng uzun so‘z uzunligini olib, uning juft yoki toqligiga qarab g‘olibni aniqlashga urinish odatiy xato. Masalan lug‘at `a`, `bbb` dan iborat bo‘lsa, ikkala yo‘l toq uzunlikli va ildiz yutuqli. Endi `ab`, `bbb` lug‘atini olaylik. Birinchi tarmoq juft, ikkinchisi toq; boshlovchi b tarmog‘ini tanlab g‘alaba qiladi. Yana murakkab holatda `ab`, `accc`, `ba` lug‘ati berilsin. Barcha barglarning chuqurligi juft bo‘lgani sabab har o‘yin aynan juft sondagi yurish bilan tugaydi. Ammo turli paritetdagi barglar mavjud bo‘lsa, qaysi tarmoqni kim tanlashi natijaga ta’sir qiladi. Bir o‘yinchi chuqurroq yo‘lga kirishga majbur emas. Shu sabab daraxtning mahalliy holatlarini pastdan yuqoriga hisoblash to‘g‘ri strategiya beradi.

Bir nechta tokenli masalalarda ham har token alohida yutuqlimi degan savol yetarli emas. Grundy qiymatlari bir va ikki bo‘lgan ikkita tokenning XORi uch, ikkita bir qiymatli tokenning XORi nol. Ikkala vaziyatda ham oddiy win qiymatlari bir xil, lekin umumiy o‘yin natijalari turlicha. Demak mex hisoblash ma’lumotni yo‘qotmaslik uchun zarur. Sinovda tokenlar soni nol bo‘lsa hech qanday yurish yo‘q va umumiy XOR nol. Bir xil prefiksda ikki token bo‘lsa, ularning qiymatlari XORda o‘zaro bekor bo‘ladi. Bu ularni jismonan o‘chirib yuborish degani emas, faqat g‘olibni aniqlashga hissasi nol.

## Mustaqil strategiya tekshiruvi

Laboratoriyada ildiz va tokenlar uchun natijani alohida kuzating. So‘ng har bir yutuqli tugundan yutqazuvchi farzand topishga harakat qiling. Mex musbat bo‘lsa nol qiymatli farzand albatta bo‘lishi kerak. Ko‘p token uchun umumiy XORni nolga olib keladigan haqiqiy yurishni belgilang; formulani qo‘lda hisoblash bilan cheklanmay, raqibning barcha imkoniyatlarini kichik holatda tekshiring. Brute force modelida tokenlar prefikslari korteji butun holatni ifodalaydi va har mumkin bo‘lgan bitta token yurishidan keyin raqib javobi rekursiv hisoblanadi. Holatlar soni katta bo‘lgani sabab bu usul faqat kichik testlarda ishlatiladi, lekin Grundy formulasidan mustaqil tekshiruv sifatida juda foydali.
