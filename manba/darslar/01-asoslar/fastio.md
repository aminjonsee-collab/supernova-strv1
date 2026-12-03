# Tez kiritish va chiqarish (Fast I/O)

## Dars maqsadi va intuitiv g‘oya

Bir million xatni alohida-alohida yetkazish bilan ularni qutilarga yig‘ib, bir safarda olib borish o‘rtasida katta farq bor. Kompyuterda kiritish va chiqarish (input/output, I/O) jarayonlari ham shu fikrga yaqin. Har bir kichik amal uchun tashqi oqimga murojaat qilish, matnni tahlil qilish va javobni yozish qo‘shimcha xarajat keltiradi. Bufer (buffer) yordamida ko‘p belgini birgalikda o‘qish yoki yozish bu xarajatlarni kamaytiradi. Algoritmingiz chiziqli bo‘lsa ham, noto‘g‘ri kiritish usuli TLE berishi mumkin. Biroq tez I/O kvadratik algoritmni chiziqli algoritmga aylantirmaydi.

Olimpiadada standart kirish (standard input, stdin) masala ma'lumotlarini beradi, standart chiqish (standard output, stdout) esa tekshiruvchiga javob yuboradi. Dastur odatda foydalanuvchidan tugma bosishini kutmaydi, ekranga savol matnini chiqarmaydi. Faqat shartdagi formatni o‘qib, aniq talab qilingan javobni chiqaradi. Bu darsda qatorlar va tokenlarni farqlash, Python va Java da samarali o‘qish, xotirani nazorat qilish, bo‘sh qatorlarni to‘g‘ri saqlash hamda chiqishni yig‘ishni o‘rganamiz.

## Qat'iy ta'riflar

Token (token) — ajratuvchi belgilar bilan bo‘lingan ma'lumot bo‘lagi; ko‘p masalalarda ajratuvchilar bo‘shliq, tab va qator yakunidir. Qator (line) esa newline bilan tugaydigan matn bo‘lagi bo‘lib, uning ichidagi bo‘shliqlar ma'lumotning bir qismi bo‘lishi mumkin. `12 34` qatorida ikkita son tokeni mavjud, lekin u bitta qator hisoblanadi. Agar masalada jumla yoki bo‘sh satr berilsa, token o‘qish uning mazmunini buzishi mumkin.

EOF (end of file) — oqim tugaganini bildiruvchi holat. Python `readline()` bo‘sh string qaytarsa, EOF bo‘lgan; haqiqiy bo‘sh qator esa odatda `\n` sifatida keladi. Java BufferedReader `readLine()` metodi EOF da null, bo‘sh qatorda `""` qaytaradi. Bu farq muhim: bo‘sh qatorni EOF deb o‘ylash qolgan testlarni tashlab ketadi. Agar q ta qator berilgan bo‘lsa, aynan q marta o‘qish kifoya, ortiqcha taxmin kerak emas.

Python da `input()` qulay, lekin ko‘p chaqiruv bo‘lganda `sys.stdin.readline` odatda yengilroq tanlov. `sys.stdin.buffer.read()` butun kirishni baytlar shaklida oladi, `.split()` oqimni tokenlarga bo‘ladi. Bu usul butun kirish xotiraga sig‘adigan va tokenlarga ajratish xavfsiz bo‘lgan masalalarda foydali. Unicode belgilari kerak bo‘lsa, matnli oqim yoki aniq UTF-8 dekodlash ishlatiladi. Baytlar bilan str ni aralashtirib yuborish tenglik natijasini o‘zgartiradi: `b'a'` va `'a'` Python da teng emas.

Java da `Scanner` kiritish formati bilan ishlashni osonlashtiradi, ammo katta kirishda uning token tahlili qimmat bo‘lishi mumkin. `BufferedReader` qatorlarni buferlab o‘qiydi. `StringTokenizer` qatorni tokenlarga ajratish uchun ishlatilishi mumkin. `BufferedInputStream` asosida yozilgan tez o‘quvchi sonlarni baytlardan to‘g‘ridan to‘g‘ri yig‘ishi mumkin, lekin manfiy son, EOF va katta qiymat chegaralarini to‘g‘ri boshqarishi shart. Boshlovchi uchun BufferedReader va kerak bo‘lganda StringTokenizer ko‘pincha yetarli.

## Kirish formatini tanlash

