# SatrLab — haqiqiy test hisoboti

**Natija:** 48/48 juftlikda tasodifiy test, CLI smoke-test va katta yuklamadagi tillararo natija tekshiruvi muvaffaqiyatli.

| Ko‘rsatkich | Natija |
|---|---:|
| Python dasturlari | 48 |
| Java 21 dasturlari | 48 |
| Tasodifiy testlar (har tilda) | 4 800 / 4 800 |
| Jami tasodifiy test bajarilishi | 9 600 / 9 600 |
| Qo‘shimcha maxsus test bajarilishi | 84 / 84 |
| Stdin/stdout CLI smoke-test | 96 / 96 |
| Katta yuklama benchmarki | 96 / 96 |
| Katta yuklamada tillararo natija mosligi | 48 / 48 |

**Muhit:** Python 3.13.5; openjdk version "21.0.12.1" 2026-08-18; Linux-6.18.64-x86_64-with-glibc2.41. Seed: `20261203`.

Mustaqil oracle kichik satrlarda qism satrlarni bevosita tekshirish, barcha qism ketma-ketliklarni sanash, sodda rekursiya, to‘liq trie qurish yoki Python standart regex kabi usullardan foydalanadi. Har algoritm uchun bir xil 100 kirish ikkala tilda bajarildi. Maxsus testlar alohida. LCS uchun maksimal uzunlik va haqiqiy qism ketma-ketlik mustaqil tekshiriladi. Katta yuklama uchun mustaqil brute-force qo‘llanmagan, tillararo natijalar solishtirilgan.

O‘lchov: bir martalik `solve()` vaqti, millisekund. Kiritish/chiqarish, kompilyatsiya va JVM start vaqti kiritilmagan; Java kichik testlardan so‘ng. Ikki ishga tushirishda olingan natijalar birlashtirildi (birinchi jarayon 27 juftlikdan keyin vaqt chegarasi tufayli to‘xtadi, qolgan 21 tasi `--resume` bilan bajarildi). Muhit o‘zgaruvchan, shuning uchun bu online judge TLE kafolati emas. Xotira va PyPy o‘lchanmagan. Benchmark hajmlari rasmiy judge maksimumi emas, o‘quv formatida tanlangan sinov chegarasi.

