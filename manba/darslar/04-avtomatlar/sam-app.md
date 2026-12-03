# Suffiks avtomat — amaliy qo‘llanishlar

## Bitta tuzilma, bir nechta masala

Suffiks avtomat barcha qism satrlarni alohida saqlamasdan ifodalaydi. Oldingi darsda uning holatlari endpos to‘plamlari bo‘yicha qurilishi va klonlash sababini ko‘rdik. Endi tayyor avtomat ustida masalalar yechamiz. Dastlabki muhim farq shuki, ba’zi savollar holatlarga bog‘liq, ba’zilari esa yo‘llarga bog‘liq. Uchrash chastotasi endpos sinfining xususiyati; bir holatga kelgan ikki satr bir xil chastotaga ega. Leksikografik k-chi bo‘lak esa ildizdan boshlangan belgi yo‘liga tegishli, chunki bitta holatga turli satrlar olib kelishi mumkin. Ikkalasini aralashtirib yuborsak turli bo‘laklarni noto‘g‘ri sanaymiz.

Tasavvur qiling, avtomat bir nechta tarmoqdan iborat yo‘nalish xaritasi. Har tarmoqdagi qolgan yo‘llarning sonini bilsak, kerakli tartib raqamiga yetish uchun butun tarmoqni bir amal bilan tashlab o‘tamiz. Xuddi telefon katalogida alifboning birinchi harfi bo‘yicha necha nom borligini bilib, kerakli bo‘limni tanlashga o‘xshaydi. Ikkinchi masalada esa boshqa satrning belgilarini xarita orqali olib o‘tamiz. Yo‘l yo‘qolganda boshidan emas, hozirgi moslikning qisqaroq suffiksidan davom etamiz. Ushbu g‘oya KMP dagi failure qaytishiga o‘xshaydi, ammo endi bitta namuna emas, birinchi satrning barcha qism satrlari qamrab olinadi.

## Turli qism satrlar va chastota

V holatlar soni, len[v] maksimal uzunlik, link[v] eng uzun boshqa endpos sinfi suffiksi. Har root bo‘lmagan v da len[v]−len[link[v]] ta bo‘sh bo‘lmagan qism satr bor. Yig‘indi barcha turli bo‘laklar sonini beradi. Bu usulda avtomatdagi barcha yo‘llarni yaratmaymiz. Masalan `aba` da uchta haqiqiy holatning hissasi bir, ikki va ikki, jami besh. Agar satr `aaaa` bo‘lsa, har bir uzunlik uchun bitta turli qism satr mavjud: a, aa, aaa, aaaa. Jami uchrashlar soni esa o‘n. Masala “distinct” deganida bir xil yozilgan bo‘laklarni qayta sanamaslik kerak; “occurrences” deganida intervallar alohida hisoblanadi.

Chastota uchun har bir matn prefiksining oxirgi indeksini unga mos holatga belgilaymiz. Standart qurilishda har cur ga bir, clone ga nol boshlang‘ich hissa berish mumkin. Darsdagi chastota dasturi avtomat tayyor bo‘lgandan keyin asl satrni ildizdan to‘liq o‘qib, har prefiks holatini bittaga oshiradi. Keyin len kamayish tartibida `occ[link[v]] += occ[v]` qilamiz. Har holatdagi yakuniy son endpos to‘plamining hajmiga teng. So‘rov p ni ildizdan o‘qib tugagan v uchun occ[v] ni qaytaramiz; mavjud bo‘lmagan qirra javob nol ekanini bildiradi. Uzunlik bo‘yicha saralash uchun counting sort yoki bucket ishlatilsa, umumiy vaqt chiziqli qoladi. Holatning yaratilish tartibi bu yerda yetarli emas: clone keyin yaratilgan bo‘lsa ham uning len qiymati oldingi holatlardan kichik bo‘lishi mumkin.

## Leksikografik k-chi turli qism satr

