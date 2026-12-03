# Eng uzun umumiy qism ketma-ketlik — LCS

## Intuitiv g‘oya va masala

Tasavvur qiling, ikkita musiqiy ketma-ketlik bor. Birinchi musiqada ayrim notalar, ikkinchisida esa boshqa notalar ortiqcha. Ikkalasidan ham ba’zi notalarni o‘chirib, qolgan notalarning tartibini saqlagan holda imkon qadar uzun umumiy kuy hosil qilmoqchimiz. Masalan, birinchi satr `abcbdab`, ikkinchisi `bdcaba` bo‘lsa, `bcba` ikkala satrda ham asl tartibda uchraydi. Belgilar orasida bo‘sh joy qolishi mumkin. Shu muammo eng uzun umumiy qism ketma-ketlik (longest common subsequence, LCS) deb ataladi. Qaysi belgilarni olib tashlashimizni oldindan bilmaganimiz sababli bu tanlovlarni tizimli ravishda hisoblash kerak.

Qism satr (substring) bilan qism ketma-ketlik (subsequence) farqini avval aniqlab oling. Qism satr uzluksiz interval, qism ketma-ketlik esa indekslari qat’iy o‘suvchi belgilar tanlovidir. `ace` satri `abcde` ning qism ketma-ketligi, ammo qism satri emas. Oldingi moduldagi suffiks avtomat eng uzun umumiy qism satrni chiziqli vaqtda topa oladi; u LCS uchun mos emas. LCS ikki satr bo‘yicha birgalikda qaror qabul qilishga asoslangan dinamik dasturlash (dynamic programming, DP) masalasidir.

## Qat’iy ta’rif va holat

S va T uzunliklari n va m bo‘lsin. W umumiy qism ketma-ketlik bo‘lishi uchun S dan va T dan uzunligi |W| bo‘lgan, qat’iy o‘suvchi indekslar ro‘yxati topilishi kerak; mos indekslardagi belgilar W ni hosil qiladi. Maqsad barcha bunday W orasida uzunlik maksimumini topish. Bo‘sh satr doim umumiy ketma-ketlik, shuning uchun yechim mavjud. Maksimum min(n,m) dan katta bo‘la olmaydi. Javobning o‘zi yagona bo‘lishi shart emas: `ab` va `ba` uchun `a` ham, `b` ham optimal.

Holat (state) sifatida D[i][j] ni tanlaymiz: S ning dastlabki i belgisi va T ning dastlabki j belgisi uchun maksimal uzunlik. i va j indeks emas, prefiks uzunligi. Demak, so‘nggi belgilar S[i−1] va T[j−1] bo‘ladi. Nol uzunlikdagi prefiks bilan umumiy ketma-ketlik faqat bo‘sh satr bo‘lishi mumkin. Shu sababli n+1 qator, m+1 ustun ajratamiz va birinchi qator hamda birinchi ustunni nolga tenglaymiz. Har bir katak bitta mustaqil kichik masalani anglatadi.

Agar oxirgi belgilar teng bo‘lsa, oldingi ikkita prefiksning optimal natijasiga bitta belgi qo‘shamiz. Aks holda ulardan kamida bittasini tashlashimiz kerak; ikkala yo‘nalishdan yaxshiroq natijani olamiz. `max` ikki muqobil yechimdan bittasini tanlaydi; yig‘indi ishlatilmaydi, chunki ikkala yechimni birga ulash tartibni buzishi mumkin.

```text
D[0][j] = D[i][0] = 0
for i = 1 ... n:
    for j = 1 ... m:
        if S[i-1] == T[j-1]: D[i][j] = D[i-1][j-1] + 1
        else: D[i][j] = max(D[i-1][j], D[i][j-1])
return D[n][m]
```

<details><summary>Matematik isbot: optimal qism tuzilishi</summary>

Induksiya i+j bo‘yicha yuritiladi. Bazaviy holatda prefikslardan biri bo‘sh, javob nol. Faraz qilaylik kichikroq prefikslar uchun barcha kataklar to‘g‘ri. Oxirgi belgilar turlicha bo‘lsa, umumiy ketma-ketlik ikkala oxirgi indeksni ishlata olmaydi. Chunki har ikkisi tanlangan bo‘lsa, ikkisi ham o‘z indekslar ro‘yxatida oxirgi turadi va bir xil W belgisiga mos kelishi kerak edi. Demak hech bo‘lmaganda bittasini olib tashlash optimal javobni yo‘qotmaydi. Yuqoridagi va chapdagi javoblar joriy prefikslar uchun ham yaroqli, shuning uchun ularning maksimumi ham quyi, ham yuqori chegara.

