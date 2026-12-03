# Aho–Corasick algoritmi

## Nima uchun bir nechta namuna alohida qidirilmaydi?

Matnda yuz mingta belgi, lug‘atda esa minglab so‘z bor deb tasavvur qiling. Har bir so‘z uchun KMP qo‘llasak, matnning o‘zini minglab marta o‘qiymiz. KMP bitta namuna uchun chiziqli, ammo barcha namunalar uchun umumiy vaqt matn uzunligining namuna soniga ko‘paytmasini o‘z ichiga oladi. Aho–Corasick (AC) barcha namunalar uchun bitta prefiks daraxti va suffiksga qaytish havolalarini quradi. Matnni bir marta o‘qib, har bir pozitsiyada tugagan namunalarni aniqlash mumkin. Bu algoritm KMP ning bitta namuna uchun chegaralar zanjirini umumiy lug‘atga kengaytiradi.

Intuitiv jihatdan trie ichida yurish davomida yangi belgi kutilgan qirraga mos kelmasligi mumkin. Boshlanishga qaytib barcha harflarni qayta o‘qish shart emas. O‘qilgan matnning oxiridagi bo‘lak boshqa lug‘at prefiksiga teng bo‘lishi mumkin. Masalan, `she` holatida turgan bo‘lsak, oxiridagi `he` ham lug‘atdagi namuna. Ushbu moslikni unutmaslik kerak. Failure havolasi (failure link) to‘liq mos kelmagan holatda foydalanish mumkin bo‘lgan eng uzun xos prefiks-suffiksni saqlaydi. Dictionary havolasi (dictionary link yoki output link) esa ushbu zanjirdagi eng yaqin terminal tugunga yo‘naltiradi. Birinchisi keyingi holatni topish uchun, ikkinchisi topilgan namuna identifikatorlarini chiqarish uchun xizmat qiladi.

## Qat’iy ta’riflar

L — bo‘sh bo‘lmagan namunalar uzunliklarining yig‘indisi, V — trie tugunlari soni, sigma — alifbo hajmi, n — matn uzunligi. Har v tugun ildizdan o‘qilgan P(v) prefiksiga mos. `fail[v]` P(v) ning o‘zidan qisqa eng uzun suffiksi bo‘lgan trie tugunidir. Bunday bo‘sh bo‘lmagan suffiks yo‘q bo‘lsa, havola ildizga boradi. Ildizning fail qiymati o‘zi. `out[v]` aynan P(v) ga teng namunalar identifikatorlari ro‘yxati. Dublikat namunalar bir tugunda bir necha identifikator bilan saqlanishi mumkin. `dict[v]` v ning o‘zini hisobga olmagan holda failure zanjirida birinchi terminal holat; bunday holat yo‘q bo‘lsa minus bir.

`go[v][c]` to‘liq o‘tish jadvali: P(v) ga c qo‘shilgandan keyin uning lug‘at prefiksi bo‘lgan eng uzun suffiksiga mos holat. Oddiy trie qirrasi bor bo‘lsa, go o‘sha qirrani ishlatadi. Aks holda go qiymati failure havolasidagi holatdan olinadi. Ildizda mavjud bo‘lmagan qirralar ildizga olib keladi. Bu yerda nol endi haqiqiy o‘tish natijasi ham bo‘lishi mumkin. Shu sabab qurilish vaqtida haqiqiy qirralar va allaqachon to‘ldirilgan o‘tishlar orasidagi farqni saqlash juda muhim. BFS (breadth-first search) ota holatlar va qisqaroq failure holatlarining jadvali oldin tayyor bo‘lishini ta’minlaydi.

## Avtomatni BFS yordamida qurish

