# Hisobot: test-VirLab-pom-oliy

Manba: mavzu-VirLab-pom-oliy.zip (148 ta mavzu .docx). Rol: Test tuzuvchi, Virusologiya bo'yicha oliygoh o'qituvchisi.

## 1. Natija
- Fayllar: 148 ta (`001.xlsx` … `148.xlsx`), har mavzuga bitta.
- Savollar: jami 1555 ta (har mavzuda 10–11 ta), 4 variantli.
- Ustunlar: Question | A | B | C | D | Correct | Comment.

## 2. To'g'ri javoblar taqsimoti
A = 387, B = 386, C = 391, D = 391.

## 3. To'g'ri javob uzunligi
To'g'ri javobi eng uzun noto'g'ri variantdan 10% dan uzun bo'lgan savollar: 154 ta (taxminan 10%). 30% dan uzun hech biri yo'q.

## 4. Mavzular o'rtasidagi qarama-qarshiliklar
Mavzular orasidagi mazmuniy qarama-qarshiliklar tekshirilmagan.

## Tekshiruv
- build_tests.js qat'iy QA: xatolar 0 fayl.
- jszip bilan qayta o'qish: 148 fayl, 1555 savol, har mavzuda 10–11 savol, kirill harflari yo'q, Comment formati to'g'ri.

## Cheklovlar
- Skript xato variantlarning mantiqiy mosligini tekshirmaydi; subagentlar ayrim mavzularda zaif distraktorlar borligini qayd etdi (masalan 010, 026, 031, 036–040, 041, 045, 056, 059, 063, 067, 078, 086, 089, 091, 096, 099, 104, 109, 110, 147).
- Raqamli variantlarga matndagi so'z qo'shilgani uchun ayrim variantlar sun'iy ko'rinishi mumkin.
- Tibbiy mazmun (raqamlar, dozalar, me'yorlar) mutaxassis tomonidan tekshirilishi kerak.
