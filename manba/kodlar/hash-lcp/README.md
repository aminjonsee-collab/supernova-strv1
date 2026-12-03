# Hash va binary search: LCP

**Format:** s; q; q ta i j → suffikslar LCP uzunligi

**Murakkablik:** O(n+q log n) vaqt, O(n) xotira (ehtimoliy)

**Benchmark o‘lchami:** 100000 belgi, 10000 so‘rov



Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