Avval barcha namunalar trie ga qo‘shiladi. Ildizning haqiqiy farzandlari navbatga qo‘yiladi va ularning fail qiymati nol bo‘ladi. Ildizdagi qolgan o‘tishlar nol bilan to‘ldiriladi. Navbatdan v olinadi. Har c uchun agar haqiqiy u farzand bo‘lsa, fail[u] = go[fail[v]][c]. Sababi P(u) P(v) ga c qo‘shishdan hosil bo‘ladi; uning eng uzun xos suffiksi P(v) ning xos suffikslaridan biriga c qo‘shib olinadi. Agar haqiqiy farzand yo‘q bo‘lsa, go[v][c] = go[fail[v]][c]. Endi v uchun barcha o‘tishlar tayyor. Dictionary havolasi fail[v] terminal bo‘lsa shu tugun, aks holda dict[fail[v]] bo‘ladi.

```text
insert all patterns into trie
queue = root children; fail[children] = root
fill missing root edges with root
while queue not empty:
    v = pop_front(queue)
    dict[v] = fail[v] if terminal[fail[v]] else dict[fail[v]]
    for c in alphabet:
        if real child u exists:
            fail[u] = go[fail[v]][c]
            push_back(queue,u)
        else: go[v][c] = go[fail[v]][c]
```

## Birinchi misol: failure va dictionary

Namunalar `he`, `she`, `hers`, `his`. Tugunlarni raqam bilan emas, ildizdan o‘qiladigan satr bilan yozamiz. Jadval BFS tartibida chuqurligi ortuvchi holatlarni ko‘rsatadi. `ε` ildizni bildiradi, chiziq esa dictionary havolasi yo‘qligini anglatadi.

| Holat | Failure | Dictionary | Terminal |
| --- | --- | --- | --- |
| h | ε | — | yo‘q |
| s | ε | — | yo‘q |
| he | ε | — | he |
| hi | ε | — | yo‘q |
| sh | h | — | yo‘q |
| her | ε | — | yo‘q |
| his | s | — | his |
| she | he | he | she |
| hers | s | — | hers |

Masalan sh ning failure havolasi h, chunki sh ning eng uzun xos suffiksi h va h trie da mavjud. She ning failure havolasi he, u terminal bo‘lgani uchun dictionary ham he. Hers ning oxirida s turibdi, lug‘at prefiksi bo‘lgan eng uzun xos suffiks s. Ildizdan r belgisi bo‘yicha hech qayerga o‘tilmaydi; ammo she holatidan r kelganda fail she → he, keyin r orqali her holatiga o‘tish mumkin. To‘liq go jadvali bu ikki qadamni oldindan hisoblab qo‘yadi.

## Ikkinchi misol: ushers matnini o‘qish

| i | Belgi | Oldingi holat | Keyingi holat | Tugagan namunalar |
| --- | --- | --- | --- | --- |
| 0 | u | ε | ε | — |
| 1 | s | ε | s | — |
| 2 | h | s | sh | — |
| 3 | e | sh | she | she, he |
| 4 | r | she | her | — |
| 5 | s | her | hers | hers |

Natijada she indeksi birda, he indeksi ikkida, hers indeksi ikkida boshlanadi. Har bir tugash indeksidan namuna uzunligini ayirib bir qo‘shamiz. His umuman uchramaydi. Ustma-ust mosliklarni saqlash uchun topilganidan keyin avtomatni ildizga qaytarish mumkin emas. Matnning hozirgi eng uzun prefiks-suffiksi keyingi belgi uchun ham kerak.

Agar faqat har bir namunaning uchrash soni kerak bo‘lsa, har bir pozitsiyada dictionary zanjirini to‘liq chiqarish qimmatga tushishi mumkin. Matn o‘qilganda faqat tashrif buyurilgan holat hisoblagichini oshiramiz. So‘ng BFS tartibini teskarilab, cnt[fail[v]] += cnt[v] qilamiz. Har bir tashrif v ga tegishli bo‘lgan barcha suffiks namunalariga bir martadan hissa qo‘shadi. Xuddi shu g‘oya bilan eng erta tugash indeksini min amali orqali uzatish mumkin; uchramagan holat uchun n dan katta sentinel ishlatiladi. Darsdagi ikki dastur aynan shu yig‘ish va minimum variantlarini ko‘rsatadi.