Oddiy belgi qirralari bo‘yicha len ortadi, demak DAG (directed acyclic graph) mavjud. `dp[v]` v dan boshlanadigan bo‘sh bo‘lmagan davom yo‘llari soni bo‘lsin. Har `v --c--> u` qirrasi bitta belgidan iborat davom c va u dan chiqadigan barcha bo‘sh bo‘lmagan yo‘llar bilan c prefiksi qo‘shilgan davomlarni hosil qiladi. Shu sabab `dp[v] = sum(1+dp[u])`. Qirra yo‘q bo‘lsa dp nol. Len kamayish tartibida farzand qiymatlari avval hisoblanadi. Rootdagi dp barcha turli bo‘sh bo‘lmagan qism satrlar soniga teng; bu endpos uzunliklar yig‘indisidan mustaqil formula sifatida ham tekshirilishi mumkin.

K bir asosli indeks. Agar k root dp dan katta bo‘lsa javob mavjud emas. V=root, javob bo‘sh satr deb boshlaymiz. Chiquvchi qirralarni harf tartibida ko‘ramiz. Har qirra blokining hajmi 1+dp[u]. Agar k blokdan katta bo‘lsa k dan blok hajmini ayiramiz. Aks holda shu harfni javobga qo‘shamiz, u holatga o‘tamiz va k ni bittaga kamaytiramiz. Bitta ayirish shu prefiksning o‘zini leksikografik ro‘yxatdagi birinchi element sifatida hisobga oladi. K nol bo‘lganda javob tayyor. Agar k hali musbat bo‘lsa shu jarayon davom etadi.

```text
for v in decreasing len:
    dp[v] = sum(1 + dp[u] for outgoing edge u)
if k < 1 or k > dp[root]: return NONE
v = root; answer = empty
while k > 0:
    for c,u in alphabetical edges of v:
        if k > 1+dp[u]: k -= 1+dp[u]
        else:
            answer += c; v = u; k -= 1; break
return answer
```

## Birinchi misol: aba ning to‘rtinchi bo‘lagi

Oldingi darsdagi avtomat: ildizdan a orqali birinchi, b orqali ikkinchi holat. Birinchidan b orqali ikkinchiga, ikkinchidan a orqali uchinchiga o‘tiladi. Uchinchi holatda qirra yo‘q. Quyidagi jadval dp qiymatlarini hisoblaydi.

| Holat | len | Chiquvchi qirralar | dp |
| --- | --- | --- | --- |
| 3 | 3 | yo‘q | 0 |
| 2 | 2 | a→3 | 1 |
| 1 | 1 | b→2 | 2 |
| 0 | 0 | a→1, b→2 | 5 |

Leksikografik ro‘yxat a, ab, aba, b, ba. To‘rtinchi element uchun a bloki hajmi uch; k=4 dan uchni ayiramiz, k=1. B bloki hajmi ikki va k uning ichida. B ni tanlaymiz, k nolga tushadi, javob b. Beshinchi elementda a blokidan keyin k=2; b tanlangandan keyin k=1; ikkinchi holatdan a bloki hajmi bir, a qo‘shilgach k nol va ba javobi chiqadi. Har bir blokda qisqaroq prefiks avval kelishi sababli tanlashda k ni bittaga kamaytiramiz. Faqat holatlar sonini sanash bilan bu natijaga kelib bo‘lmaydi.

## Eng uzun umumiy qism satr (Longest Common Substring)

Ikki satr s va t berilgan, ikkalasida ham uzluksiz bo‘lak sifatida uchraydigan eng uzun satr uzunligi kerak. Bu LCS qisqartmasi bilan ataladigan eng uzun umumiy qism ketma-ketlikdan farq qiladi: subsequence da belgilar orasida bo‘shliq bo‘lishi mumkin. SAM ni s uchun quramiz. T ni chapdan o‘ngga o‘qishda v — t ning joriy prefiksining s da uchraydigan eng uzun suffiksi holati; l — shu suffiksning aniq uzunligi. L har doim len[v] ga teng bo‘lishi shart emas, chunki v uzunlik intervalini ifodalaydi.

