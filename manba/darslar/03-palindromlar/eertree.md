# Palindromik daraxt (Eertree)

## Intuitiv g‘oya: matndan tuzilma yaratish

Bir xil palindrom satrning bir nechta joyida uchrashi mumkin. `ababa` satridagi uchta `a` bir xil yoziladi, ammo uchta alohida intervalni bildiradi. Markazdan kengaytirish va Manacher algoritmlari ularni alohida sanaydi. Agar masala turli palindromlarning sonini, har birining uchrashlar sonini yoki yangi belgi qo‘shilgandan keyin yangi palindrom paydo bo‘lganini so‘rasa, boshqa ifoda kerak. Palindromik daraxt (palindromic tree), qisqacha Eertree, har bir noyob palindromga bitta tugun ajratadi. Tugun orqali uning uzunligi, eng uzun xos palindromik suffiksi va ikki chekkasiga bir xil belgi qo‘shib olinadigan palindromlarga o‘tishlarni saqlash mumkin. Bu tuzilma prefiks daraxti bilan suffiks avtomatiga o‘xshash fikrlarni birlashtiradi, lekin faqat palindromlarni ifodalaydi.

Tasavvur qiling, daftar ichida har bir yangi simmetrik so‘z uchun bitta karta bor. Yangi so‘z topilganda daftarni boshidan qidirish o‘rniga, ichki palindrom kartasidan tashqi harf bo‘yicha o‘tamiz. Masalan `aba` so‘zini `b` kartasiga ikkita `a` qo‘shib hosil qilamiz. `ababa` esa ichki `bab` kartasiga ikkita `a` qo‘shish orqali olinadi. Bir xil palindrom yana uchrasa, yangi karta ochilmaydi. Ushbu g‘oya ko‘plab interval nusxalarini saqlashni oldini oladi. Satrni chapdan o‘ngga bittadan belgi qo‘shib o‘qishimiz mumkin, shuning uchun tuzilma onlayn (online) tarzda quriladi.

## Tugunlar va ikki sun’iy ildiz

Har bir haqiqiy tugun noyob bo‘sh bo‘lmagan palindromga mos. `len[v]` uning uzunligi. `link[v]` uning o‘zidan qisqa eng uzun palindromik suffiksi tugunini ko‘rsatadi. Xos suffiks (proper suffix) butun so‘zning o‘zini o‘z ichiga olmaydi. `go[v][c]` tugun `v` ifodalagan palindromning ikkala chekkasiga `c` belgisi qo‘shilgan yangi palindromga o‘tishdir. Bu qirralarni suffiks havolalari bilan chalkashtirmaslik kerak: qirra uzunlikni ikkiga oshiradi, havola esa uzunlikni kamaytiradi.

Ikki maxsus tugun bor. Nol indeksli ildizning sun’iy uzunligi manfiy bir; u bitta belgili toq palindromlarni hosil qilishga xizmat qiladi. Bir indeksli ildiz bo‘sh satrga mos, uzunligi nol; u juft palindromlarning boshlanishidir. Bo‘sh ildizning suffiks havolasi manfiy uzunlikli ildizga boradi; ikkinchisining havolasi o‘ziga yo‘naladi. Sun’iy ildizlar javobga qo‘shilmaydi. `last` joriy o‘qilgan prefiksning eng uzun palindromik suffiksi tugunini anglatadi. Dastlab `last=1` bo‘ladi. Har bir yangi belgi o‘qilganda shu holatni yangilaymiz.

## Qurish algoritmi va suffiks zanjiri

Yangi `s[i]=c` belgisi qo‘shildi deylik. Oldingi prefiksning palindromik suffiksi `v` yangi palindromning ichki bo‘lagi bo‘la olishi uchun uning oldidagi belgi ham `c` bo‘lishi kerak. Ichki bo‘lak `i-1` da tugagan, uzunligi `len[v]`, demak tekshiriladigan chap belgi indeksi `i-1-len[v]`. Indeks manfiy bo‘lsa yoki harf mos kelmasa, `link[v]` orqali qisqaroq palindromik suffiksga tushamiz. Sun’iy uzunlik manfiy birga yetganimizda tekshiriladigan indeks aynan `i` bo‘ladi. Yangi belgining o‘zi o‘ziga teng, demak qidiruv albatta tugaydi.

