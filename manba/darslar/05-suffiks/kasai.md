# Kasai, LCP va Sparse Table

## Intuitiv g‘oya

Suffiks massiv satrning barcha oxirgi qismlarini tartibladi. Endi ikkita suffiks qancha belgigacha bir xil ekanini bilishni xohlaymiz. Har safar boshidan taqqoslash sodda, lekin minglab so‘rovlar bo‘lsa vaqt tugaydi. Kutubxona katalogida bir xil mavzudan boshlanadigan sarlavhalar yonma-yon turishi kabi, bir xil prefiksli suffikslar ham saralangan ro‘yxatda bir butun guruh hosil qiladi. Shu guruh ichidagi qo‘shni juftliklarning umumiy prefiks uzunligini saqlasak, istalgan ikki suffiks uchun javobni oraliq minimum sifatida topa olamiz.

Eng uzun umumiy prefiks (longest common prefix, LCP) ikkita satrning boshidan ketma-ket mos keladigan belgilar sonidir. Masalan `anana` va `ana` uchun LCP uchga teng. Bu eng uzun umumiy qism satr emas: moslik aynan ikkala satr boshidan boshlanishi kerak. Eng uzun umumiy qism ketma-ketlik ham emas, chunki belgilarni tashlab ketish mumkin emas. Ushbu farq masalada qaysi algoritmni tanlashni aniqlaydi.

Kasai algoritmi barcha qo‘shni suffikslarning LCP qiymatini umumiy chiziqli vaqtda hisoblaydi. Birinchi qarashda g‘alati: har qadamda while sikli ishlaydi, ba’zan butun suffiksni ko‘radi. Ammo oldingi qadamda topilgan moslikdan qayta foydalaniladi. Bu Z-funksiya va Manacher algoritmlaridagi amortizatsiya g‘oyasiga o‘xshaydi, faqat bu safar satrning fizik indeks tartibida yuramiz. Keyin statik oraliq minimum so‘rovi (range minimum query, RMQ) uchun siyrak jadval (sparse table) quramiz.

## Indeks konvensiyalari

SA uzunligi n, teskari `rank[SA[r]]=r`. Ushbu dars va Java/Python dasturlarida LCP uzunligi n−1: `LCP[r]=lcp(s[SA[r]:], s[SA[r+1]:])`. Bu keyingi qo‘shni konvensiyasi. Avvalgi Step Player esa oldingi qo‘shni konvensiyasidan foydalanadi: massivi n uzunlikda, birinchi elementi nol. Ularning qiymatlari bir indeksga siljigan. Formulani tanlaganda qaysi variant ishlatilganini aniq yozing. Bu darsdagi yangi jadval laboratoriyasi n−1 konvensiyasiga mos.

Masalan `banana` uchun SA `[5,3,1,0,4,2]`. LCP `[1,3,0,0,2]`. Oldingi qo‘shni konvensiyasida `[0,1,3,0,0,2]`. Satrning asli indeksidan LCP massiviga bevosita murojaat qilish mumkin emas; avval rank topiladi. Agar ikki so‘rov indeksi teng bo‘lsa, LCP butun o‘sha suffiks uzunligi `n−i`, oraliq minimum olish kerak emas. n bir bo‘lganda qo‘shni juft yo‘q, lekin o‘ziga so‘rov yaroqli. n nol bo‘lganda suffiks indeksli so‘rov yo‘q.

## Kasai algoritmi

Satr indekslari i=0 dan n−1 gacha ko‘rib chiqiladi. r=rank[i] orqali saralangan o‘rin aniqlanadi. r oxirgi bo‘lsa, keyingi suffiks yo‘q va h nolga qaytariladi. Aks holda `j=SA[r+1]`. h — oldingi moslikdan qolgan, allaqachon teng ekanligi kafolatlangan uzunlik. Taqqoslashni nol emas h dan boshlaymiz; chegaralar ichida va belgilar teng bo‘lsa h ortadi. Natija LCP[r] ga yoziladi. Keyingi i uchun h birga kamaytiriladi, lekin noldan past bo‘lmaydi.

```text
rank[SA[r]] = r
h = 0
for i = 0 .. n-1:
    r = rank[i]
    if r == n-1: h = 0; continue
    j = SA[r+1]
    while i+h < n and j+h < n and s[i+h] == s[j+h]:
        h += 1
    LCP[r] = h
    h = max(0,h-1)
```