Yangi c kelganda v dan c bo‘yicha qirra mavjud bo‘lsa, o‘sha holatga o‘tamiz va l ni bittaga oshiramiz. Agar qirra yo‘q bo‘lsa, v ni link[v] orqali qisqaroq sinfga tushiramiz va l ni yangi v ning len qiymatiga tenglaymiz. Ildizgacha shu ish davom etadi. Ildizda ham c yo‘q bo‘lsa, v va l nol bo‘ladi. Har qadamda global best ni l bilan solishtiramiz. Agar satrning o‘zini tiklash kerak bo‘lsa best yangilanganda t dagi tugash indeksini saqlaymiz, oxirida [end−best+1,end+1) bo‘lagini olamiz.

## Ikkinchi misol: s=ababa, t=cbabac

Matnda c yo‘q, a va b bor. Qadamlarni holatning raqami o‘rniga haqiqiy mos suffiks orqali ifodalaymiz. Bu ayniqsa l bilan maksimal len farqini tushunishga yordam beradi.

| i | c | Avvalgi mos suffiks | Yangi eng uzun mos suffiks | l | best |
| --- | --- | --- | --- | --- | --- |
| 0 | c | ε | ε | 0 | 0 |
| 1 | b | ε | b | 1 | 1 |
| 2 | a | b | ba | 2 | 2 |
| 3 | b | ba | bab | 3 | 3 |
| 4 | a | bab | baba | 4 | 4 |
| 5 | c | baba | ε | 0 | 4 |

Javob baba, t ning birinchi indeksdan to‘rtinchi indeksgacha bo‘lgan qismi. Oxirgi c kelganda barcha mumkin bo‘lgan suffiks sinflari bo‘yicha qidiruv muvaffaqiyatsiz tugaydi. L nolga tushadi, ammo best to‘rtligicha qoladi. Boshqa misolda s=abcab, t=abcac bo‘lsa, oxirgi c kelganda `abca` dan davom yo‘q, qisqaroq suffiks a orqali `ac` ham yo‘q, lekin ildizdan c ga o‘tiladi; l birga tushadi. Demak mismatch har doim nol degani emas.

## To‘g‘rilik isbotlari

<details><summary>Chastota, yo‘l DP va eng uzun umumiy bo‘lak</summary>

Har matn pozitsiyasi aynan bir prefiksning oxiridir. Shu prefiks holatida boshlangan bitta hissa suffix link zanjiri orqali prefiksning barcha suffiks endpos sinflariga uzatiladi. Bitta pozitsiyada tugagan x qism satr aynan o‘sha prefiksning suffiksi bo‘lgani sababli x holati zanjirda mavjud. Aksincha zanjirdagi barcha holatlar shu pozitsiyada tugaydigan bo‘laklarni ifodalaydi. Link len ni qat’iy kamaytiradi, shu sabab teskari uzunlik tartibida bir tugunning barcha avlod hissalari avval yetib keladi. Har pozitsiya har ajdodga yagona yo‘l orqali yetadi, takror hisoblanmaydi. Demak occ qiymati endpos hajmi.

Yo‘l DP uchun DAG bo‘yicha induksiya qilamiz. Chiquvchi qirrasi yo‘q tugundan bo‘sh bo‘lmagan yo‘l chiqmaydi. Har boshqa tugunda bo‘sh bo‘lmagan yo‘lning birinchi belgisi yagona; birinchi qirrada tugashi yoki u dan keyin yana davom etishi mumkin. Bu imkoniyatlar o‘zaro kesishmaydi. Shu bilan sum(1+dp[u]) formulasi barcha yo‘llarni aniq sanaydi. Deterministik avtomatda turli belgi satrlari turli yo‘lga mos, barcha qism satrlar rootdan qabul qilinadi. Leksikografik tartibda bir xil birinchi harfli yo‘llar ketma-ket blok bo‘ladi, prefiks o‘z davomlaridan oldin keladi. Har qadamda k o‘tkazib yuborilmagan blok ichidagi nisbiy o‘rin bo‘lib qoladi. Qirra bo‘ylab yurish len ni oshiradi, demak algoritm tugaydi va kerakli o‘rinni beradi.

