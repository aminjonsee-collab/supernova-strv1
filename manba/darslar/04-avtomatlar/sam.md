# Suffiks avtomat — qurish, endpos va klonlar

## Intuitiv g‘oya

Uzunligi n bo‘lgan satrning n(n+1)/2 ta bo‘sh bo‘lmagan intervali bor. Ularning barchasini alohida satr sifatida yaratib saqlash juda qimmat: intervalning belgilarini nusxalash ham vaqt, ham xotira talab qiladi. Bir nechta intervallar bir xil yozilishi mumkin. Masalan `ababa` da `aba` ikki joyda uchraydi. Barcha qism satrlarni suffix trie yordamida ifodalash mumkin: satrning har bir suffiksini trie ga kiritamiz. Bunday daraxtda har qism satr ildizdan yo‘l bo‘ladi, lekin tugun soni kvadratik bo‘lib qolishi mumkin. Suffiks avtomat (suffix automaton, SAM) bir xil kelajak imkoniyatiga ega holatlarni birlashtiradi va chiziqli miqdorda holat saqlaydi.

Buni bir xil xizmat ko‘rsatadigan yo‘laklarni birlashtirishga o‘xshatish mumkin. Turli uzunlikdagi qism satrlar aynan bir xil joylarda tugasa, ularni bir xil keyingi belgilar davom ettira oladi. Shu sabab ularning kelajakdagi yo‘llarini takroran saqlash shart emas. SAM trie dan farqli ravishda daraxt emas: bir holatga bir nechta qirra kirishi mumkin. Biroq qirralar bo‘yicha har doim maksimal uzunlik ortgani sababli oddiy belgi o‘tishlari siklsiz yo‘naltirilgan grafni hosil qiladi. Suffiks havolalari esa bu grafning boshqa aloqalaridir, ular qisqa ekvivalentlik sinfiga o‘tadi. Qirralar bilan suffiks havolalarini bir xil narsa deb qabul qilmaslik juda muhim.

## Endpos sinflari va qat’iy ta’rif

Satr s berilgan. Bo‘sh bo‘lmagan x qism satr uchun endpos(x) — s ichida x uchrashlarining oxirgi indekslari to‘plami. Masalan `ababa` da endpos(a) = {0,2,4}, endpos(ba) = {2,4}, endpos(aba) = {2,4}. Oxirgi ikki qism satr turli yoziladi, lekin aynan bir xil pozitsiyalarda tugaydi. Endpos to‘plamlari teng bo‘lsa, ular bitta holatga tegishli deb qaraymiz. Ildiz bo‘sh satrni ifodalaydi; uning maxsus suffiks havolasi minus bir.

Har v holatda `len[v]` sinfdagi eng uzun satrning uzunligi, `link[v]` esa eng uzun satrning shu sinfga tegishli bo‘lmagan eng uzun xos suffiksi holatidir. `go[v][c]` mavjud bo‘lsa, sinfdagi satrning oxiriga c qo‘shganda hosil bo‘ladigan endpos sinfi. Ushbu amal sinf tanloviga bog‘liq emas: yangi tugashlar x ning tugashlaridan keyin c turgan indekslardir. Teng endpos to‘plamlari bir xil yangi endpos beradi. Shuning uchun deterministik o‘tish to‘g‘ri ta’riflangan.

Bir sinfga tegishli ikki satr bir xil indeksda tugaydi; qisqasi uzunining suffiksi bo‘lishi shart. Eng uzun x va eng qisqa y bir sinfda bo‘lsa, ularning orasidagi uzunlikdagi har qanday suffiks z uchun endpos(x) ⊆ endpos(z) ⊆ endpos(y). Chetdagi to‘plamlar teng, demak o‘rtadagisi ham teng. Shu sabab v ifodalaydigan uzunliklar uzluksiz interval: len[link[v]]+1 dan len[v] gacha. Har uzunlik uchun bitta suffiks mavjud. Root bo‘lmagan holatning turli qism satrlar soniga hissasi len[v]−len[link[v]]. Bu formula keyingi darsda bir nechta masalaga asos bo‘ladi.

## Onlayn qurish algoritmi

