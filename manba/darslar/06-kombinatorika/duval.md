# Lyndon so‘zlari va Duval algoritmi

## Intuitiv g‘oya

Satrni shunchaki harflar yig‘indisi deb emas, ichki tartibga ega bo‘laklar ketma-ketligi sifatida ko‘rish ko‘plab murakkab masalalarni soddalashtiradi. Masalan, bir kitobni gaplarga ajratish uchun tinish belgilari kerak bo‘ladi, lekin satr algoritmlarida bunday tashqi yordamchi belgi bo‘lmasligi mumkin. Belgilar o‘rtasidagi leksikografik munosabatlarning o‘zi qayerda bo‘lish kerakligini aytib beradi. Lyndon faktorizatsiyasi (Lyndon factorization) ana shu g‘oyaga asoslanadi. Har qanday satr qat’iy xususiyatga ega so‘zlarning o‘smaydigan ketma-ketligiga yagona usulda ajratiladi. Har bir so‘z o‘zining barcha xos suffikslaridan kichik bo‘ladi. Bu bo‘laklar tasodifiy tanlanmaydi: ular satr ichidagi takrorlanish va tartibni bir vaqtda aks ettiradi.

Duval algoritmi ushbu ajratishni chiziqli vaqt ichida topadi. Har bir mumkin bo‘lgan bo‘linishni sinab ko‘rish shart emas. Uchta indeks bilan yurib, hali yakunlanmagan Lyndon bo‘lagini yoki uning takroriy nusxalarini kuzatamiz. Bitta belgi katta bo‘lsa yangi uzun Lyndon bo‘lagi paydo bo‘ladi, teng bo‘lsa takror davom etadi, kichik bo‘lsa avval topilgan bo‘laklar yakunlanadi. Avvalgi Booth darsida minimal siklik siljish uchun ikki nomzodni taqqoslagan edik. Duval ham minimal rotatsiya masalasini yecha oladi, lekin uning asosiy vazifasi bundan kengroq. Bu darsda algoritmning ikkala vazifasini alohida o‘rganamiz.

## Qat’iy ta’riflar

Lyndon so‘zi (Lyndon word) — bo‘sh bo‘lmagan, barcha bo‘sh bo‘lmagan xos suffikslaridan qat’iy leksikografik kichik satr. Masalan, ab, aab, abc, aabab so‘zlari ushbu shartga mos. ba mos emas, chunki a suffiksi undan kichik. aa ham mos emas, chunki a undan kichik va u takroriy so‘z. Bitta belgidan iborat so‘zning xos bo‘sh bo‘lmagan suffiksi yo‘q, shu sabab u har doim Lyndon. Bo‘sh so‘z esa Lyndon emas. Leksikografik taqqoslashda agar qisqa satr uzunining prefiksi bo‘lsa, qisqa satr kichik hisoblanishini unutmang.

Ekvivalent ta’rif: Lyndon so‘zi ibtidoiy (primitive) va barcha notrivial siklik siljishlaridan qat’iy kichik. Ibtidoiy so‘z qisqaroq so‘zning butun darajasi emas. abab minimal rotatsiyalardan biri bo‘lsa ham Lyndon emas, chunki ikki ab blokidan tashkil topgan va ikkinchi siljish o‘zgarmaydi. Qat’iy kichiklik talabini olib tashlasak, ko‘plab davriy so‘zlar noto‘g‘ri Lyndon sifatida qabul qilinadi. Bir so‘zning barcha rotatsiyalaridan kichikligi bilan barcha suffikslaridan kichikligi orasidagi bog‘lanish leksikografik taqqoslashning birinchi farqli belgi xususiyatidan kelib chiqadi. Agar suffiks prefiksga teng bo‘lib tugasa, qisqa suffiks ustun; shunday chegara Lyndon so‘zida bo‘lmaydi.

Chen–Fox–Lyndon teoremasi bo‘yicha istalgan bo‘sh bo‘lmagan s so‘zi w1 w2 ... wk ko‘rinishda yagona ajratiladi, bunda har wi Lyndon va w1 ≥ w2 ≥ ... ≥ wk. Bu tartib qat’iy kamayishi shart emas. Masalan, ababab satrining faktorlari ab, ab, ab. Agar qat’iy kamayish talab qilinsa bu satr uchun teorema buzilar edi. Bo‘sh satrning faktorizatsiyasi bo‘sh ro‘yxat. Faktorlar uzunligi turlicha bo‘lishi mumkin, lekin ularning birlashmasi aynan asl satr bo‘lishi shart.

## Asosiy lemma va faktorizatsiya isboti

