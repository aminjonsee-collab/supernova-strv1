# KMP avtomati

**Format:** matn; namuna (bo‘sh emas) → moslik indekslari

**Murakkablik:** O(26m+n) vaqt, O(26m+k) xotira

**Benchmark o‘lchami:** 200000 matn, 10000 namuna

Qabul holati uchun ham o‘tishlar quriladi; shunda ustma-ust mosliklar saqlanadi.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