Oxirgi belgilar c ga teng bo‘lsin. Diagonal katak yechimiga c ni qo‘shish mumkin. Endi istalgan optimal W ni olaylik. Agar W bo‘sh bo‘lsa, c ning o‘zi mavjudligi sababli u optimal emas. Agar W oxirgi belgisi c bo‘lmasa, W oxirgi indekslarning hech birini ishlatmaydi, shu sabab c ni qo‘shib uzunroq javob olamiz; ziddiyat. Demak optimal W c bilan tugaydi. Uning oxirgi belgisini ikkala prefiksning aynan oxirgi indeksiga ko‘chirish mumkin, oldingi belgilar bundan oldin qoladi. Oxirgi c ni olib tashlaganda kichikroq ikkita prefiks uchun yaroqli ketma-ketlik qoladi. Uzunlik D[i−1][j−1]+1 dan katta emas. Ikkala chegara teng bo‘ldi va induksiya yakunlandi.

</details>

## Birinchi misol: jadvalni to‘ldirish

S=`abc`, T=`acb`. Dastlab barcha nol chegaralarni yozing. So‘ng qator bo‘yicha hisoblang. S ning birinchi belgisi a, T ning birinchi belgisi ham a: diagonal nolga bir qo‘shiladi. Ikkinchi qatordagi b oxirgi ustundagi b bilan teng, shuning uchun D[2][3]=D[1][2]+1=2. Uchinchi qatorda c ikkinchi ustundagi c bilan teng, D[3][2]=2. Oxirgi katakda ikkita yo‘nalish teng. Bu javobning kamida ikkita varianti borligini ko‘rsatadi, lekin har bir tenglik albatta turli yozilishlar beradi degani emas.

| i / j | ε | a | c | b |
|---|---:|---:|---:|---:|
| ε | 0 | 0 | 0 | 0 |
| a | 0 | 1 | 1 | 1 |
| b | 0 | 1 | 1 | 2 |
| c | 0 | 1 | 2 | 2 |

## Ikkinchi misol: javobni tiklash

Jadval uzunlikni beradi, lekin real masalada belgilarni ham chiqarish so‘ralishi mumkin. (n,m) katagidan boshlaymiz. Belgilar teng bo‘lsa, belgini javob ro‘yxatiga qo‘shib diagonal bo‘ylab yuramiz. Farqli bo‘lsa, qiymati hozirgiga teng bo‘lgan yuqori yoki chap katakni tanlaymiz. Tenglikda yuqoriga yurish deterministik natija beradi. Har yurishda i yoki j kamayadi, demak yo‘l tugaydi. Orqadan yig‘ilgan javobni teskarilash zarur.

| Holat | Belgilar | Amal | Yig‘ilgan teskari javob |
|---|---|---|---|
| (3,3) | c,b | yuqoriga (2,3) | ε |
| (2,3) | b,b | diagonal (1,2) | b |
| (1,2) | a,c | chapga (1,1) | b |
| (1,1) | a,a | diagonal (0,0) | ba |
| yakun | — | teskarilash | ab |

Boshqa tenglik qoidasida `ac` chiqishi mumkin. Ikkisi ham to‘g‘ri. Masala leksikografik eng kichik LCS ni so‘rasa, oddiy yuqoriga yurish yetarli emas. Suffiks DP va har harfning keyingi pozitsiyasi bilan eng kichik davomni tanlash kabi alohida rekonstruksiya kerak. Bir xil uzunlikdagi yechimlarning sonini hisoblash ham boshqa masala; yo‘llar soni bilan turli yozilishlar soni bir xil emas.

## Vaqt va xotirani optimallashtirish