<details><summary>Lyndon so‘zlarining birlashishi va yagona ajratish</summary>

Agar u va v Lyndon so‘zlari bo‘lib u leksikografik v dan kichik bo‘lsa, uv ham Lyndon bo‘ladi va uv < v. Nega? u v ning prefiksi bo‘lmasa, u va v ning birinchi farqi uv bilan v ning tartibini ham hal qiladi. u v ning xos prefiksi bo‘lsa, v=ux deb yozamiz. v Lyndon bo‘lgani uchun v<x; shu sabab uv=u v < u x=v. Endi uv ning xos suffiksini qaraymiz. Agar u v ichidan boshlangan bo‘lsa, u v ning o‘zi yoki undan katta suffiks, demak uv dan katta. Agar suffiks u ichida boshlangan bo‘lsa, u ning xos suffiksi a bo‘lib qolgan qism av. u<a, va a qisqaroq bo‘lgani sabab u uning prefiksi bo‘la olmaydi; a ham u ning prefiksi bo‘la olmaydi, chunki unda a kichik bo‘lardi. Shuning uchun birinchi farq saqlanib uv<av. Demak barcha xos suffikslar katta.

Mavjudlikni sodda konstruksiya bilan ko‘rsatish mumkin. Avval har bir belgini alohida Lyndon faktor deb oling. Yonma-yon u<v bo‘lgan faktorlar uchrasa, ularni uv ga birlashtiring. Lemma bo‘yicha yangi faktor ham Lyndon. Har bir birlashish faktorlar sonini bittaga kamaytiradi, shuning uchun jarayon chekli. Oxirida birorta o‘suvchi qo‘shni juft qolmaydi va talab etilgan o‘smaydigan faktorizatsiya hosil bo‘ladi. Bu isbotdan olingan sodda algoritm satrlarni ko‘p nusxalashi mumkin; Duval aynan shu tuzilishni tezroq topadi.

Yagonalik uchun o‘smaydigan faktorizatsiyaning oxirgi faktori butun satrning leksikografik eng kichik bo‘sh bo‘lmagan suffiksi ekanini ko‘rsatamiz. Oldingi faktorning ichidan boshlangan suffiksning birinchi bo‘lagi o‘sha faktordan katta, demak oxirgi faktordan ham katta. Faktor chegarasidan boshlangan suffiks esa oxirgi faktordan kichik bo‘lolmaydi: boshlang‘ich faktor kattaroq yoki teng, tenglikda davomiy satr uzunroq. Agar oxirgi faktor boshlang‘ich bo‘lakning prefiksi bo‘lsa ham uzunroq suffiks katta bo‘ladi. Shunday qilib eng kichik suffiks oxirgi faktor bilan aynan teng. U yagona satr uzunligiga ega bo‘lgani sabab uning boshlanishi ham yagona. Uni olib tashlaymiz va qolgan prefiks uchun induksiyani qo‘llaymiz. Har bosqichda oxirgi faktor majburiy tanlanadi, demak butun faktorizatsiya yagona.

</details>

## Duval indekslari va algoritm

Tashqi i — hali faktorizatsiya qilinmagan bo‘lakning boshi. j — tekshirilayotgan keyingi belgi. k — j bilan taqqoslanayotgan avvalgi belgi. Har yangi bosqichda j=i+1 va k=i. Ichki sikl j<n va s[k]≤s[j] bo‘lganida davom etadi. Teng belgida k birga oshadi. Qat’iy kichik s[k] bo‘lsa, tekshirilgan prefiksning yangi uzun shakli Lyndon asosga aylanadi, k=i ga qaytadi. Har ikkala holatda j oldinga boradi. Agar s[k]>s[j] bo‘lsa yoki j chegaraga yetsa, d=j−k uzunlikdagi Lyndon asos aniqlangan bo‘ladi. i≤k sharti ostida d uzunlikdagi faktorlarni chiqaramiz va i ni d ga oshiramiz.

```text
while i < n:
    j=i+1; k=i
    while j<n and s[k]<=s[j]:
        if s[k]<s[j]: k=i
        else: k=k+1
        j=j+1
    d=j-k
    while i<=k:
        emit s[i:i+d]
        i=i+d
```

<details><summary>Duval invariantining matematik asosi</summary>

