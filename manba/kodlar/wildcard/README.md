# Wildcard DP

**Format:** matn; namuna (? bitta, * istalgan uzunlik) → YES/NO

**Murakkablik:** O(nm) vaqt, O(m) xotira

**Benchmark o‘lchami:** 1500×1500

Regex semantikasi boshqa; regex-dp alohida dastur.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
