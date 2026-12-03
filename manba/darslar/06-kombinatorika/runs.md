# Satr davrlari, Runs va Main–Lorentz

## Intuitiv g‘oya va masalani ajratish

Uzun matnda takrorlanuvchi naqshlarni topish uchun barcha qism satrlarni alohida tekshirish tabiiy, lekin bu usul katta kirish uchun qimmat. Musiqa ritmini tasavvur qiling: bir xil zarbalar ketma-ket qaytib kelishi mumkin. Har ikki yonma-yon takror uchun alohida yozuv yuritsak, bir xil ritmning ko‘plab nusxalarini takroran qayd qilamiz. Buning o‘rniga ritm qayerdan qayergacha davom etgani va uning eng qisqa davri nechta belgidan iborat ekanini yozish ancha ixcham. Satr algoritmlarida ikkita bog‘liq, ammo turli vazifa mavjud: barcha kvadrat qism satrlarni sanash yoki maksimal davriy intervallarni topish. Main–Lorentz algoritmi birinchi vazifaga bo‘lib yechish va Z-funksiya bilan yondashadi. Runs nazariyasi ikkinchi vazifa uchun ixcham tasvir beradi. Ularni bir xil deb qabul qilish ko‘p noto‘g‘ri javoblarning sababi.

Masalan, aaaa satrida uzunligi ikki bo‘lgan aa uch marta, uzunligi to‘rt bo‘lgan aaaa bir marta kvadrat sifatida uchraydi. Jami to‘rtta kvadrat interval mavjud. Lekin yagona maksimal davriy interval butun satr, eng kichik davri bir. Bir xil matndagi takrorlarni pozitsiyalar bilan sanash, turli yozilishlarini sanash va maksimal davriy intervallarni topish uch xil javob beradi. Ushbu darsdagi Java va Python dasturlari kvadrat intervallar sonini hisoblaydi; runs laboratoriyasi esa kichik satrlarda maksimal davrlarni ham bevosita tekshiradi. Optimal runs enumeratori boshqa algoritm bo‘lib, uning Lyndon ildizlariga tayangan g‘oyasini alohida o‘rganamiz.

## Qat’iy ta’riflar va chegaralar

Barcha intervallar [l,r) yarim ochiq. p musbat butun son intervalning davri bo‘lishi uchun har bir l≤i<r−p indeksda s[i]=s[i+p] bo‘lishi kerak. Eng kichik bunday p minimal davr (minimal period). Masalan, ababa satrining minimal davri ikki, lekin uzunligi besh ikkiga bo‘linmaydi. Demak davr bo‘lishi to‘liq nusxalarga ajralishni talab qilmaydi. Kvadrat (square substring) aynan xx shakldagi bo‘sh bo‘lmagan qism satr, uzunligi 2p. Bu yerda p yarim uzunlik, u minimal davr bo‘lishi shart emas. aaaa kvadrati uchun p=2 bo‘lsa ham minimal davr bir. Masala natijasini (l,p) juftliklari orqali hisoblaymiz, chunki r=l+2p yagona aniqlanadi.

Run — minimal davri p bo‘lgan, r−l≥2p shartini qanoatlantiruvchi va shu p davr bilan chapga ham, o‘ngga ham bitta belgi kengaytirib bo‘lmaydigan interval. Agar l>0 bo‘lsa s[l−1] va s[l+p−1] farqli bo‘lishi kerak. Agar r<n bo‘lsa s[r] va s[r−p] farqli bo‘lishi kerak. Satrning tashqi chegarasida taqqoslash yo‘q, shu taraf tabiiy ravishda maksimal. Run darajasi (exponent) uzunlikning minimal davrga nisbati; kasr bo‘lishi mumkin. Har kvadratni uning minimal davri bo‘yicha kengaytirib bir run ichiga joylashtirish mumkin. Kengayganda undan kichik davr paydo bo‘lsa u eski intervalda ham davr bo‘lardi, bu minimal davrga zid. Shuning uchun kengaygan intervalda minimal davr saqlanadi.

Runs teoremasi bo‘yicha uzunligi n bo‘lgan bo‘sh bo‘lmagan satrda runs soni n dan kichik; bu kvadratlar soniga qo‘yilgan chegara emas. Bir xil n ta harfdan iborat satrda har p uchun n−2p+1 ta kvadrat bor, p bir bilan floor(n/2) orasida. Yig‘indi floor(n²/4) ga teng. Hatto eng yaxshi algoritm ham ularni alohida chiqarishi kerak bo‘lsa kvadratik chiqish vaqtini chetlab o‘tolmaydi. Lekin faqat soni kerak bo‘lsa bir nechta startlarni bitta interval bilan ifodalash mumkin. Java da yig‘indi uchun long ishlatish zarur: yuz ming bir xil belgi ikki milliard besh yuz million kvadrat beradi, bu int chegarasidan katta.