Ichki siklning har bir bosqichida ko‘rilgan t=s[i:j] bo‘lagi w ning bir yoki bir nechta to‘liq nusxasi va ehtimol oxirgi xos prefiksidan tashkil topadi, bunda w Lyndon va |w|=j−k. Boshlanishda t bitta belgi, demak invariant bajariladi. s[j]=s[k] bo‘lsa, takrorning navbatdagi belgisi tasdiqlanadi. d o‘zgarmaydi, j va k birga oshadi. Agar s[j]>s[k] bo‘lsa, t ga yangi belgi qo‘shilgan uzun so‘z Lyndon bo‘ladi: uning ichidagi siljishlar w ning ichidan boshlansa w ning minimal suffiks xususiyati orqali kattaroq; w chegarasidan boshlansa takror bo‘yicha siljigan taqqoslash oxirida avvalgi k belgisi bilan yangi kattaroq belgi farq qiladi, uzun so‘zning boshlanishi ustun bo‘ladi. Shu sabab k ni i ga qaytarib butun yangi bo‘lakni bitta asos sifatida saqlaymiz.

Agar yangi belgi k dagidan kichik bo‘lsa, yangi bo‘lak avvalgi asosni uzaytirib Lyndon bo‘lolmaydi: aynan takrorning boshlanishidan siljigan suffiks birinchi farqda undan kichik bo‘ladi. Shunday qilib hozirgi asosning to‘liq nusxalarini keyingi faktordan ajratish mumkin. Chegara qadamida i≤k bo‘lgan boshlanishlar barcha to‘liq nusxalarga mos keladi; qoldiq xos prefiks keyingi tashqi bosqichda qayta ko‘riladi. Keyingi faktor w dan katta bo‘la olmaydi: u qoldiq prefiks va kichikroq buzuvchi belgi bilan boshlanadi yoki satr oxiridagi qisqa prefiks bo‘ladi. Demak chiqarilgan faktorlar o‘smaydigan, har biri Lyndon. Yagonalik teoremasi orqali bu aynan talab etilgan ajratish.

Murakkablikda bir tashqi bosqichda q ta to‘liq nusxa chiqarilib, eng ko‘pi d−1 qoldiq belgi qayta ishlanadi. Ichki ko‘rilgan uzunlik qd+r, bunda r<d. Chiqarilgan uzunlik qd va q≥1, shuning uchun qd+r<2qd. Barcha bosqichlarda chiqarilgan uzunliklar yig‘indisi n. Har bir bosqichning taqqoslashlari o‘sha ko‘rilgan uzunlikdan oshmaydi. Demak jami O(n). Indekslar uchun doimiy yordamchi xotira kifoya; faktorlar matnini nusxalab chiqarish uchun n ga proporsional xotira talab qilinishi mumkin.

</details>

## Birinchi qo‘lda misol: ababbab

| i | j | k | Qaror |
|---:|---:|---:|---|
| 0 | 1 | 0 | a<b, yangi asos |
| 0 | 2 | 0 | a=a, k oshadi |
| 0 | 3 | 1 | b=b, k oshadi |
| 0 | 4 | 2 | a<b, k=0 |
| 0 | 5 | 0 | a=a |
| 0 | 6 | 1 | b=b |
| 0 | 7 | 2 | Oxir, d=5 |
| 5 | 6 | 5 | a<b |
| 5 | 7 | 5 | Oxir, d=2 |

Natija ababb va ab. Birinchi faktor ikkinchisidan katta, chunki ab uning prefiksi. ababb ning suffikslari babb, abb, bb, b. Eng kichigi abb bo‘lsa ham ababb undan kichik, uchinchi belgida a va b farqlanadi. Demak ikkala faktor Lyndon. Jadvalda j satr uzunligiga tenglashganda s[j] o‘qilmasligi muhim. Bu misolda oxirgi ikki belgi avval ko‘rilib, so‘ng yangi bosqichda yana hisoblanadi. Chiziqli isbot aynan shunday qayta ko‘rishlarni hisobga oladi.

## Ikkinchi qo‘lda misol: ababab

| j | k | Belgilar | Qaror |
|---:|---:|---|---|
| 1 | 0 | a,b | k=0 |
| 2 | 0 | a,a | k=1 |
| 3 | 1 | b,b | k=2 |
| 4 | 2 | a,a | k=3 |
| 5 | 3 | b,b | k=4 |
| 6 | 4 | Oxir | d=2 |

Chiqarish i=0,2,4 bo‘lganda davom etadi. Uchta ab faktor olinadi. Agar ichki sikldan chiqishda faqat bitta faktor chiqarilsa ham natija oxirida topilishi mumkin, lekin davriy satrda har safar qolgan satr qayta ko‘rilib vaqt kvadratiklashadi. Aynan i≤k bo‘yicha bir yo‘la barcha to‘liq faktorlarni chiqarish optimal murakkablikni beradi. Bu misol katta bir xil belgili satrlar uchun ham mos: d=1 va barcha belgilar bir tashqi bosqichda chiqariladi.

