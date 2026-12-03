# Kasai va Sparse Table: suffiks LCP so‘rovlari

**Format:** s; q; q ta i j (0-indeks) → LCP uzunligi

**Murakkablik:** O(n log² n+q) vaqt, O(n log n) xotira

**Benchmark o‘lchami:** 50000 belgi, 50000 so‘rov



Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