Umumiy qism satr uchun induksiya invarianti t ning ishlangan prefiksidagi s da mavjud eng uzun suffiks uzunligi l ekanidir. Yangi c qo‘shilganda har qanday yangi mos bo‘lakning oxirgi harfidan oldingi qismi avvalgi prefiksning mos suffiksi bo‘lishi kerak. Eng uzun nomzod joriy v dan c o‘tish bo‘lsa uzayadi; yo‘q bo‘lsa shu sinfdagi barcha uzunliklar bir xil endpos tufayli c bilan davom eta olmaydi. Link keyingi qisqaroq sinfning eng uzun suffiksiga o‘tadi. Birinchi mavjud qirra eng uzun yangi mos suffiksni beradi; topilmasa nol. Har bir umumiy bo‘lak t ning biror prefiksi oxirida tugaydi, global best barcha bunday pozitsiyalarning maksimumini saqlaydi. Shu sabab best optimal.

</details>

## Murakkablik, variantlar va chegaralar

SAM qurilishi qat’iy alifboda O(n) vaqt va xotira. Chastota yig‘ish counting sort bilan O(n), barcha so‘rovlar O(Q); dp hisoblash O(sigma V), k-chi bo‘lakni tanlash O(sigma |javob|). K juda katta bo‘lsa butun sonlarni modulda saqlash xato, chunki blok hajmlari tartib raqami uchun kerak. Bo‘sh bo‘lmagan yo‘llar soni n(n+1)/2 bilan chegaralangan; odatiy int uzunlikdagi s uchun Java long yetadi. Umumiy qism satrni qidirishda har muvaffaqiyatli qadam l ni bittaga oshiradi, suffix link bo‘yicha har tushish uni qat’iy kamaytiradi. L manfiy bo‘lmaydi, shuning uchun barcha tushishlar jami O(m). S va t uzunliklari n va m bo‘lsa O(n+m) vaqt.

Bir nechta satr uchun umumiy qism satrni topish ham mumkin: birinchi satr SAM ida har keyingi satr uchun har holatga mos maksimal uzunlikni yozib, linklar bo‘yicha chegaralangan qiymatlarni yoyish va barcha satrlar bo‘yicha minimum olish. Bu kengaytma alohida algoritmik tahlil talab qiladi, ushbu dars kodlarining vazifasi ikki satr. Takrorlari bilan k-chi bo‘lak kerak bo‘lsa har yo‘lning og‘irligi occ bo‘lishi mumkin; dp formulasidagi bir o‘rniga terminal davomning uchrash soni qo‘yiladi. So‘rovda “turli” yoki “takrorlari bilan” shartini avval aniqlash zarur.

## Tuzoq bloklari

- **Clone va tartib:** teskari yaratilish indeksi emas, len bo‘yicha tartib ishlating.
- **K qiymati:** blokni faqat k blok hajmidan katta bo‘lsa tashlang; tenglik blokning oxirgi elementidir.
- **Bo‘sh satr:** rootdagi bo‘sh yo‘l k-chi ro‘yxatga qo‘shilmaydi.
- **LCS:** substring bilan subsequence ni adashtirmang; l aniq mos uzunlikni bildiradi.
- **Overflow:** kvadratik bo‘lak soni uchun long ishlating; modulo tartib tanlashga yaramaydi.

## Olimpiada patternlari

- **Turli substringlar soni:** len farqlari yoki DAG yo‘llari bilan sanash.
- **K-chi leksikografik bo‘lak:** yo‘l DP va butun blokni tashlab o‘tish.
- **Ko‘p chastota so‘rovlari:** suffix link agregatsiyasi bilan oldindan hisoblash.
- **Ikki satrning uzluksiz umumiy bo‘lagi:** birinchisini avtomatga aylantirib ikkinchisini oqimli yurish.