## Minimal siklik siljish

Duvalni t=s+s ustida bajaramiz, lekin tashqi i<n bo‘lgan bosqichlargacha yuramiz. Har bosqich boshidagi i ni ans ga yozamiz. Oxirgi shunday blok boshlanishi minimal rotatsiyani beradi. Sababi faktorizatsiyadagi keyingi Lyndon faktorlar oldingilaridan kichik yoki teng. Bitta faktor ichidan boshlanadigan suffiks faktorning o‘zidan katta; bir xil faktorlar takrorlanganda ularning to‘liq aylana vakillari teng bo‘lishi mumkin. Ikki nusxaning o‘rtasini kesuvchi yoki o‘rtada tugaydigan oxirgi faktorlar guruhi eng kichik mumkin bo‘lgan boshlanishni beradi. Algoritm ichki siklini n da emas, 2n da chegaralaymiz, chunki haqiqiy rotatsiya o‘rtadan o‘tib davom etadi. Natija t[ans:ans+n]. Masalan, baca uchun ans uch, natija abac. To‘liq faktorizatsiya chiqarish kerak emas, faqat d uzunlikdagi siljishlar saqlanadi.

## Tuzoqlar, patternlar va variantlar

- Tuzoq: Lyndon ta’rifida xos suffiksni bo‘sh suffiks bilan aralashtirish. Bo‘sh satr hamma satrdan kichik, shuning uchun uni kiritish hech qanday Lyndon so‘z qoldirmaydi.
- Tuzoq: ichki siklda qat’iy kichik shartini ishlatish. Teng belgilar takroriy faktorlarni topishga imkon beradi.
- Tuzoq: d=j−i deb hisoblash. Takror paytida j−k kerak, j−i butun ko‘rilgan bo‘lak uzunligi.
- Tuzoq: i≤k o‘rniga i<k yozish. Oxirgi to‘liq nusxa tashlanib ketishi yoki i umuman siljimasligi mumkin.
- Tuzoq: Java da barcha faktorlarni String konkatenatsiya bilan yig‘ish. StringBuilder yoki StringJoiner ishlatish chiziqli chiqish xarajatini saqlaydi.

Pattern: masala satrni leksikografik o‘smaydigan kanonik bloklarga ajratishni so‘rasa Duvalni o‘ylang. Pattern: aylana bo‘yicha minimal o‘qish so‘ralsa Booth yoki Duval yetarli. Pattern: ibtidoiy davriy blokning qat’iy minimal rotatsiyasi kerak bo‘lsa Lyndon xususiyatini qo‘llang. Pattern: maksimal davriy intervallarni topishda Lyndon ildizlari muhim vosita bo‘ladi, keyingi darsda bu bog‘lanishni ko‘ramiz. Duval barcha runs larni bevosita qaytarmaydi; faktorizatsiya va maksimal takrorlanish boshqa masalalar.

## Mustaqil tekshiruv

Kichik satrlar uchun barcha bo‘linishlarni rekursiv tekshiring. Har bo‘lakning barcha xos suffikslarini solishtirib Lyndonligini aniqlang va qo‘shni faktorlar tartibini tekshiring. Yagonalik sabab faqat bitta mos bo‘linish bo‘ladi. Bu oracle optimal Duval mantiqini takrorlamaydi. Katta satrda faktorlardan asl satrni qayta yig‘ish, ularning uzunliklari yig‘indisini hisoblash va ikkita minimal rotatsiya dasturini solishtirish foydali. Biroq kichik mustaqil testlarni bu bilan almashtirmang. Laboratoriyada ababbab, ababab, bbaaa va bir xil belgili satrlarni kiriting. Har qadamda d ni hisoblamasdan oldin keyingi faktor uzunligini bashorat qiling. Algoritmni tushunganingizni tekshirish uchun j va k ning ayirmasi tenglikda o‘zgarmasligi, katta belgi ko‘rilganda esa nega yangi uzun asos hosil bo‘lishini o‘z so‘zlaringiz bilan izohlang. Keyin teskari alifbo tartibida maksimal vakilga mos variant yozing va oddiy saralash oracle bilan sinang.

Qo‘shimcha o‘qish: [Duval va Lyndon faktorizatsiyasi](https://cp-algorithms.com/string/lyndon_factorization.html). Bu darsdagi isbot, kod va misollar birgalikda algoritmni mustaqil tushunish uchun mo‘ljallangan.