Mos `v` topilgach, `go[v][c]` mavjud bo‘lsa, bu palindrom oldin uchragan va o‘sha tugunni `last` qilamiz. Aks holda uzunligi `len[v]+2` bo‘lgan yangi tugun `u` yaratiladi. Bir belgili tugun uchun havola bo‘sh ildizga boradi. Kattaroq tugun uchun `link[v]` dan boshlab, yana chap belgisi mos bo‘lgan birinchi palindromik suffiksni `w` deb topamiz. `go[w][c]` yangi tugunning eng uzun xos palindromik suffiksidir. Bu o‘tish albatta oldindan mavjud, chunki ushbu xos suffiks yangi palindromning prefiksi ham bo‘lib, yangi belgidan oldin uchragan. Nihoyat `last=u` yoki mavjud o‘tishdagi tugun bo‘ladi.

```text
last = bo‘sh ildiz
for i = 0 .. n-1:
    c = s[i]
    v = last
    while i-1-len[v] < 0 or s[i-1-len[v]] != c:
        v = link[v]
    if go[v][c] mavjud emas:
        u = yangi tugun(len[v]+2)
        go[v][c] = u
        if len[u] == 1: link[u] = bo‘sh ildiz
        else:
            w = link[v]
            while i-1-len[w] < 0 or s[i-1-len[w]] != c:
                w = link[w]
            link[u] = go[w][c]
    last = go[v][c]
    occ[last] += 1
```

## Matematik isbot

<details><summary>Yangi tugunlar soni va havolalar to‘g‘riligi</summary>

Induksiya farazi: yangi belgi qo‘shilishidan oldin barcha noyob palindromlar aynan bittadan tugun bilan ifodalangan va `last` eng uzun palindromik suffiks. Yangi uchrashi mumkin bo‘lgan palindrom albatta yangi oxirgi belgida tugaydi, aks holda u avvalgi prefiks ichida mavjud edi. Eng uzun palindromik suffiksni `P` deylik. Uning har qanday xos palindromik suffiksi `Q` bir vaqtning o‘zida `P` ning prefiksi hamdir, chunki ikkala so‘z ham o‘ziga teskari teng. `Q` ning prefiks sifatidagi uchrashi `P` ning oxirgi belgisidan avval tugaydi. Shunday qilib `Q` avvalgi satrda allaqachon bor. Demak har bir yangi belgi bilan ko‘pi bilan bitta noyob palindrom, aynan eng uzun palindromik suffiks paydo bo‘lishi mumkin.

Uzunligi ikki yoki undan katta har qanday yangi palindromdan chekka harflarni olib tashlasak, eski prefiksning palindromik suffiksi qoladi. Uzunligi bir bo‘lsa, sun’iy ildiz bu holatni ifodalaydi. Eng uzun mos ichki bo‘lakni topish uchun suffiks zanjiridagi kamayuvchi uzunliklarni tekshiramiz. Zanjir barcha palindromik suffikslarni qamrab oladi: kichikroq palindromik suffiks eng uzun xos palindromik suffiksning ham suffiksi. Shuning uchun birinchi mos tugun eng uzun kengayadigan tugun bo‘ladi. O‘tish palindromning ichki qismi va chekka harf orqali yagona aniqlanadi, shu sabab takroriy tugun yaratilmaydi. Havola uchun `link[v]` dan boshlash esa aynan butun yangi palindromni tashlab, eng uzun xos nomzodni topadi. Induksiya saqlanadi.

</details>

## Uchrashlar sonini hisoblash

Tuzilma qurilayotganda har bir pozitsiya uchun faqat `occ[last]` ni oshiramiz. Shu qiymat hozircha tugunning eng uzun suffiks bo‘lib uchrashlarini sanaydi, barcha uchrashlarini emas. Masalan `aaaa` satrida eng uzun suffikslar `a`, `aa`, `aaa`, `aaaa` bittadan belgilanadi. Lekin `a` to‘rt marta uchraydi. Har bir eng uzun suffiksning palindromik suffikslari ham shu pozitsiyada tugaydi. Shu sabab qiymatlarni katta tugunlardan havola orqali kichik tugunlarga uzatish kifoya. Tugunlar yaratilish tartibining teskari yo‘nalishi xavfsiz: havola doim avval yaratilgan tugunga boradi. Uzatishdan oldin tugun qiymati yakuniy bo‘ladi. `aaaa` da avval uzunligi to‘rt bo‘lgan tugun bittani uzunligi uchga yuboradi; uch uzunlikdagi tugun ikkita uchrashga ega bo‘lib, ikkisini uzunligi ikkiga qo‘shadi. Natijada uchrashlar mos ravishda to‘rt, uch, ikki, birga teng.

