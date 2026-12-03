# Belgilar va Unicode

**Format:** 1 satr → Unicode kod nuqtalari (o‘nlik)

**Murakkablik:** O(n) vaqt, O(n) xotira

**Benchmark o‘lchami:** 100000 belgi

Faqat bu dastur to‘liq Unicode kod nuqtalari bilan; qolganlari kichik lotin ASCII alifbosiga mo‘ljallangan.

Kirishdagi sonlar bitta bo‘shliq bilan ajratiladi. Qatorlar soni formatga mos bo‘lsin. Indekslar 0 dan boshlanadi, [l,r) intervalda r kirmaydi. Agar boshqacha ko‘rsatilmagan bo‘lsa, alifbo a–z.

## Ishga tushirish

```sh
python main.py < input.txt
javac -encoding UTF-8 Main.java
java Main < input.txt
```

Kutilgan javob `output.txt` faylida. Bu o‘quv formati, rasmiy judge formati emas.
