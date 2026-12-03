# Edit distance: ikki qatorli DP

**Format:** ikki satr → Levenshtein masofasi

**Murakkablik:** O(nm) vaqt, O(min(n,m)) yordamchi xotira

**Benchmark o‘lchami:** 2000×2000

Masofani hisoblaydi, amallar yo‘lini Hirschberg usulida tiklash hali yo‘q.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
