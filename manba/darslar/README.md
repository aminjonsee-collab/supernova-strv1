# Darslarni yozish standarti

Har modul uchun papka, har dars uchun Markdown fayl. `curriculum.json` da darsning ID si, nomi, darajasi, Markdown va quiz yo‘li, dastur ID lari va tegishli vizualizator (mavjud bo‘lsa) ko‘rsatiladi. Darsda bitta H1, bo‘limlarda H2, isbot uchun `<details><summary>...</summary>...</details>`, kamida ikki qo‘lda ishlangan jadval, psevdokod, murakkablik, tuzoqlar va olimpiada patternlari bo‘lsin. Nazariy so‘zlar sonini build tekshiradi; kod bloklari va inline kodlar hisobga kirmaydi. Test savollari alohida JSON faylda, 8–12 ta savol, har biri 4 xil variant, 0 asosli `correct` indeksi va izoh. Dastur katalogida `python`, `java`, `format`, `complexity` maydonlari, kod papkasida `input.txt` va `output.txt` kerak.

Tahrirdan so‘ng `python manba/build.py` ni ishga tushiring. Saytga tashqi CDN kerak emas. Masalalar banki 5-bosqichda qo‘shiladi.