Ikkinchi dastur har bir tugun uchun `len[v]*occ[v]` qiymatini tekshiradi. `aaaa` da uzunligi ikki bo‘lgan `aa` uch marta uchragani uchun ko‘paytma olti. Uzunligi uch bo‘lgan `aaa` ikki marta uchraydi va ham olti beradi. Maksimum olti. Java da katta satr uchun ko‘paytma milliarddan oshishi mumkin, shuning uchun `occ` va natija `long` bo‘ladi. Ushbu hisoblash interval bo‘yicha uchrashlarni sanaydi; ustma-ust keluvchi intervallar ham alohida uchrash sifatida hisoblanadi.

## Murakkablik tahlili

Har yangi belgi ko‘pi bilan bitta tugun yaratadi, shuning uchun ikki ildiz bilan birga maksimal tugunlar soni `n+2`. Har tugun uchun faqat bitta yaratuvchi qirra mavjud; qat’iy alifboda massiv bilan o‘tish doimiy vaqt talab qiladi. Birinchi suffiks qidiruvining amortizatsiyasida eng uzun suffiks uzunligini potensial sifatida qarash mumkin: har havola uzunlikni kamida birga kamaytiradi, qo‘shish esa ko‘pi bilan ikkiga oshiradi. Ikkinchi qidiruv uchun eng uzun xos suffiks uzunligini kuzatish ham shu usulni beradi. Yangi eng uzun suffiksning har qanday xos palindromik suffiksi chekka harflarsiz oldingi eng uzun suffiksning xos palindromik suffiksiga yoki undan qisqa tugunga mos keladi; shu sabab yangi xos suffiks uzunligi oldingi xos suffiks uzunligidan ko‘pi bilan ikkiga katta. Agar yangi eng uzun suffiks eski tugun bo‘lsa, shu xossa baribir saqlanadi. Yangi tugun havolasini qurishda shu uzunlik pasayishi qidiruv xarajatini qoplaydi. Umumiy qidiruvlar soni chiziqli. Qat’iy kichik alifboda vaqt va xotira `O(n)`. Katta alifboda lug‘at yoki muvozanatli daraxt o‘tish xarajatiga ta’sir qiladi; Java da har tugunga yigirma oltita butun son ajratish xotirani sezilarli oshirishi mumkin.

## Tuzoqlar va olimpiada patternlari

- Ildizlarning uzunligi va havolasini almashtirmang; manfiy uzunlik qidiruvning tugashini kafolatlaydi.
- Havola uchun `v` dan qayta boshlamang, aks holda yangi tugunning o‘ziga havola paydo bo‘ladi.
- Tugunlar sonidan ikkita sun’iy ildizni ayiring; bo‘sh palindrom natijaga kirmaydi.
- Faqat `occ[last]` ni yakuniy uchrash deb qabul qilmang; teskari tarqatish shart.
- Palindrom matnini har tugunda to‘liq saqlamang; uzunlik va bir uchrashning tugash indeksi tiklash uchun yetarli.

Masala turli palindromlar sonini so‘rasa, Eertree tabiiy tanlov. Satrga bittadan belgi qo‘shilib, har prefiks uchun yangi noyob palindrom so‘ralsa, yangi tugunlar soni aynan kerakli signal. Har bir palindromning uchrashlari yoki uzunlik bilan bog‘liq maksimum so‘ralsa, suffiks havolalari bo‘ylab qiymatlar yig‘iladi. Minimal palindromik bo‘linishni yanada tezlashtirishda diff va series link kabi kengaytmalar mavjud; ular bu darsdagi oddiy suffiks havolalaridan keyingi mavzu bo‘lib, alohida isbot talab qiladi. Kichik testda barcha uzluksiz intervallarni to‘plamga yig‘ish va ularning chastotasini sanash mustaqil oracle sifatida ishlatiladi.

## Qadamma-qadam ishlangan misollar

### Misol 1: Yangi va mavjud tugunlar