Jadvalda n·m ichki katak bor, har biri doimiy amallar bilan hisoblanadi. Vaqt O(nm+n+m), xotira O((n+1)(m+1)). Rekonstruksiya ko‘pi bilan n+m qadam. n va m ikkalasi besh ming bo‘lsa, yigirma besh milliondan ortiq katak chiqadi. Java int massivining elementlari to‘rt bayt, Python ro‘yxatining har bir elementi esa obyektga havola bo‘lib, boshqa xarajatlar ham bor. Shu bois Python uchun ikki o‘lchamli jadval xotira limitiga tez yetishi mumkin. Faqat uzunlik kerak bo‘lsa, barcha qatorlarni saqlash shart emas. Oldingi qator, joriy qator va diagonal qiymatlar kifoya.

Bitta qatorli variantda d[j] o‘zgartirilishidan oldin yuqoridagi qiymat, d[j−1] esa allaqachon yangilangan chap qiymat. `diag` oldingi qatorning j−1 ustunini saqlaydi. Har katakdan so‘ng oldingi d[j] ni diag ga ko‘chiramiz. Satrlarni almashtirib qisqaroq satrni ustun qilamiz. Xotira O(min(n,m)+1) ga tushadi. Agar javobning o‘zi ham kerak bo‘lsa, bu qatorning o‘zi yetarli emas. Keyingi darsdagi Hirschberg g‘oyasi LCS uchun ham ishlaydi: o‘rta kesimda ikkita uzunlik yig‘indisini maksimal qilish orqali kichik masalalar topiladi.

## Tuzoqlar va chegara holatlari

- **Tuzoq 1.** Satrlar indeksi bilan prefiks uzunligini chalkashtirish. Birinchi qator nol, birinchi belgi i=1 holatiga to‘g‘ri keladi.
- **Tuzoq 2.** Belgilar teng bo‘lmaganda diagonalga noldan o‘tish. Bu eng uzun umumiy qism satr algoritmining formulasi, LCS esa yuqori yoki chap maksimumini saqlaydi.
- **Tuzoq 3.** Bir qatorli DP da eski diagonalni yozishdan oldin saqlamaslik. `aa` va `a` kabi kichik testlar ortiqcha belgi tanlanishini ko‘rsatadi.
- **Tuzoq 4.** Tiklangan ketma-ketlikni teskarilamaslik. Masalan `abc` va `abc` uchun `cba` umumiy qism ketma-ketlik emas.
- **Tuzoq 5.** Tenglikda har ikki yo‘nalishni qo‘shib sanash. Yo‘llar kesishishi va aynan bir ketma-ketlik bir necha marta hosil bo‘lishi mumkin.

## Olimpiada patternlari va kengaytmalar

Birinchi pattern: ikki satrdan belgilarni o‘chirib aynan bir xil satr qoldirish. Agar faqat o‘chirish ruxsat etilsa, eng kam jami o‘chirishlar n+m−2L. Ikkinchi pattern: ikki satrni qism ketma-ketlik sifatida o‘z ichiga oluvchi eng qisqa umumiy superketma-ketlik. Uzunligi n+m−L, chunki L ta mos belgini birga yozish mumkin. Uchinchi pattern: ikkita sonlar massivi orasidagi tartibni saqlagan umumiy elementlar. Belgilar tengligi sonlar tengligiga almashtiriladi, DP o‘zgarishsiz qoladi. To‘rtinchi pattern: ikkita permutatsiyada umumiy tartib. Elementlar noyob bo‘lsa, birinchi permutatsiya elementlarini ikkinchisidagi pozitsiyalarga almashtirib, eng uzun o‘suvchi ketma-ketlikni O(n log n) da topish mumkin. Takroriy elementlarda bitta indeks xaritasi yetarli emas.

Kichik alifbo va uzun satrlar uchun bit-parallel LCS usullari ham mavjud. Ular ko‘p katakni bitta mashina so‘zi yordamida yangilaydi, lekin rekonstruksiya uchun qo‘shimcha ish kerak. Masala cheklovlarini avval o‘qing: n,m ikki yuz ming bo‘lsa, umumiy kvadratik DP mos kelmaydi. Belgilar juftliklari siyrak yoki satrlar permutatsiya ekanligi kabi strukturaviy shartni qidiring.

## Mustaqil tekshirish va kodni tanlash