## Sodda Z yordamidagi tayanch yechim

Har bir boshlanish i uchun s[i:] suffiksining Z-funksiyasini hisoblaymiz. Agar Z[p]≥p va 2p suffiks uzunligidan oshmasa, ikkita yonma-yon p uzunlikdagi bo‘lak aynan teng. Barcha i va p ni tekshirsak har kvadrat bir marta sanaladi. Vaqt O(n²), yordamchi xotira O(n), chunki har suffiksning Z massivi keyingi iteratsiyada tashlanadi. Brute force barcha bo‘laklarni bevosita taqqoslasa O(n³) vaqt talab qilishi mumkin. Z varianti kichik va o‘rta testlar uchun yaxshiroq, lekin yuz ming belgilik satrga mos kelmaydi. Avvalgi runs-basic kodi shu sodda usulni saqlaydi.

## Main–Lorentz: bo‘lib yechish

Satrni u va v qismlarga ajratamiz; m=|u|, n−m=|v|. Har kvadrat butunlay u ichida, butunlay v ichida yoki ajratish chegarasini qat’iy kesib o‘tadi. Birinchi ikki tur rekursiyada hisoblanadi. Uchinchi tur uchun yarim uzunlik p va ajratish nuqtasiga mos ikki tayanch indeksni tanlaymiz. Bir-biridan p masofadagi ikki joyni chap va o‘ngga qanchagacha mos kengaytirish mumkinligini hisoblasak, butun startlar intervalini birgalikda olamiz. Quyidagi formulalarda c mahalliy indeks, a va b moslik uzunliklari, x esa kvadratning chap mos bo‘lagi uzunligini ifodalaydi. Z massivida indeks chegaradan tashqarida bo‘lsa nol olinadi; Z[0] ham nol konvensiyasida.

Chap tur: kvadrat o‘rtasi m dan qat’iy oldin. p=m−c, c noldan m−1 gacha. Tayanchlar c va m. Ularning oldidagi mos belgilar soni a, tayanchlardan boshlanadigan mos belgilar soni b. Chapdagi x belgi va o‘ngdagi p−x belgi ikkala yarmida teng bo‘lsa kvadrat mavjud. Start c−x, oxir c−x+2p. Chap tur bo‘lishi uchun x≥1, chegarani kesish uchun x<p. Bundan lo=max(1,p−b), hi=min(p−1,a). O‘ng tur: o‘rta m yoki undan keyin. p=c−m+1, c m dan n−1 gacha. Tayanchlar m−1 va c. a ikkala tayanch belgilarini ham o‘z ichiga olgan chap moslik uzunligi, b esa ulardan keyingi o‘ng moslik uzunligi. Start m−x, oxir m−x+2p. x≥1 startning chap tomonda ekanini, x≤p o‘rtaning o‘ng tomonda ekanini ta’minlaydi. Bu safar lo=max(1,p−b), hi=min(p,a). Ikki turda ham hi<lo bo‘lsa guruh bo‘sh. Aks holda hi−lo+1 ta kvadrat bor.

## Z orqali mosliklarni tez olish

To‘rtta Z massivi yetarli: z1=Z(reverse(u)), z2=Z(v+'#'+u), z3=Z(reverse(u)+'#'+reverse(v)), z4=Z(v). Ajratgich # alifboda uchramaydi. Chap turda a=z1[p], b=z2[|v|+1+c]. Birinchi indeks teskari u ning m−1 va c−1 pozitsiyalaridan boshlanuvchi mos prefikslarini ifodalaydi. Ikkinchisi v ning prefiksi bilan u ning c dan boshlangan qismi orasidagi moslik. O‘ng turda a=z3[n+m−c], b=z4[p]. Teskari v ichidagi c ning indeksi n−1−c, teskari u va ajratgich uzunligi m+1, yig‘indi n+m−c. b esa v dagi p masofadagi prefiks mosligi. Mosliklar ayrim holatda tayanchlarning o‘z qism chegarasida to‘xtaydi; aynan shu cheklovlar tur shartlari uchun yetarli.