| Masala formati | Tavsiya etiladigan usul | Sabab |
|---|---|---|
| Bitta so‘z | input() yoki readLine() | Oddiy va aniq |
| Bo‘shliqli qator | readline / BufferedReader | Bo‘shliqlar saqlanadi |
| Ko‘p butun sonlar | buffer.read().split() / token o‘quvchi | Qator chegarasi muhim emas |
| Juda katta oqim | Qatorma-qator o‘qish | Xotira sarfi nazorat qilinadi |
| Ko‘p javob | join / StringBuilder | Chiqish birgalikda yoziladi |
| Interaktiv masala | Zarur joyda flush | Hakam javob kutayotgan bo‘lishi mumkin |

Avval shartni o‘qing, keyin shablonni tanlang. Hamma masalada tezroq deb butun kirishni `.split()` qilish to‘g‘ri emas. Masalan, satr boshidagi bo‘shliq ham harf kabi sanalsa, tokenlash asl ma'lumotni tiklab bo‘lmaydigan tarzda yo‘qotadi. Aksincha bir millionta son bitta qatorga joylashtirilishi mumkin bo‘lsa, qatorma-qator o‘qib aynan bir qatorda n ta son bo‘lishini taxmin qilish xato bo‘ladi.

## Misol 1: bo‘shliqli va bo‘sh qatorlar

Birinchi masalada q beriladi, keyingi q satrning uzunligini chiqarish kerak. ASCII matnlar bilan ishlaymiz, bo‘shliq ham belgi hisoblanadi. Quyidagi kirishda uchta satr bor: `ab cd`, bo‘sh satr va `xyz`. Qator yakuni mazmunga kirmaydi.

```text
3
ab cd

xyz
```

| Iteratsiya | O‘qilgan qiymat | Uzunlik | Yig‘ilgan javoblar |
|---:|---|---:|---|
| 1 | ab cd | 5 | 5 |
| 2 | bo‘sh satr | 0 | 5, 0 |
| 3 | xyz | 3 | 5, 0, 3 |

Natija uchta alohida qatorda 5, 0, 3 bo‘ladi. Agar butun kirishni `.split()` orqali bo‘lsak, `ab`, `cd`, `xyz` tokenlariga ega bo‘lamiz; bo‘sh qator yo‘qoladi. Demak bu yerda token o‘qish formatga mos kelmaydi. Qator oxiridagi `\n` belgisi olib tashlanishi kerak, ammo `strip()` yordamida barcha bo‘shliqlarni o‘chirish noto‘g‘ri. `read().splitlines()` bu o‘quv dasturidagi oddiy ASCII qatorlar uchun qulay, lekin butun kirishni xotirada saqlaydi.

## Misol 2: tokenlar qatorlar bo‘yicha tarqalgan

Ikkinchi masalada n ta butun son berilgan va ularning yig‘indisini chiqarish kerak. Sonlar qanday qatorlarga ajratilgani ahamiyatsiz. Bu satr algoritmlari bilan ishlashdagi indekslar va ko‘p so‘rovlar uchun umumiy tayanch shablon.

```text
5
10 -2
7 0
5
```

| Token | Qiymat | Qisman yig‘indi |
|---:|---:|---:|
| 1 | 10 | 10 |
| 2 | -2 | 8 |
| 3 | 7 | 15 |
| 4 | 0 | 15 |
| 5 | 5 | 20 |

Yakuniy javob 20. Agar `map(int, input().split())` ni bir marta ishlatsak, faqat 10 va -2 keladi. Qolgan sonlar keyingi qatorlarda qoladi. Token oqimini yaratish bu muammoni hal qiladi. Java da StringTokenizer tugaganda keyingi qatorni olish mumkin; bo‘sh qator bo‘lsa, token topilguncha o‘qish davom etadi. Python da baytlar uchun `int(b'-2')` ishlaydi, shuning uchun har tokenni avval str ga aylantirish majburiy emas.

## Psevdokod

```text
n ← keyingi tokenni butun songa aylantir
sum ← 0
n marta:
    x ← keyingi tokenni butun songa aylantir
    sum ← sum + x
sum ni chiqar
```

Qator uzunliklari masalasida esa `next_token` o‘rniga `next_line` ishlatiladi. Har o‘qilgan qatorning uzunligi javoblar ro‘yxatiga qo‘shiladi, oxirida newline bilan birlashtiriladi. Qatorlar soni oldindan ma'lum bo‘lsa, EOF ni tekshirish algoritmning normal ishlashi uchun kerak bo‘lmasligi mumkin, lekin noto‘g‘ri kirishga qarshi foydali himoya hisoblanadi.