Birinchi dastur to‘liq jadval va tiklashni, ikkinchi dastur faqat uzunlikni hisoblashni o‘rgatadi. Kirish ikkita alohida qator: bo‘sh satr ham qator sifatida beriladi. Test uchun avval bir xil satrlar, keyin umumiy belgisi yo‘q satrlar, so‘ng takroriy belgili satrlarni yozing. Har natijada uzunlik n va m ning kichigidan oshmasligini tekshiring. Javob satrini ikki ko‘rsatkich yordamida har ikkala asl satrdan topish mumkinligini alohida tasdiqlang. Optimal uzunlikni kichik satrlarda indeks niqoblari bilan tekshiring. Bu oddiy oracle DP formulalariga tayanmaydi. Laboratoriyada ikkita satrni almashtirib, yuqori va chap kataklarning o‘zgarishini kuzating; natija simmetrik bo‘lsa ham tiklangan javob farqlanishi mumkin.

## Chuqurroq tahlil: teskari jadval va leksikografik tanlov

Agar masalada eng kichik optimal ketma-ketlik talab qilinsa, prefiks jadvalini emas, suffiks jadvalini qurish qulay. E[i][j] S ning i dan va T ning j dan boshlangan suffikslari uchun LCS uzunligi bo‘lsin. Chegaralar E[n][j]=0 va E[i][m]=0. Kataklarni katta indeksdan kichik indeksga qarab to‘ldiramiz. Oxirgi belgilar o‘rniga birinchi belgilar tengligini tekshiramiz. Endi i=j=0 dan boshlab qolgan optimal uzunlik L ni bilamiz. Alifbodagi harflarni kichikdan kattaga sinaymiz. Biror c uchun S dagi i dan keyingi eng erta uchrash p va T dagi j dan keyingi eng erta uchrash q ni topamiz. Agar ikkisi mavjud va E[p+1][q+1]=L−1 bo‘lsa, c ni javobga qo‘shish mumkin. Bu holda kichikroq harf yaroqli bo‘lmagan, shuning uchun tanlov leksikografik optimal. Qolgan masalaga p+1 va q+1 indekslaridan o‘tamiz.

Nega aynan eng erta uchrashlar yetarli? Faraz qilaylik keyinroq uchrashlar p' va q' optimal davomga imkon bergan. Eng erta p≤p' va q≤q' bo‘lgani uchun o‘sha davom avvalgi pozitsiyalardan ham mavjud. Qolgan uzunlik L−1 dan katta bo‘lishi mumkin emas, aks holda c bilan birlashtirib L dan uzun ketma-ketlik olardik. Demak eng erta juftlikni tekshirish yetarli. Keyingi pozitsiyalarni alohida jadvalda saqlasak, alifbo bo‘ylab qidiruv tez bo‘ladi. Ushbu kengaytma ikkala satrning uzunligi kichik va alifbo tartibi aniq bo‘lganda amaliy ahamiyatga ega; arxivdagi birinchi dastur esa istalgan optimal javobni qaytaradi.

Yana bir variant — eng qisqa umumiy superketma-ketlikni tiklash. LCS jadvali bo‘ylab orqaga yurishda teng belgini bir marta, yuqoriga yurilsa S ning oxirgi belgisini, chapga yurilsa T ning oxirgi belgisini qo‘shamiz. Chegaraga yetganda qolgan prefiksni ham qo‘shamiz. Natijani teskarilagach ikkala satr tartibi saqlanadi. Har diagonal qadam ikki asl belgini bitta chiqish belgisiga birlashtiradi, shuning uchun uzunlik n+m−L. Har qanday umumiy superketma-ketlikda ikkala satrning bir joyga moslangan belgilarini olsak umumiy qism ketma-ketlik hosil bo‘ladi; ular soni L dan oshmaydi. Demak bundan qisqaroq chiqish mavjud emas. Bu LCS qiymatini boshqa optimallashtirish masalasiga aylantirishning yaxshi namunasidir.

| S | T | LCS | O‘chirishlar | Superketma-ketlik uzunligi |
|---|---|---|---:|---:|
| abc | acb | ab | 2 | 4 |
| aa | a | a | 1 | 2 |
| ab | cd | ε | 4 | 4 |
| abc | abc | abc | 0 | 3 |

Mashqda har bir qator uchun haqiqiy eng qisqa superketma-ketlikni yozing va ikkala satr uning ichida tartib bilan uchrashini tasdiqlang. Shunda uzunlik formulasi bilan rekonstruksiya invariantini bir vaqtning o‘zida mustahkamlaysiz.
