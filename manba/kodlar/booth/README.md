# Booth: minimal siklik siljish

**Format:** 1 satr → leksikografik eng kichik siklik siljish

**Murakkablik:** O(n) vaqt, O(n) xotira

**Benchmark o‘lchami:** 200000 belgi

Ikki nomzodli chiziqli minimal rotatsiya varianti; klassik failure-jadvalli Booth shakli emas.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
