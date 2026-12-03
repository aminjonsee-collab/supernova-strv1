# Siqilgan suffiks daraxti: SA va LCP orqali

**Format:** 1 satr → sentinel qo‘shilgan siqilgan suffiks daraxti qirralari soni

**Murakkablik:** O(n log² n) vaqt, O(n) xotira

**Benchmark o‘lchami:** 100000 belgi

Ukkonen onlayn algoritmi emas; SA/LCP asosidagi konseptual siqilgan daraxt. Sentinel $ kirishda bo‘lmaydi.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