| Algoritm | Yuklama | Python, ms | Java, ms | Tasodifiy Python/Java |
|---|---|---:|---:|---:|
| Belgilar va Unicode | 100000 belgi | 11.109 | 21.273 | 100/100 |
| Satr va StringBuilder | 200000 belgi | 6.588 | 3.301 | 100/100 |
| Tez kiritish va chiqarish | 100000 satr, har biri 20 belgi | 29.918 | 7.683 | 100/100 |
| Leksikografik saralash | 50000 satr, uzunligi 20 | 19.986 | 44.367 | 100/100 |
| Ikki ko‘rsatkich: takrorsiz eng uzun qism satr | 200000 belgi | 24.235 | 11.835 | 100/100 |
| Prefiks sanash: anagramma oynalari | 200000 matn, 1000 namuna | 38.437 | 18.258 | 100/100 |
| Qavslar ketma-ketligi | 200000 belgi | 8.005 | 16.408 | 100/100 |
| Sodda qidiruv | 5000 matn, 1000 namuna (eng yomon) | 258.189 | 38.658 | 100/100 |
| Prefiks funksiya | 200000 belgi | 39.244 | 22.753 | 100/100 |
| KMP qidiruvi | 200000 matn, 1000 namuna | 29.284 | 12.987 | 100/100 |
| KMP avtomati | 200000 matn, 10000 namuna | 52.433 | 5.886 | 100/100 |
| Z-funksiya | 200000 belgi | 74.170 | 44.081 | 100/100 |
| Satr davrlari | 200000 belgi | 83.469 | 51.682 | 100/100 |
| Rabin–Karp | 100000 matn, 1000 namuna | 117.943 | 9.176 | 100/100 |
| Polinomial hash: ikki modul | 100000 belgi, 50000 so‘rov | 57.014 | 58.275 | 100/100 |
| Hash va binary search: LCP | 100000 belgi, 10000 so‘rov | 373.841 | 23.755 | 100/100 |
| Ikki o‘lchamli hash | 400×400 matritsa, 20×20 namuna | 75.773 | 19.919 | 100/100 |
| Shift-And | 200000 matn, 63 namuna | 31.768 | 6.733 | 100/100 |
| Joker belgili moslashtirish: NTT (FFT ning modular varianti) | 20000 matn, 5000 namuna | 521.639 | 20.427 | 100/100 |
| Z-funksiya orqali qidirish | 200000 matn, 1000 namuna | 84.605 | 18.509 | 100/100 |
| Markazdan kengaytirish | 2000 belgi, hammasi a | 196.668 | 18.443 | 100/100 |
| Manacher | 200000 belgi, hammasi a | 249.836 | 11.346 | 100/100 |
| Palindromik daraxt (Eertree) | 100000 belgi | 52.949 | 24.418 | 100/100 |
| Palindrom DP: eng uzun palindromik qism ketma-ketlik | 2000 belgi | 174.025 | 23.897 | 100/100 |
| Hash orqali palindrom so‘rovlari | 100000 belgi, 50000 so‘rov | 216.588 | 38.863 | 100/100 |
| Trie: prefiks bo‘yicha sanash | 30000 so‘z va 30000 so‘rov, uzunlik 10 | 120.037 | 58.944 | 100/100 |
| Trie ustida o‘yin DP | 30000 so‘z, uzunlik 10 | 142.413 | 81.420 | 100/100 |
| Aho–Corasick: har namunaning moslik soni | 100000 matn, 10000 namuna, uzunlik 8 | 212.865 | 40.718 | 100/100 |
| Aho–Corasick ustida DP | n=500, 100 namuna, uzunlik 10 | 34.021 | 6.449 | 100/100 |
| Suffiks avtomat qurish: turli qism satrlar | 100000 belgi | 168.315 | 69.006 | 100/100 |
| Suffiks avtomat: eng uzun umumiy qism satr | 100000+100000 belgi | 172.238 | 79.473 | 100/100 |
| Suffiks massiv: ikkilantirish | 100000 belgi | 235.144 | 123.777 | 100/100 |
| Suffiks massiv: counting sort bilan ikkilantirish | 100000 belgi | 297.353 | 117.553 | 100/100 |
| Kasai va Sparse Table: suffiks LCP so‘rovlari | 50000 belgi, 50000 so‘rov | 203.375 | 131.202 | 100/100 |
| Suffiks massiv: turli qism satrlar | 100000 belgi | 285.877 | 134.608 | 100/100 |
| Siqilgan suffiks daraxti: SA va LCP orqali | 100000 belgi | 337.188 | 172.841 | 100/100 |
| Booth: minimal siklik siljish | 200000 belgi | 19.372 | 5.782 | 100/100 |
| Duval: Lyndon faktorizatsiyasi | 200000 belgi | 18.629 | 9.069 | 100/100 |
| Davrlar va takrorlanishlar: kvadrat qism satrlar | 2000 belgi | 537.937 | 46.277 | 100/100 |
| LCS va yo‘lni tiklash | 1500×1500 | 295.595 | 46.516 | 100/100 |
| Edit distance: ikki qatorli DP | 2000×2000 | 541.082 | 121.048 | 100/100 |
| Turli qism ketma-ketliklar soni | 200000 belgi | 19.780 | 10.520 | 100/100 |
| Wildcard DP | 1500×1500 | 142.282 | 31.424 | 100/100 |
| Regex DP: nuqta va yulduz | 1500×1500 | 146.286 | 30.141 | 100/100 |
| Qism ketma-ketlik avtomati | 50000 belgi, 10000 namuna, uzunlik 20 | 61.889 | 67.478 | 100/100 |
| Segment daraxtida dinamik palindrom hash | 50000 belgi, 20000 so‘rov | 217.000 | 100.584 | 100/100 |
| Satrlarda Mo algoritmi: turli belgilar soni | 50000 belgi, 20000 so‘rov | 1161.160 | 88.537 | 100/100 |
| Rekursiv tushish: arifmetik ifoda | 100000 belgi, qavs chuqurligi ≤100 | 13.245 | 2.397 | 100/100 |

## Qolgan ishlar

Rejadagi 180+ dasturdan 96 tasi yozilgan. Maxsus anti-hash sinovlar takroriy va chegaraviy holatlarni qamraydi, haqiqiy kolliziyalarni izlash va kafolatli collision-free tekshiruv hamma hash dasturida bajarilmagan. NTT, SA/LCP suffiks daraxti, ikki qatorli edit distance, ikki nomzodli minimal rotatsiya va O(n²) takrorlanish algoritmi mos ravishda FFT, Ukkonen, Hirschberg, klassik Booth va Main–Lorentz mavzularining to‘liq implementatsiyasi emas. Qolgan variantlar README da. Ushbu paket sayt emas va hali brauzer testlari yo‘q.