Boshlanishda ildiz va last=0. Har yangi c belgisi qo‘shilganda cur deb nomlangan yangi holat yaratamiz. Uning maksimal uzunligi avvalgi last uzunligiga bir qo‘shilgan qiymat, chunki u butun yangi prefiksni ifodalaydi. P=last dan boshlab suffix link zanjiri bo‘ylab yuramiz. Agar c bo‘yicha o‘tish yo‘q bo‘lsa, uni cur ga ulaymiz. P minus birga tushsa cur ning link qiymati ildiz bo‘ladi. Aks holda c bo‘yicha q holatga olib boradigan mavjud o‘tishni topamiz.

Agar len[p]+1 = len[q] bo‘lsa, q eng uzun mos suffiks sinfiga aynan to‘g‘ri keladi, cur ning link qiymati q. Agar len[p]+1 < len[q] bo‘lsa, q sinfidagi qisqa va uzun satrlar endi turli endpos to‘plamlariga ega bo‘ladi. Q ning qisqa qismini ifodalash uchun clone holat yaratiladi. Clone barcha q o‘tishlarini nusxalaydi, link qiymatini ham q ning eski linkidan oladi, lekin len[clone] = len[p]+1. P zanjirida c bo‘yicha q ga olib boradigan o‘tishlarni clone ga yo‘naltiramiz. Nihoyat link[q] va link[cur] clone ga boradi. Cur har doim yangi to‘liq prefiks holati bo‘lib qoladi; clone ni last qilib bo‘lmaydi.

```text
extend(c):
    cur = new_state(len[last]+1)
    p = last
    while p != -1 and go[p][c] missing:
        go[p][c] = cur; p = link[p]
    if p == -1: link[cur] = root
    else:
        q = go[p][c]
        if len[p]+1 == len[q]: link[cur] = q
        else:
            clone = copy(q); len[clone] = len[p]+1
            while p != -1 and go[p][c] == q:
                go[p][c] = clone; p = link[p]
            link[q] = link[cur] = clone
    last = cur
```

## Birinchi misol: aba, klonsiz qurish

| Qadam | Harf | cur va len | Yangi qirralar | link[cur] |
| --- | --- | --- | --- | --- |
| 0 | a | 1,1 | 0-a→1 | 0 |
| 1 | b | 2,2 | 1-b→2, 0-b→2 | 0 |
| 2 | a | 3,3 | 2-a→3 | 1 |

Oxirgi holatlar hissasi: 1−0 = 1, 2−0 = 2, 3−1 = 2. Jami besh: a, b, ab, ba, aba. Ikkinchi holat b va ab satrlarini ifodalaydi, ular faqat birinchi b pozitsiyasida tugaydi. Uchinchi holat ba va aba ni ifodalaydi, ikkalasi ham oxirgi a da tugaydi. Birinchi holat a ning ikkita uchrashini ifodalaydi. Qirralarning ma’nosini qo‘lda tekshiring: ildizdan b orqali ikkinchi holatga kelib, a qo‘shsak ba yo‘li uchinchi holatga boradi; ab dan keyin a qo‘shsak aba ham shu holatga boradi.

## Ikkinchi misol: abb va klon paydo bo‘lishi

`ab` prefiksi ishlanganda b va ab bir holatda. Yangi b kelganda bb satri va b satri yangi pozitsiyada tugaydi, lekin ab yangi pozitsiyada tugamaydi. Shuning uchun b va ab endi bitta endpos sinfida bo‘lolmaydi. Clone aynan shu ajralishni bajaradi.

| Qadam | Amal | Muhim qiymat | Izoh |
| --- | --- | --- | --- |
| 1 | a, b ni qo‘shish | len[2]=2, link[2]=0 | b va ab bir holat |
| 2 | b uchun cur=3 | len[3]=3 | abb yangi prefiks |
| 3 | go[2][b]=3 | p→0 | yo‘q o‘tish qo‘shildi |
| 4 | go[0][b]=2 topildi | len[0]+1=1<2 | q sinfi ajraladi |
| 5 | clone=4 | len[4]=1, link[4]=0 | go[4][b]=3 nusxalanadi |
| 6 | go[0][b]=4 | link[2]=link[3]=4 | b alohida sinfga o‘tadi |

