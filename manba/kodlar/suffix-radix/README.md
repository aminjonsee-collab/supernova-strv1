# Suffiks massiv: counting sort bilan ikkilantirish

**Format:** 1 satr → suffiks indekslari

**Murakkablik:** O(n log n) vaqt, O(n) xotira

**Benchmark o‘lchami:** 100000 belgi

NUL sentinel kirishda bo‘lmasligi kerak; boshlang‘ich saralash O(n log n).

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
