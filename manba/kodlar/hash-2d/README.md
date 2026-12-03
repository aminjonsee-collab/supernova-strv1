# Ikki o‘lchamli hash

**Format:** h w; h matn qatori; x y; x namuna qatori → moslik soni

**Murakkablik:** O(hw+xy) vaqt, O(hw+xy) xotira; ehtimoliy

**Benchmark o‘lchami:** 400×400 matritsa, 20×20 namuna

Bitta modul, kolliziya ehtimoli mavjud; darsda ikki modulga kengaytirish kerak.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