Nima uchun j keyingi qadamda boshqa indeksga o‘zgarsa ham h−1 saqlanishi mumkin? Buning uchun saralangan satrlarning prefiks guruhlari xususiyatini ishlatamiz. Agar ikkita suffiks kamida h belgi umumiy prefiksga ega bo‘lsa, ularning birinchi belgisini olib tashlaganda kamida h−1 belgi qoladi. Keyingi qadamda yangi suffiksning bevosita keyingi qo‘shnisi, agar eski j+1 undan katta bo‘lsa, o‘sha interval ichida bo‘ladi va kamida shuncha prefiksga ega bo‘lishi kerak.

<details><summary>Kasai invariantining matematik isboti</summary>

Avval interval lemmasi: leksikografik tartiblangan x≤y≤z satrlar uchun x va z umumiy p prefiksga ega bo‘lsa, y ham p bilan boshlanadi. Aks holda y ning p dan birinchi farqli belgisi yoki erta tugashi uni x dan kichik yoki z dan katta qilib qo‘yadi, bu tartibga zid. Demak bir xil prefiksga ega satrlar uzluksiz interval hosil qiladi.

Endi i va j keyingi qo‘shni bo‘lib, h>1 bo‘lsin. Ularning birinchi belgisi teng, shuning uchun uni tashlab yuborganda `s[i+1:]` leksikografik jihatdan `s[j+1:]` dan kichikligicha qoladi. h>1 bo‘lgani uchun j+1 satr ichida. Ushbu ikki suffiks kamida h−1 belgini ulashadi. i+1 suffiksining saralangan keyingi qo‘shnisi ulardan hosil bo‘lgan intervalda joylashadi. Lemma bo‘yicha u ham umumiy h−1 prefiksga ega. h≤1 holatida nol uzunlikning tengligi trivial. Shu sabab keyingi bosqichda h−1 dan boshlash xavfsiz. Agar keyingi qo‘shni mavjud bo‘lmasa, nolga qaytarish to‘g‘ri. Induksiya orqali har bosqichda dastlabki h haqiqiy LCP dan oshmasligi, while tugaganda esa aynan maksimal mos uzunlikka yetishi isbotlanadi.

Vaqt: h har odatiy bosqichda ko‘pi bilan birga kamayadi. Bitta maxsus reset butun h ni nolga tushirishi mumkin, ammo u faqat bir marta yuz beradi; uning tushishi ko‘pi bilan n. Barcha kamayishlar yig‘indisi O(n). h manfiy emas, maksimal n; demak muvaffaqiyatli ortishlar jami O(n). Har i uchun ko‘pi bilan bitta muvaffaqiyatsiz taqqoslash qo‘shimcha O(n). SA avvaldan tayyor bo‘lsa Kasai O(n) vaqt va O(n) massivlar ishlatadi. SA qurilish vaqtini bunga qo‘shish kerak.

</details>

## Birinchi misol: banana bo‘yicha yurish

Quyidagi jadvalda h yangi iteratsiya boshlanishidagi qiymat, r saralangan o‘rin. Oxirgi ustun keyingi iteratsiyaga qoladigan h.

| i | r | j | boshlang‘ich h | topilgan LCP | keyingi h |
|---|---|---|---|---|---|
| 0 | 3 | 4 | 0 | 0 | 0 |
| 1 | 2 | 0 | 0 | 0 | 0 |
| 2 | 5 | yo‘q | 0 | — | 0 |
| 3 | 1 | 1 | 0 | 3 | 2 |
| 4 | 4 | 2 | 2 | 2 | 1 |
| 5 | 0 | 3 | 1 | 1 | 0 |

Bu yerda i=3 da `ana` va `anana` uch belgida mos tushadi. i=4 da `na` bilan `nana` solishtirilayotganda ikki belgini qaytadan o‘qish shart emas. i=5 da esa avvaldan bir belgi mosligi kafolatlangan. LCP qiymatlari i tartibida emas, r tartibidagi kataklarga yozilgani uchun yakuniy massiv `[1,3,0,0,2]` chiqadi.

## Istalgan suffikslar LCP si minimumga teng

