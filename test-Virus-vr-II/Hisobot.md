# Hisobot: test-Virus-vr-II

1. **Fayllar va savollar:** 150 ta .xlsx (001.xlsx-150.xlsx), jami 1590 savol; har mavzuda 10-11 savol. Har savolda 4 variant (1 to'g'ri, 3 xato).
2. **A/B/C/D taqsimoti (to'g'ri javob):** A=398, B=392, C=399, D=401. Ketma-ket uch marta bir xil harf yo'q.
3. **To'g'ri javob 10% dan uzun savollar:** 230 ta (14,5 foiz); hech biri 30% chegarasidan oshmaydi.
4. **Mavzu matnlari o'rtasidagi farqlar:** qo'lda solishtirilmadi; savollar har bir mavzu matnidan alohida tuzilgan.

## Tekshiruv
- `build_tests.js` qat'iy QA: xato 0.
- Barcha .xlsx jszip bilan qayta o'qildi: savollar soni 10-11, kirill aralashmasi yo'q, `Comment` formati («Asos: NNN.docx (sarlavha)») barcha satrlarda to'g'ri.

## Cheklovlar
- Skript xato variantlarning mantiqiy mosligini to'liq tekshirmaydi. Subagentlar ayrim xato variantlar zaif distraktor yoki sun'iy bo'lib qolganini bildirgan (masalan 023, 035, 037, 039, 040, 054, 093, 099, 100, 147 mavzularida); ko'p partiyalar qo'lda to'liq qayta o'qilmagan.
- Raqamli variantlarga tekshiruv talabi uchun matndagi so'z qo'shilgan, shu sabab ayrim xato variantlar sun'iy ko'rinishi mumkin.
- Tibbiy mazmun (raqamlar, dozalar, me'yorlar) mutaxassis tomonidan tekshirilishi kerak.