## To‘g‘rilik isboti

<details><summary>Tokenlarni o‘qish va yig‘indi invariantining isboti</summary>

Faraz qilaylik, kirish shartga mos va birinchi token n dan keyin aynan n ta son bor. Token o‘quvchi har chaqiruvda keyingi ishlatilmagan tokenni qaytaradi; ajratuvchilarni o‘tkazib yuborish tokenlarning tartibini o‘zgartirmaydi. Shuning uchun i marta o‘qilgandan keyin birinchi i ta son aynan bir martadan ishlatilgan bo‘ladi.

Invariant: i iteratsiyadan keyin sum qiymati x_1+...+x_i ga teng. Dastlab i=0, sum=0, bo‘sh yig‘indi ham nol. Navbatdagi token x_(i+1) ni qo‘shamiz, natijada invariant saqlanadi. n iteratsiyadan keyin sum barcha berilgan sonlarning yig‘indisiga teng. Buferlash faqat fizik o‘qish usulini o‘zgartiradi, tokenlarning mantiqiy ketma-ketligini o‘zgartirmaydi. Shuning uchun buferli va oddiy o‘quvchi bir xil shart ostida bir xil javob beradi.

Qatorli masala uchun invariant: i qator qayta ishlangach, javob ro‘yxati aynan birinchi i qatorning uzunliklarini o‘sha tartibda saqlaydi. Har bosqichda bir qator o‘qib, uning uzunligini oxiriga qo‘shish invariantni saqlaydi. Yakuniy join elementlar tartibini o‘zgartirmaydi va faqat ajratuvchi newline qo‘shadi. Demak natija formatga mos.

</details>

## Murakkablik va xotira tahlili

N kirishdagi jami belgilar yoki baytlar soni, Q chiqish hajmi bo‘lsin. Har bir baytni kamida bir marta o‘qish kerak, shuning uchun O(N+Q) vaqt tabiiy chegara hisoblanadi. Butun kirishni o‘qib tokenlarga bo‘lish O(N) xotira olishi mumkin; token obyektlari va ro‘yxatning qo‘shimcha xarajatlari ham bor. Java BufferedReader bilan oqimdan o‘qish bir vaqtning o‘zida faqat joriy qatorni va kichik buferni saqlashga imkon beradi. Agar natija yig‘indidan iborat bo‘lsa, qo‘shimcha xotira juda kichik bo‘ladi.

Chiqish ro‘yxatga yig‘ilganda Q uzunlikdagi javob xotirada turadi. Juda katta chiqish uchun har bir javobni buferlangan yozuvchiga yuborish yoki bo‘laklab chiqarish ma'qul. Bitta `print` yoki `System.out.println` chaqiruvi doim fizik tizim chaqiruviga teng degan fikr noto‘g‘ri; ichki buferlash va muhit farq qiladi. Amaliy tezlikni benchmark orqali o‘lchash kerak. Biroq ko‘p kichik chaqiruv va ko‘p obyekt yaratishning oldini olish odatda foydali.

## Variantlar va kengaytmalar

Bir nechta test holati berilsa, avval t ni o‘qib, har test uchun alohida `solve` chaqirish mumkin. Har chaqiruv faqat shu testga tegishli tokenlarni iste'mol qilishi kerak. Agar t ni o‘qiganingizdan keyin token oqimini qayta yaratib yuborsangiz, oldindan o‘qilgan ma'lumot yo‘qolishi mumkin. Bitta umumiy o‘quvchi obyektini yoki iteratorni uzatish qulay.

Interaktiv masalalar alohida tur. Hakam keyingi ma'lumotni faqat dastur javob yuborgandan keyin beradi. Butun kirishni `read()` qilish EOF ni kutib, jarayonni to‘xtatib qo‘yishi mumkin. Bunday holatda kerakli savolni chiqarib, `flush=True` yoki `System.out.flush()` bilan buferni bo‘shatish kerak. Oddiy masalalarda esa har javobdan keyin majburiy flush tezlikni pasaytirishi mumkin.

Sonlar uchun Java int −2^31 dan 2^31−1 gacha, long esa −2^63 dan 2^63−1 gacha. Yig‘indi n marta qo‘shilgani sababli har bir son int ga sig‘sa ham, natija long talab qilishi mumkin. Masalan, 100000 ta 10^9 son yig‘indisi 10^14. Python int odatda ixtiyoriy aniqlikda ishlaydi, ammo son kattalashgan sari arifmetik amallar narxi ham oshadi. Darsdagi sonlar yig‘indisi Java long ga sig‘ishi faraz qilinadi.