Endpos(b) = {1,2}, endpos(ab) = {1}, endpos(bb) = endpos(abb) = {2}. Oxirgi sinflar hissalari: a bir, ab bir, bb va abb ikki, b bir. Jami besh turli bo‘lak. Clone yangi yozilgan qism satr emas, oldingi sinfning ajratilgan qismini ifodalaydi. U o‘tishlarni ko‘chirmasa, b dan yana b ga boradigan to‘g‘ri yo‘l yo‘qoladi. Linklar qayta ulanmasa, uzunlik intervali va keyingi qidiruvlar noto‘g‘ri bo‘ladi.

## To‘g‘rilik isboti

<details><summary>Endpos sinflarining o‘zgarishi va klon invarianti</summary>

Induksiya farazi: eski prefiks uchun holatlar aynan endpos sinflari, len va link qiymatlari yuqoridagi ta’rifga mos. Yangi belgi kiritilganda eski uchrashlar o‘zgarmaydi. Faqat yangi oxirgi indeks ayrim endpos to‘plamlariga qo‘shiladi. Bular aynan yangi prefiksning suffikslari. Eski satrlar ichida endpos sinflari bir-biriga qo‘shilib ketmaydi: eski indekslar bo‘yicha farq saqlanadi. Yangi qism satrlar faqat yangi prefiks suffikslari, ularning endpos to‘plami faqat yangi indeksdan iborat; shu sabab ular cur holatiga tegishli.

Eski prefiksning suffix link zanjiri barcha suffiks uzunliklarini guruhlar bilan qoplaydi. Har bir guruhga c qo‘shish yangi suffikslarni hosil qiladi. Yo‘q o‘tish bu davom eski matnda uchramaganini bildiradi; shuning uchun cur ga ulanadi. Birinchi mavjud o‘tish q topilgach, eng uzun eski davomning uzunligi len[p]+1 bo‘ladi. Bundan qisqaroq suffikslar ham eski matnda mavjud, chunki mavjud satrning suffiksi ham mavjud. Q sinfida bundan uzun satrlar yangi indeksda tugay olmaydi, bundan qisqa yoki teng uzunlikdagi satrlar esa yangi suffiks bo‘ladi. Agar chegara len[q] ga teng bo‘lsa q to‘liq yangi indeksni oladi, ajralish yo‘q. Aks holda q ning uzunlik intervali ikki qismga ajraladi: qisqa qism clone, uzun qism q bo‘lib qoladi. Boshqa eski sinflar butunligicha qoladi, chunki ularning suffiks guruhlari ushbu chegaradan qisqa yoki yangi suffiks emas.

Clone q ning eski keyingi belgilar bo‘yicha imkoniyatlarini saqlashi kerak: qo‘shilgan yangi indeks hozircha oxirgi indeks bo‘lib, undan keyin belgi yo‘q, demak chiqishlar endpos ajralishiga qaramay o‘zgarmaydi. Qisqa satrga tegishli kiruvchi c qirralari suffix link zanjirida ketma-ket uchraydi; ularni clone ga yo‘naltirish eski q ning uzun satrlariga tegishli boshqa yo‘llarni saqlaydi. Clone eski q ning linkini oladi, q va cur uchun esa clone yangi eng uzun boshqa sinfdagi suffiksga aylanadi. Shunday qilib barcha ta’riflar saqlanadi. Bazaviy bo‘sh avtomat to‘g‘ri, induksiya bilan qurilish to‘g‘ri.

</details>

## Holatlar soni, vaqt va xotira

