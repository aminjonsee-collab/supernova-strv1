# Aho–Corasick ustida DP

**Format:** n q; q ta a/b dan iborat taqiqlangan namuna → uzunligi n bo‘lgan xavfsiz a/b satrlar soni mod 1e9+7

**Murakkablik:** O(26L+nV) vaqt, O(26L) xotira (V holatlar)

**Benchmark o‘lchami:** n=500, 100 namuna, uzunlik 10



Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
