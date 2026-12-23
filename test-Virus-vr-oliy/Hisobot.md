# Hisobot: test-Virus-vr-oliy

1. **Fayllar va savollar:** 149 ta .xlsx (001.xlsx-149.xlsx), jami 1604 savol; har mavzuda 10-11 savol. Har savolda 4 variant (1 to'g'ri, 3 xato).
2. **A/B/C/D taqsimoti (to'g'ri javob):** A=401, B=398, C=405, D=400. Ketma-ket uch marta bir xil harf yo'q.
3. **To'g'ri javob 10% dan uzun savollar:** 188 ta (11,7 foiz); hech biri 30% chegarasidan oshmaydi.
4. **Mavzu matnlari o'rtasidagi farqlar:** avtomatik ravishda aniqlanmadi; savollar har bir mavzu matnidan alohida tuzilgan, mavzular o'rtasidagi ziddiyatlar qo'lda solishtirilmagan.
5. **[tasdiqlanmagan] belgili faktlar:** mavzu matnlarida bunday belgi uchramadi. Mavzu matnlaridagi tasdiqlanmagan ma'lumotlar `mavzu-Virus-vr-oliy/_build/tasdiqlanmagan.md` da.

## Tekshiruv
- `build_tests.js` qat'iy QA: xato 0.
- Barcha .xlsx jszip bilan qayta o'qildi: savollar soni 10-11, kirill aralashmasi yo'q, `Comment` formati («Asos: NNN.docx (sarlavha)») barcha satrlarda to'g'ri.

## Cheklovlar
- Skript xato variantlarning mantiqiy mosligini (2a-band) to'liq tekshirmaydi. Subagentlar ayrim xato variantlar zaif distraktor bo'lib qolganini bildirgan (masalan, 031, 124, 138, 144, 147-mavzularda).
- Tibbiy mazmun (raqamlar, dozalar, me'yorlar) mutaxassis tomonidan tekshirilishi kerak.
