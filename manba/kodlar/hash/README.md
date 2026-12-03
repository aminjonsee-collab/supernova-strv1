# Polinomial hash: ikki modul

**Format:** s; q; q ta l r x y (0-indeks, o‘ng chegara kirmaydi) → YES/NO tenglik

**Murakkablik:** O(n+q) vaqt, O(n) xotira (ehtimoliy javob)

**Benchmark o‘lchami:** 100000 belgi, 50000 so‘rov

2^61−1 varianti alohida yozilishi kerak; bu kod faqat ikki modul.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