## Tuzoqlar

- **Tuzoq 1:** `strip()` yordamida ma'noli bo‘shliqlarni yo‘qotmang; qator yakunini alohida boshqaring.
- **Tuzoq 2:** Bo‘sh qator bilan EOF ni adashtirmang; Java da null va bo‘sh String boshqa-boshqa holat.
- **Tuzoq 3:** Java `split(" ")` bir nechta bo‘shliq yoki tab bilan muammoga duch kelishi mumkin. Tokenizer yoki to‘g‘ri whitespace qoidasi kerak.
- **Tuzoq 4:** `print` ichida debug yozuvlarini qoldirmang. Hakam faqat shartdagi formatni kutadi.
- **Tuzoq 5:** Tez o‘qish shabloniga berilib, algoritm murakkabligini unutib qo‘ymang. O(n²) yechim katta n da I/O dan qat'i nazar sekin bo‘ladi.

## Olimpiada patternlari

- Jami 10^5–10^6 token va qisqa vaqt chegarasi: buferli o‘qish va yig‘ilgan chiqish.
- Matnda bo‘sh joy, bo‘sh satr yoki butun jumla beriladi: qatorma-qator o‘qish.
- Testlar soni ko‘p, jami hajm cheklangan: bitta o‘quvchi va har testda mahalliy ma'lumotlar.
- Oqim katta, faqat bitta statistik qiymat kerak: barcha ma'lumotni saqlash o‘rniga oqimda hisoblash.

## Mustaqil tahlil

O‘zingiz uchun uchta kirish tayyorlang: bitta qatorda ko‘p token, har token alohida qatorda va ortiqcha bo‘shliqlar bilan yozilgan tokenlar. Sonlar yig‘indisi dasturi uchalasida ham bir xil natija berishi kerak. Qator uzunliklari dasturida esa bo‘shliq soni o‘zgarsa, javob ham o‘zgaradi. Bu tajriba formatning algoritm semantikasiga ta'sirini ko‘rsatadi.

Keyin katta kirish yarating va bir xil hisoblash algoritmini turli I/O usullari bilan o‘lchang. O‘lchovni bir necha marta takrorlab, median vaqtni yozing. JVM ishga tushish vaqti, operatsion tizim keshining holati va disk yoki quvur orqali berilgan kirish natijaga ta'sir qilishi mumkin. Oldingi bosqichdagi solve benchmarklari sof hisoblash vaqtini o‘lchagan; ularni to‘liq I/O benchmarki sifatida talqin qilmang. Eng muhimi, shartdagi ma'lumotni to‘g‘ri o‘qiydigan, tekshirish oson va xotira chegarasiga mos shablonni tanlashdir.

## Kiritish formatini test orqali tekshirish

Masala q ta satr va har satr oxirida son beradi deb faraz qilaylik. Agar satrning o‘zi bo‘shliqni o‘z ichiga olishi mumkin bo‘lsa, sonni ajratish uchun oxirgi bo‘shliqni topish talab etilishi mumkin. Ammo shart har bir satrni alohida qator va keyingi qatorda son sifatida bersa, bunday qo‘shimcha tahlil ortiqcha. Kirish formati haqidagi qarorni kod yozishdan avval qog‘ozda sinang: har chaqiruvdan keyin oqimda nima qoladi? Ayniqsa bir nechta test mavjud bo‘lganda, bitta ortiqcha readline keyingi testning birinchi qatorini yutib yuborishi mumkin. Shunday xato birinchi namuna bilan sezilmasligi, ikkinchi testda paydo bo‘lishi odatiy. Kichik testda ketma-ket ikki testning ma'lumotlarini turli uzunlikda yozing. Birinchi testdan keyin o‘quvchi aynan ikkinchisining boshida turishini tekshiring. Agar o‘qilgan elementlar sonini aniq bilsangiz, oqimni boshqarish osonlashadi. Shuningdek, chiqishdagi bo‘sh qator haqiqatan javobning bir qismi ekanini ajrating. Ba'zi judge lar whitespace ni moslashuvchan tekshiradi, boshqalari esa satrlar tartibi yoki aniq shaklni talab qiladi. Eng xavfsiz yo‘l shartdagi formatni aynan saqlashdir.
