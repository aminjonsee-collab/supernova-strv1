# Joker belgili moslashtirish: NTT (FFT ning modular varianti)

**Format:** matn; namuna (a-z va ?, bo‘sh emas, uzunligi ≤100000) → moslik indekslari

**Murakkablik:** O(N log N) vaqt, O(N) xotira, N=keyingi 2 darajasi

**Benchmark o‘lchami:** 20000 matn, 5000 namuna

Kompleks sonli FFT emas; aniq NTT. N ≤ 2^23 bo‘lishi kerak, m ≤ 100000.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
