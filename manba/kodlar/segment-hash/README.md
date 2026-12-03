# Segment daraxtida dinamik palindrom hash

**Format:** s; q; 1 i c yangilash, 2 l r [l,r) palindrom so‘rovi → YES/NO

**Murakkablik:** O(n+q log n) vaqt, O(n) xotira (ehtimoliy)

**Benchmark o‘lchami:** 50000 belgi, 20000 so‘rov

Bir modul; adversarial kolliziyaga kafolat yo‘q.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
