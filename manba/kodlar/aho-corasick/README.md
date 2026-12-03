# Aho–Corasick: har namunaning moslik soni

**Format:** matn; q; q bo‘sh bo‘lmagan namuna → har biri uchun son

**Murakkablik:** O(26L+n+q) vaqt, O(26L+q) xotira

**Benchmark o‘lchami:** 100000 matn, 10000 namuna, uzunlik 8

Dictionary/output havolalari bu sanash variantida kerak emas; keyingi vizualizatorda alohida.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