```text
count(s):
    if length(s)<2: return 0
    split s into u,v
    ans=count(u)+count(v)
    build z1,z2,z3,z4
    for c from 0 to n-1:
        compute p,a,b for left/right case
        lo=max(1,p-b)
        hi=min(a,p-1) if left else min(a,p)
        ans += max(0,hi-lo+1)
    return ans
```

<details><summary>To‘liqlik, takroriy sanamaslik va murakkablik isboti</summary>

Har kvadratning yarmi p va boshlanishi l bo‘lsa, o‘rtasi l+p. Agar kvadrat chegarani kesib o‘tsa va o‘rtasi m dan oldin bo‘lsa, ikkinchi yarimdagi m indeksga birinchi yarimdan m−p indeks mos keladi. Demak c=m−p majburiy. Birinchi yarim c−x dan boshlanadi, x=c−l yagona. O‘rtaning chapda bo‘lishi x>0 ni, kvadratning o‘ngda tugashi x<p ni beradi. Yarmidagi p belgining aynan x tasi tayanchlardan oldin, qolgan p−x tasi tayanchlardan boshlab mos kelishi kerak. Bu a≥x va b≥p−x bilan ekvivalent. Shunday qilib barcha chap kvadratlar formuladagi yagona c va x ga mos keladi; aksincha har ruxsat etilgan x haqiqiy kvadrat yaratadi.

Agar o‘rta m yoki undan keyin bo‘lsa, birinchi yarimdagi oxirgi chap belgi m−1 ning ikkinchi yarmidagi mos indeksi c=m−1+p. Bu safar x=m−l. Start chapda, o‘rta o‘ngda degani 1≤x≤p. Chapdagi x ta juftlik tayanchlarni ham o‘z ichiga oladi; qolgan p−x juftlik tayanchlardan keyin. Yana moslik shartlari zarur va yetarli. Chap va o‘ng tur o‘rta bo‘yicha ajratilgani uchun kesishmaydi. Rekursiyaning har tugunida faqat chegarani kesuvchi kvadratlar hisoblanadi; har kvadratni o‘z ichiga oluvchi eng kichik rekursiya tugunida u aynan bir marta kesuvchi bo‘ladi. Induksiya bilan count barcha kvadratlarni aniq sanaydi.

Har tugunda to‘rtta Z massivi va c sikli jami O(n). Ikki rekursiya qismi o‘lchami deyarli teng. Har chuqurlikda satr uzunliklari yig‘indisi n; chuqurlik log n. Natija O(n log n). Kod rekursiya natijalarini olgandan keyin ota Z massivlarini yaratadi, shuning uchun bir vaqtda yashovchi massivlar hamda rekursiya bo‘ylab nusxalarning umumiy uzunligi geometrik yig‘indi orqali O(n). Siqilgan guruhlarni saqlash O(n log n) bo‘lishi mumkin; faqat hisoblagichni saqlasak chiziqli xotira kifoya. Har bir guruhni individual startlarga ochish O(K) qo‘shimcha vaqt oladi.

</details>

## Birinchi qo‘lda misol: aaaa

| Rekursiya oralig‘i | Tur | p | a | b | lo | hi | Soni |
|---|---|---:|---:|---:|---:|---:|---:|
| [0,2) | O‘ng | 1 | 1 | 0 | 1 | 1 | 1 |
| [2,4) | O‘ng | 1 | 1 | 0 | 1 | 1 | 1 |
| [0,4) | O‘ng | 1 | 1 | 1 | 1 | 1 | 1 |
| [0,4) | O‘ng | 2 | 2 | 0 | 2 | 2 | 1 |

Faqat bo‘sh bo‘lmagan guruhlar keltirilgan. Natija to‘rt: [0,2), [1,3), [2,4), [0,4). Barcha interval ichida bir xil belgilar bor, maksimal run esa [0,4), p=1. Kvadratlar soni va runs soni farqlanadi. Ushbu misol ayniqsa chap turda hi=p bo‘lib qolishiga ruxsat bermaslik sababini ko‘rsatadi: kvadrat chegarani kesmasa ota tugun uni yana sanamasligi kerak.

## Ikkinchi qo‘lda misol: abaaba

| Oraliq | m | c (mahalliy) | p | a | b | lo..hi | Soni |
|---|---:|---:|---:|---:|---:|---|---:|
| [0,6) | 3 | 3 | 1 | 1 | 0 | 1..1 | 1 |
| [0,6) | 3 | 5 | 3 | 3 | 0 | 3..3 | 1 |