Saralangan o‘rinlari a<b bo‘lgan ikki suffiksni olamiz. `lcp(SA[a],SA[b]) = min(LCP[a],...,LCP[b−1])`. Bu yerda chap chegara kiradi, o‘ng chegara kirmaydi. Isbot ikki tomonlama. Minimum h bo‘lsa, intervaldagi barcha yonma-yon suffikslar h belgigacha mos. Tenglik tranzitivligi orqali birinchi va oxirgisi ham h belgigacha mos. Demak so‘ralgan LCP kamida h. Aksincha chetdagi suffikslar t belgi umumiy prefiksga ega bo‘lsa, interval lemmasi bo‘yicha oradagi har biri ham shu t belgini ulashadi. Har qo‘shni LCP kamida t, demak minimum kamida t. Ikki tengsizlikdan aniq tenglik kelib chiqadi.

So‘rovlar kam bo‘lsa intervalni oddiy yurib minimum topish mumkin. Ko‘p so‘rovlar uchun segment daraxti O(log n), sparse table esa o‘zgarmas massivda O(1) javob beradi. Segment daraxti O(n) xotira, siyrak jadval O(n log n) xotira talab qiladi. Satr o‘zgarsa nafaqat LCP, balki SA ham o‘zgarishi mumkin; shunchaki segment daraxtidagi bitta LCP ni yangilash yetarli emas. Statik tuzilma tanlashdan oldin shartni tekshiring.

## Sparse Table qurish va ikkinchi misol

`st[k][i]` — LCP massivining i dan boshlangan uzunligi 2^k bo‘lgan intervalining minimumi. Birinchi qatlam asl LCP. Keyingi qatlam ikki qo‘shni teng uzunlikli intervalni birlashtiradi: `st[k][i]=min(st[k−1][i],st[k−1][i+2^(k−1)])`. Faqat massiv chegarasida to‘liq joylashadigan intervallarni hisoblaymiz.

| k | blok uzunligi | st qatori |
|---|---|---|
| 0 | 1 | 1 3 0 0 2 |
| 1 | 2 | 1 0 0 0 |
| 2 | 4 | 0 0 |

`banana` da i=1 va j=3 uchun ranklar 2 va 1. Minimum interval `[1,2)`, uzunlik bir, k=0, javob 3. i=2 va j=4 uchun ranklar 5 va 4, interval `[4,5)`, javob 2. i=0 va j=5 uchun ranklar 3 va 0, interval `[0,3)`. k=floor(log₂3)=1, chap blok `[0,2)`, o‘ng blok `[1,3)`; minimumlar 1 va 0, javob 0. Bu bloklar ustma-ust tushadi, lekin minimumni ikki marta hisoblash natijani buzmaydi.

<details><summary>RMQ formulasi va murakkablik isboti</summary>

D=r−l musbat bo‘lsin, k=floor(log₂D). Unda 2^k≤D<2^(k+1). Chap blok l dan boshlanadi, o‘ng blok r−2^k dan boshlanadi. Ikkisi interval ichida, ularning umumiy uzunligi D dan kam emas; orada bo‘shliq yo‘q. Birgalikda ular aynan so‘ralgan intervalni qoplaydi. Minimum idempotent amal: min(x,x)=x. Shuning uchun ustma-ust joydagi elementlar takrorlangan bo‘lsa ham natija o‘zgarmaydi. Ikki jadval qiymati va bitta min yetarli. Yig‘indi uchun ayni formulani ishlatish mumkin emas, chunki takrorlangan qism ikki marta qo‘shiladi.

Har qatlam ko‘pi bilan n katak, qatlamlar soni log n. Qurish O(n log n), xotira O(n log n). So‘rov uchun k ni Python int.bit_length yordamida, Java Integer.numberOfLeadingZeros yordamida yoki oldindan qurilgan log massivida topish mumkin. Butun sonning noldagi logi yo‘qligi uchun teng indeks holati alohida ishlanadi. Suzuvchi nuqtali log ishlatish katta sonlarda yaxlitlash xatosi berishi mumkin, butun sonli usul ishonchliroq.

</details>

## Kod tanlovi va amaliy kengaytmalar