Har yangi belgi bitta cur va ko‘pi bilan bitta clone yaratadi. Birinchi ikki belgida clone kerak emas. Shuning uchun n≥2 uchun holatlar soni ko‘pi bilan 2n−1, n=1 uchun ikki holat. Qat’iy alifboda o‘tishlar soni O(n), chunki har holatda ko‘pi bilan sigma qirra bor. Yo‘q o‘tishlarni qo‘shish sikli jami O(n sigma) amal bajaradi: bir juft holat va belgi uchun qirra bir marta yaratiladi. Qayta yo‘naltirish siklining amortizatsion tahlili nozikroq: suffix link zanjiridagi birinchi mavjud o‘tish aniqlanganidan so‘ng, ajraladigan intervalning qisqa qismiga yo‘naltiriladi. Klassik SAM qurilishining chiziqli vaqt teoremasi doimiy alifboda ikkala suffix link yurishi jami O(n) bo‘lishini ko‘rsatadi; faqat har iteratsiya ikki holat yaratadi degan dalilning o‘zi vaqt uchun yetarli emas. Ushbu dars to‘g‘rilikni endpos orqali isbotlaydi, to‘liq amortizatsion vaqt teoremasining alohida formal isbotini keltirmaydi.

Java da zich massivning har bir holati yigirma olti int saqlaydi, Python da dict mavjud o‘tishlarnigina saqlaydi. Java kodida 2n+1 zaxira ajratiladi, n nol bo‘lsa ham ildiz mavjud. Satr uzunligi katta bo‘lsa turli qism satrlar soni n(n+1)/2 ga yetishi mumkin; Java long ishlatish zarur. Holatlar soni chiziqli bo‘lsa ham ularning ifodalaydigan satrlari soni kvadratik bo‘lishi mumkin.

## Tuzoq bloklari

- **Clone:** o‘tish xaritasini mustaqil nusxalang, aks holda q va clone keyingi o‘zgarishlarni bo‘lishadi.
- **Len:** clone uchun len[q] emas, len[p]+1 yoziladi.
- **Last:** yangi prefiks cur; clone yangi prefiks emas.
- **Suffix link:** root link qiymati minus bir, uni massiv indeksi sifatida ishlatmang.
- **Hisob:** turli qism satrlar soni uchun holatlar sonini emas, uzunlik intervallarining yig‘indisini oling.

## Olimpiada patternlari

- **Turli qism satrlar:** kvadratik set o‘rniga endpos sinflari ishlatiladi.
- **Ko‘p substring so‘rovlari:** rootdan yurish orqali mavjudlik aniqlanadi.
- **Uchrash chastotasi:** suffix link daraxtida oxirgi indekslar sonini yig‘ish mumkin.
- **Onlayn belgilar qo‘shish:** SAM prefikslar bo‘yicha bosqichma-bosqich quriladi.

## Qo‘shimcha kengaytma: qabul qiluvchi holatlar va tekshiruv

Suffiks avtomatining klassik ta’rifida qabul qiluvchi holatlar butun matnning suffikslarini ifodalaydi: oxirgi last holatidan suffix link orqali ildizgacha yetiladigan zanjir terminal deb belgilanishi mumkin. Biroq barcha qism satrlarni qidirishda har qanday ildizdan boshlangan mavjud yo‘l yaroqli; yakuniy holat terminal bo‘lishi shart emas. Masalan `abc` satrida ab qism satr, ammo butun satrning suffiksi emas. Agar mavjudlik so‘rovida terminalni majburiy tekshirsak, ab noto‘g‘ri rad etiladi. Shu sabab avtomatning qaysi tilini qabul qilayotganimizni aniqlash kerak: suffikslar tili yoki barcha mavjud yo‘llar orqali qism satrlar tili.

Kichik satr uchun mustaqil tekshiruv sifatida har bir bo‘sh bo‘lmagan intervalni olib, set ga joylang. Avtomatning ildizidan shu bo‘lakni o‘qib ko‘ring, qirra yetishmasligi mumkin emas. So‘ng har holat uchun bo‘laklarning endpos to‘plamlarini bevosita hisoblang. Bir holatga kelgan barcha bo‘laklar bir xil to‘plamga ega bo‘lishi va uzunliklari uzluksiz intervalni qoplashi kerak. `abb` klon yaratiladigan minimal foydali testlardan biridir. Bir xil belgili satrda esa klon kerak bo‘lmaydi, har yangi belgi bitta yangi noyob uzunlik yaratadi. Ikkala holatni ham sinash clone bilan bog‘liq xatolarni topishga yordam beradi.
