# Hisobot: test-VirLab-vr-oliy

1. **Fayllar va savollar:** 149 ta .xlsx (001.xlsx-149.xlsx), jami 1578 savol; har mavzuda 10-11 savol. Har savolda 4 variant (1 to'g'ri, 3 xato).
2. **A/B/C/D taqsimoti (to'g'ri javob):** A=392, B=394, C=397, D=395. Ketma-ket uch marta bir xil harf yo'q.
3. **To'g'ri javob 10% dan uzun savollar:** 213 ta (13,5 foiz); hech biri 30% chegarasidan oshmaydi.
4. **Mavzu matnlari o'rtasidagi farqlar:** qo'lda solishtirilmadi; savollar har bir mavzu matnidan alohida tuzilgan.

## Tekshiruv
- `build_tests.js` qat'iy QA: xato 0.
- Barcha .xlsx jszip bilan qayta o'qildi: savollar soni 10-11, kirill aralashmasi yo'q, `Comment` formati («Asos: NNN.docx (sarlavha)») barcha satrlarda to'g'ri.

## Cheklovlar
- Skript xato variantlarning mantiqiy mosligini to'liq tekshirmaydi. Subagentlar ayrim xato variantlar zaif distraktor yoki sun'iy bo'lib qolganini bildirgan (masalan 004, 005, 007, 009, 022, 027, 029, 034, 039, 045, 057, 060, 067, 069, 126, 143, 144 mavzularida); ko'p partiyalar qo'lda to'liq qayta o'qilmagan.
- Raqamli variantlarga tekshiruv talabi uchun matndagi so'z qo'shilgan, shu sabab ayrim xato variantlar sun'iy ko'rinishi mumkin.
- Tibbiy mazmun (raqamlar, dozalar, me'yorlar) mutaxassis tomonidan tekshirilishi kerak.