Bu darsda birinchi dastur butun LCP massivini chiqaradi, ikkinchisi siyrak jadval yordamida ko‘p so‘rovlarga javob beradi. Har ikkisida taqqoslashli SA qurilishi mavjud, shuning uchun jami O(n log² n) tayyorgarlik; LCP bosqichining o‘zi O(n). Oldingi darsdagi radix yordamchisini almashtirsak tayyorgarlik O(n log n) bo‘ladi. Python ro‘yxatlari butun sonlarga havola saqlaydi, katta jadvalda xotira sarfi oshishi mumkin. Java int massivlarida har katak to‘rt baytga yaqin, obyekt ustama xarajatlari ham bor. n=200000 bo‘lsa logarifmik qatlamlar bir necha million katak hosil qiladi. Xotira chegarasini oldindan hisoblash muhim.

Ikki qism satrni leksikografik solishtirish uchun ularning boshlanish suffikslari LCP sini oling va ikki bo‘lak uzunligining minimumi bilan chegaralang. Agar umumiy prefiks eng qisqa bo‘lakni to‘liq qoplasa, uzunlik tartibni aniqlaydi; aks holda navbatdagi belgini solishtiring. Shu bilan tayyor RMQ dan keyin taqqoslash O(1), deterministik va kolliziyasiz bo‘ladi. Hash bilan LCP ikkilik qidiruviga nisbatan afzalligi shu, ammo tayyorgarlik va xotira qimmatroq.

## Tuzoqlar va olimpiada patternlari

- **TUZOQ:** n−1 va n uzunlikdagi LCP konvensiyalarini aralashtirmang.
- **TUZOQ:** i va j teng bo‘lganda bo‘sh interval minimumini so‘ramang.
- **TUZOQ:** while ichida ikkala suffiks chegarasini tekshiring.
- **TUZOQ:** h ni har safar nolga qaytarish Kasai tezligini yo‘qotadi.
- **TUZOQ:** sparse table minimum formulasini yig‘indi uchun ishlatmang.

“Ko‘p LCP so‘rovlari”, “ikki bo‘lakni tez leksikografik taqqoslash”, “eng uzun takrorlanuvchi bo‘lak” va “saralangan suffikslar orasidagi umumiy prefiks” patternlari shu darsga mos. Agar faqat bitta so‘rov bo‘lsa oddiy taqqoslash yetarli. Agar faqat maksimal qo‘shni LCP kerak bo‘lsa butun sparse table qurish ortiqcha, massivning maksimumini topish kifoya. Agar so‘rovlar bo‘lmasa LCP ni hisoblashdan keyin rank massivini ham ozod qilish mumkin.

## Mustaqil mashq

`aaaaa` uchun SA, rank va LCP ni yozing. i noldan boshlanganda h qanday o‘zgarishini kuzating. `abcde` uchun barcha qo‘shni LCP nol bo‘ladi; sparse table ning barcha kataklari ham nol. Keyin `mississippi` satrida i=1 va i=4 suffikslari orasidagi LCP ni avval qo‘lda, keyin laboratoriya orqali hisoblang. Natijalarni mustaqil sodda while sikli bilan tekshiring. Test generatorida har bir juft indeksni tasodifiy tanlash bilan birga teng indekslar, qo‘shni ranklar va eng uzoq ranklarni ham alohida sinang. Shunday qilib murakkab invariant ham, interval chegaralari ham tekshiriladi.

## So‘rovlarni loyihalash bo‘yicha qo‘shimcha misol

Faraz qilaylik matn o‘zgarmaydi, ammo har so‘rovda ikkita boshlanish va maksimal tekshiriladigan uzunlik beriladi. To‘liq suffikslar LCP si so‘ralgan chegaradan katta bo‘lishi mumkin. Shuning uchun javobni maksimal uzunlik bilan kesish lozim. Masalan `banana` satrida birinchi va uchinchi indeksdan boshlanadigan suffikslarning umumiy prefiksi uch belgidan iborat. Agar so‘rov faqat ikki belgini solishtirishni talab qilsa, natija ikki bo‘ladi. Shu asosda teng uzunlikdagi ikki bo‘lakning aynan tengligini tekshirish mumkin. Agar so‘ralgan uzunlik suffiks chegarasidan tashqariga chiqsa, masala formatiga qarab so‘rovni rad etish yoki oldindan chegarani tekshirish kerak. Bu xususiyat hash ishlatmasdan aniq tenglik so‘rovlarini bajarish imkonini beradi. Katta statik matnda bir xil tayyorgarlikni ko‘plab turli so‘rovlarda qayta ishlatish asosiy yutuqdir.
