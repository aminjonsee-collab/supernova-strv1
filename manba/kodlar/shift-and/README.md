# Shift-And

**Format:** matn; namuna (1..63 belgi) → moslik indekslari

**Murakkablik:** O(n+m) vaqt, O(26+k) xotira (m≤63)

**Benchmark o‘lchami:** 200000 matn, 63 namuna

Java long uchun namuna 63 belgidan oshmasin; uzun namuna uchun ko‘p so‘zli bitset alohida variant.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
