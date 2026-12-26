# Hisobot: test-VirLab-vr-II

Manba: mavzu-VirLab-vr-II.zip (150 ta mavzu .docx). Rol: Test tuzuvchi, Virusologiya bo'yicha oliygoh o'qituvchisi.

## 1. Natija
- Fayllar: 150 ta (`001.xlsx` … `150.xlsx`), har mavzuga bitta.
- Savollar: jami 1605 ta (har mavzuda 10–11 ta), 4 variantli.
- Ustunlar: Question | A | B | C | D | Correct | Comment.

## 2. To'g'ri javoblar taqsimoti
A = 399, B = 396, C = 403, D = 407.

## 3. To'g'ri javob uzunligi
To'g'ri javobi eng uzun noto'g'ri variantdan 10% dan uzun bo'lgan savollar: 238 ta (taxminan 15%). 30% dan uzun hech biri yo'q.

## 4. Mavzular o'rtasidagi qarama-qarshiliklar
Mavzular orasidagi mazmuniy qarama-qarshiliklar tekshirilmagan.

## Tekshiruv
- build_tests.js qat'iy QA: xatolar 0 fayl.
- jszip bilan qayta o'qish: 150 fayl, 1605 savol, har mavzuda 10–11 savol, kirill harflari yo'q, Comment formati to'g'ri.

## Cheklovlar
- Skript xato variantlarning mantiqiy mosligini tekshirmaydi; subagentlar ayrim mavzularda zaif distraktorlar borligini qayd etdi (masalan 003, 031, 040, 057, 063, 084, 085, 093, 094, 102, 103, 105, 112, 115, 118, 147).
- Raqamli variantlarga matndagi so'z qo'shilgani uchun ayrim variantlar sun'iy ko'rinishi mumkin.
- Tibbiy mazmun (raqamlar, dozalar, me'yorlar) mutaxassis tomonidan tekshirilishi kerak.
