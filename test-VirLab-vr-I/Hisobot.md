# Hisobot: test-VirLab-vr-I

Manba: mavzu-VirLab-vr-I.zip (150 ta mavzu .docx). Rol: Test tuzuvchi, Virusologiya bo'yicha oliygoh o'qituvchisi.

## 1. Natija
- Fayllar: 150 ta (`001.xlsx` … `150.xlsx`), har mavzuga bitta.
- Savollar: jami 1579 ta (har mavzuda 10–11 ta), 4 variantli.
- Ustunlar: Question | A | B | C | D | Correct | Comment.

## 2. To'g'ri javoblar taqsimoti
A = 395, B = 392, C = 397, D = 395.

## 3. To'g'ri javob uzunligi
To'g'ri javobi eng uzun noto'g'ri variantdan 10% dan uzun bo'lgan savollar: 209 ta (taxminan 13%). 30% dan uzun hech biri yo'q.

## 4. Mavzular o'rtasidagi qarama-qarshiliklar
Mavzular orasidagi mazmuniy qarama-qarshiliklar tekshirilmagan.

## Tekshiruv
- build_tests.js qat'iy QA: xatolar 0 fayl.
- jszip bilan qayta o'qish: 150 fayl, 1579 savol, har mavzuda 10–11 savol, kirill harflari yo'q, Comment formati to'g'ri.

## Cheklovlar
- Skript xato variantlarning mantiqiy mosligini tekshirmaydi; subagentlar ba'zi mavzularda zaif distraktorlar borligini qayd etdi (masalan 010, 019, 020, 046, 054, 055, 071, 073, 091, 148, 149).
- Raqamli variantlarga matndagi so'z qo'shilgani uchun ayrim variantlar sun'iy ko'rinishi mumkin.
- Tibbiy mazmun (raqamlar, dozalar, me'yorlar) mutaxassis tomonidan tekshirilishi kerak.