Kirish satri: `abacaba`. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| i | c | Qaytish | Tugun | Palindrom | Link | Holat / son | Izoh |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | a | 1 | 2 | a | 1 | Yangi | Eng uzun palindromik suffiks a. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 1 | b | 2 → 1 | 3 | b | 1 | Yangi | Eng uzun palindromik suffiks b. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 2 | a | — | 4 | aba | 2 | Yangi | Eng uzun palindromik suffiks aba. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 3 | c | 4 → 2 → 1 | 5 | c | 1 | Yangi | Eng uzun palindromik suffiks c. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 4 | a | — | 6 | aca | 2 | Yangi | Eng uzun palindromik suffiks aca. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 5 | b | — | 7 | bacab | 3 | Yangi | Eng uzun palindromik suffiks bacab. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 6 | a | — | 8 | abacaba | 4 | Yangi | Eng uzun palindromik suffiks abacaba. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| — | — | — | 8 | abacaba | 4 | 1 | Tugun 8 ning 1 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 7 | bacab | 3 | 1 | Tugun 7 ning 1 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 6 | aca | 2 | 1 | Tugun 6 ning 1 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 5 | c | 1 | 1 | Tugun 5 ning 1 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 4 | aba | 2 | 2 | Tugun 4 ning 2 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 3 | b | 1 | 2 | Tugun 3 ning 2 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 2 | a | 1 | 4 | Tugun 2 ning 4 ta uchrashi suffiks havolasiga qo‘shildi. |

**Natija:** 7. Dastlab a va b uchun bir belgili tugunlar yaratiladi. Keyingi a kelganda aba tuguni hosil bo‘ladi, uning havolasi a ga boradi. c yangi bir belgili tugun, keyin aca, bacab va abacaba qo‘shiladi. Eng uzun palindromik suffikslarning uzunliklari bir, bir, uch, bir, uch, besh, yetti. Har bosqichda yangi tugun hosil bo‘ladi. Yakunda a to‘rt marta, b ikki marta, c bir marta uchragan; aba ikki marta uchraydi, qolgan katta palindromlar bittadan. Uchrashlarni tarqatish tartibi bu farqlarni avtomatik tiklaydi.

### Misol 2: Suffiks havolasidan qaytish va chastota

Kirish satri: `ababbaba`. Jadval algoritmning haqiqiy bajarilishidan hisoblangan.

| i | c | Qaytish | Tugun | Palindrom | Link | Holat / son | Izoh |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | a | 1 | 2 | a | 1 | Yangi | Eng uzun palindromik suffiks a. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 1 | b | 2 → 1 | 3 | b | 1 | Yangi | Eng uzun palindromik suffiks b. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 2 | a | — | 4 | aba | 2 | Yangi | Eng uzun palindromik suffiks aba. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 3 | b | 4 | 5 | bab | 3 | Yangi | Eng uzun palindromik suffiks bab. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 4 | b | 5 → 3 | 6 | bb | 3 | Yangi | Eng uzun palindromik suffiks bb. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 5 | a | — | 7 | abba | 2 | Yangi | Eng uzun palindromik suffiks abba. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 6 | b | — | 8 | babbab | 5 | Yangi | Eng uzun palindromik suffiks babbab. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| 7 | a | — | 9 | ababbaba | 4 | Yangi | Eng uzun palindromik suffiks ababbaba. Yangi tugun yaratildi. link eng uzun xos palindromik suffiksga olib boradi. |
| — | — | — | 9 | ababbaba | 4 | 1 | Tugun 9 ning 1 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 8 | babbab | 5 | 1 | Tugun 8 ning 1 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 7 | abba | 2 | 1 | Tugun 7 ning 1 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 6 | bb | 3 | 1 | Tugun 6 ning 1 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 5 | bab | 3 | 2 | Tugun 5 ning 2 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 4 | aba | 2 | 2 | Tugun 4 ning 2 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 3 | b | 1 | 4 | Tugun 3 ning 4 ta uchrashi suffiks havolasiga qo‘shildi. |
| — | — | — | 2 | a | 1 | 4 | Tugun 2 ning 4 ta uchrashi suffiks havolasiga qo‘shildi. |

**Natija:** 8. Satrning o‘rtasida ikkita b yonma-yon kelganda bb tuguni paydo bo‘ladi. So‘ngra abba va babbab kabi palindromlarni ko‘rish mumkin. Qaytish zanjiri har qadamda oldingi eng uzun suffiksdan boshlanadi va chap chekka mos kelmaguncha qisqaradi. Jadvaldagi yangi tugun identifikatorlari yaratish tartibiga bog‘liq. Bir xil palindrom yana oxirgi suffiks bo‘lsa, oldingi tugun ishlatiladi. Tarqatish qatorlarida oxirgi ustun tugunning to‘liq uchrashlar sonidir; qurish qatorlarida esa yangi yoki eski holatni ko‘rsatadi. Bu ikki turdagi qatorlarni aralashtirmang.