## To‘g‘rilik isboti

<details><summary>BFS va matn invarianti</summary>

BFS qatlamlari trie yo‘li uzunligi bo‘yicha o‘sadi. Har v ning failure holati undan qisqaroq, shu sabab v ni ishlashdan oldin failure holatining go jadvali tayyor. U farzandining P(v)c satri uchun xos suffiks prefiksi c bilan tugashi kerak. Bu suffiksdan oxirgi c ni olib tashlasak, P(v) ning xos suffiksiga ega bo‘lamiz. Eng uzun mumkin bo‘lgan shunday suffikslar failure zanjirida mavjud; go[fail[v]][c] ularning ichida eng uzunini tanlaydi. Ildiz farzandlari maxsus bazaviy holat. Shu bilan fail va go ta’riflari induksiya orqali to‘g‘ri.

Matnning i belgisi ishlanganidan keyin v holat o‘qilgan prefiksning trie da mavjud eng uzun suffiksini ifodalaydi deb faraz qilamiz. Navbatdagi c belgi kelganda yangi prefiksning lug‘at prefiksi bo‘lgan har bir suffiksi c bilan tugaydi. Uning oldingi qismi avvalgi matn prefiksining suffiksi, demak eng uzun bunday prefiks v ning o‘zi yoki uning failure zanjiridagi holat. Go ta’rifidan yangi v aynan eng uzun imkoniyatni saqlaydi. Dastlab bo‘sh satr uchun ildiz to‘g‘ri. Demak matn bo‘yicha invariant bajariladi.

Bir namuna i pozitsiyada tugasa, u o‘qilgan prefiksning suffiksi va trie terminalidir. U eng uzun v holatning suffiksi bo‘lishi kerak, demak v yoki uning failure zanjirida joylashadi. Dictionary zanjiri barcha terminal holatlarni bir martadan ko‘radi. Aksincha zanjirdagi har terminal haqiqiy suffiks, shuning uchun noto‘g‘ri moslik chiqmaydi. Teskari BFS yig‘ish failure daraxtida barcha avlodlar hissasini ota holatga uzatadi; har bir tashrif terminal ajdodga aynan bir yo‘l orqali boradi. Minimum variantida xuddi shu to‘plamning minimal tugash indeksi olinadi.

</details>

## Murakkablik

Qurish O(sigma V + L), xotira O(sigma V + q). Qat’iy alifboda bu chiziqli. Matn bo‘yicha yurish O(n). Barcha mosliklarni chiqarishda K ta moslik mavjud bo‘lsa O(n+K) vaqt kerak, chunki har natijani yozishning o‘zi vaqt oladi. Teskari BFS orqali faqat sanash yoki minimum olish O(n+V+q) bo‘ladi va K juda katta bo‘lsa ham natijalar ro‘yxatini yaratmaydi. Masalan, `a`, `aa`, ... kabi namunalar va bir xil harflardan iborat matnda K kvadratik bo‘lishi mumkin. Namuna soni va uzunliklar yig‘indisi alohida parametrlar ekanini unutmang. Xotira cheklovi katta alifboda zich jadvalni imkonsiz qilsa, haqiqiy qirralarni lug‘atda saqlab, failure bo‘yicha o‘tishlarni talabga qarab hisoblash variantlari mavjud; qurishning murakkabligi tanlangan tuzilmaga bog‘liq.

## Variantlar va kengaytmalar