Chap va o‘ng aba bo‘laklarida kvadrat yo‘q. Chegarada aa va butun abaaba topiladi. [2,4) minimal davri bir, boshqa tarafdagi b lar kengayishni to‘xtatadi. [0,6) minimal davri uch, satr chegaralariga yetgan. Demak ikki run mavjud. Laboratoriyada boshqa guruhlarning hi<lo bo‘lishini ham kuzatish mumkin.

## Runs uchun Lyndon ildizi g‘oyasi

Minimal davri p bo‘lgan run ichida p uzunlikdagi ibtidoiy blok bor. Uning minimal siklik vakili Lyndon so‘zi. Standart va teskari alifbo tartibida eng uzun Lyndon boshlanishlarini aniqlash orqali potensial ildizlar topiladi. Har bir ildizning uzunligi p deb olinib, i va i+p orasidagi chap LCE (longest common extension) va o‘ng LCE yordamida maksimal p davrli interval olinadi. Agar chap moslik A, o‘ng moslik B bo‘lsa, [i−A,i+p+B) intervalining uzunligi p+A+B. Kvadrat mavjudligi A+B≥p orqali tekshiriladi. Takroriy nomzodlar birlashtiriladi. Bu yondashuv runs teoremasi va chiziqli algoritmlar uchun tayanch; oddiy Duval faktorizatsiyasi barcha kerakli ildizlarni o‘zi bermaydi. To‘liq optimal runs enumeratsiyasi uchun Lyndon massivlari, tez LCE va tegishli qamrov teoremasi talab qilinadi. Ushbu modulda runs tushuncha darajasida, laboratoriyada esa barcha kichik intervallarni tekshirish orqali aniq ko‘rsatiladi; Main–Lorentz kodi optimal siqilgan kvadrat hisoblashni bajaradi, runs chiqarmaydi.

## Tuzoq va olimpiada patternlari

- Tuzoq: kvadratning yarim uzunligini minimal davr deb olish. aaaa uchun ikkitasi farqli.
- Tuzoq: javobni int bilan saqlash. Son kvadratik o‘sishi mumkin.
- Tuzoq: bo‘sh satr uchun rekursiyani to‘xtatmaslik. Baza n<2 bo‘lishi zarur.
- Tuzoq: chegaradagi o‘rtani chap va o‘ng guruhga bir vaqtda kiritish. Yarim ochiq interval va hi formulasini saqlang.
- Tuzoq: barcha guruhlarni ochish va chiziqli logarifmik vaqt kutish. Natijani chiqarish xarajati masala shartiga bog‘liq.

Pattern: yonma-yon bir xil ikki bo‘lak necha marta uchraydi — kvadratlarni sanash. Pattern: eng uzun kvadrat — Main–Lorentz guruhidan maksimal 2p. Pattern: maksimal davriy oraliqlar so‘ralgan — runs va LCE. Pattern: kichik n da brute force etaloni — barcha (l,p) juftliklari. Avval javobning aynan qanday obyektga tegishli ekanini aniqlang; shundan keyin algoritm tanlang.

## Mashqlar va manbalar

Bir xil harflardan iborat satr uchun floor(n²/4) formulasini juft va toq n holatlarda alohida chiqarib ko‘ring. Keyin ababab satridagi barcha kvadrat intervallarni va maksimal run ni yozing. Har intervalni siqilgan guruhdan ochib, mustaqil belgima-belgi oracle bilan solishtiring. Faqat sanash natijasini tekshirish yetarli emas, chunki bitta kvadratni ikki marta sanab, boshqasini tashlab ketish ham xuddi shu yig‘indini berishi mumkin. Kichik sinovda interval to‘plami ham tekshiriladi. Katta testda esa bir xil belgilar uchun yopiq formula mustaqil javob beradi. Bo‘sh, bitta belgili va toq uzunlikdagi satrlarni unutmang. Amaliy tanlov sifatida kichik masalada Z tayanch kodidan boshlash, cheklov o‘sganda Main–Lorentz ga o‘tish mumkin. Har ikkala kodning bir xil formatga ega ekanligi ularni taqqoslashni osonlashtiradi. Laboratoriyada k1 va k2 ustunlaridan lo hamda hi ni o‘zingiz hisoblang, keyin son ustuni bilan solishtiring.

Qo‘shimcha manba: [Main–Lorentz algoritmi](https://cp-algorithms.com/string/main_lorentz.html) (formulalar va Z massivlari uchun ma’lumotnoma; kod bu loyihada sanashga moslashtirilgan). Runs teoremasi bo‘yicha Bannai va hammualliflarning [The Runs Theorem](https://arxiv.org/abs/1406.0263) maqolasida chuqurroq isbotlar berilgan.