Har namuna uchun birinchi uchrash emas, oxirgi uchrash kerak bo‘lsa tashriflarda maksimum va teskari BFS da maksimum ishlatiladi. Namuna og‘irliklari bo‘yicha matnda tugagan barcha og‘irliklarni sanashda har holatning terminal og‘irligi failure holatidan meros olinishi mumkin. Matn o‘zgarib turmasa, avtomatni bir necha matnga qayta ishlatish qulay; har matn uchun holat va hisoblagichlarni noldan boshlash shart. Namuna to‘plami tez-tez o‘zgarib tursa, failure havolalarining global bog‘liqligi sabab yangi so‘zni oddiy trie kabi qo‘shish yetarli emas; qayta qurish yoki alohida avtomatlar guruhidan foydalanish kerak. Keyingi darsda terminal suffikslarni taqiqlangan holat sifatida belgilab, barcha xavfsiz satrlarni DP bilan sanaymiz.

## Tuzoq bloklari

- **Ildiz farzandi:** uning failure qiymatini o‘ziga olib boradigan umumiy formuladan foydalanmang; oldindan nol qilib qo‘ying.
- **Failure va dictionary:** failure har doim terminal emas. Terminal chiqishlar uchun dictionary yoki to‘liq failure zanjiri kerak.
- **Teskari BFS:** hisoblagichlarni oldinga tartibda yig‘sangiz, chuqur avlod hissasi yuqoriga yetmay qoladi.
- **Dublikat:** bitta terminal tugun bir nechta namuna indeksiga tegishli bo‘lishi mumkin.
- **Bo‘sh namuna:** darsdagi kodlar bo‘sh bo‘lmagan namunalar uchun; bo‘sh namuna barcha chegaralarda uchraydi va alohida ishlov talab qiladi.

## Olimpiada patternlari

- **Ko‘p namuna, bitta matn:** har biri uchun KMP ishlatish matnni qayta o‘qishga majbur qilsa AC tanlang.
- **Uchrashlar soni:** natijalar ko‘p bo‘lsa failure daraxtida agregatsiya qiling.
- **Birinchi yoki oxirgi indeks:** tashriflarda min yoki max yig‘ish yetarli bo‘lishi mumkin.
- **Taqiqlangan namunalar:** AC holatlari keyingi DP uchun ixcham tarixni saqlaydi.

## Katta natijani saqlamasdan hisoblash mashqi

Matn `aaaaa`, namunalar `a`, `aa`, `aaa` bo‘lsin. Har pozitsiyadagi eng uzun holat birinchi belgida a, ikkinchi belgida aa, keyingi uchta belgida aaa. Bevosita tashriflar soni mos ravishda bir, bir, uch. Failure zanjiri aaa → aa → a → ildiz bo‘ladi. Teskari tartibda aaa ning uchta tashrifi aa ga qo‘shiladi, aa ning yangi to‘rtta tashrifi a ga qo‘shiladi. Yakuniy javoblar besh, to‘rt va uch. Matnning har pozitsiyasida terminal ro‘yxatini chiqarish natijasida ham xuddi shu sonlar chiqadi. Katta matnda esa ro‘yxat uzunligi ancha katta bo‘lishi mumkin, shuning uchun faqat hisob kerak bo‘lganda agregatsiya foydali.

Eng erta uchrash uchun shu misolni boshqa ma’lumot bilan kuzatamiz. A, aa va aaa ga bevosita tashriflarning eng erta tugash indekslari nol, bir va ikki. Failure orqali minimumni uzatamiz: aaa dan aa ga ikki yuboriladi, ammo aa ning oldingi biri kichikroq; aa dan a ga bir yuboriladi, ammo a ning noli kichikroq. Endi uzunlikni ayirib bir qo‘shsak, uchala namuna ham nol indeksda boshlanganini bilamiz. Bunday test sanash bilan minimumning farqini tekshiradi. Bundan tashqari bir xil namuna ikki marta kiritilsa, ikkala indeks uchun natija bir xil bo‘lishi kerak. Uchrashlarni chiqarishda esa masala har identifikatorni alohida hisoblaydimi yoki noyob so‘zlarni sanaydimi degan shartga qarab javob o‘zgaradi.
