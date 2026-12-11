# Dictionary

Istalgan tildagi so'zni tanlangan tilga tarjima qiladigan AI lug'at. U Claude artifakti sifatida ishlaydi.

## Imkoniyatlari

- Tilni o'zi aniqlaydi: inglizcha, ruscha, nemischa, o'zbekcha va boshqa tillarda yozish mumkin.
- Javobni 14 tildan birida beradi: O'zbekcha, Русский, English, Türkçe va boshqalar.
- Yozish to'xtashi bilan tarjima o'zi chiqadi, tugma bosish shart emas.
- Transkripsiya, so'z turkumi, izoh va tarjimasi bilan misol gaplar ko'rsatiladi.
- **Sinonim** va **antonimlar** maslahat ko'rinishida chiqadi, bosilsa o'sha so'z ochiladi.
- CEFR darajasi (A1–C2), qo'llanilish chastotasi, so'z shakllari va iboralar.
- Talaffuzni tinglash, so'zni saqlash, nusxalash, tillarni almashtirish.
- Tarix va saqlangan so'zlar brauzerda saqlanadi.

**Sayt:** https://dictionaryuz.web.app

## Qanday ishlaydi

Bu bitta `index.html` fayldan iborat sahifa. U qayerda ochilishiga qarab ikki xil ishlaydi.

- **Claude ichida** (artifakt sifatida): tarjima, izoh, CEFR darajasi, iboralar va sinonimlar
  Claude orqali olinadi (`window.claude.use("sample")`), talaffuzni Claude ovozi o'qiydi.
- **Oddiy saytda** (dictionaryuz.web.app): bepul ochiq xizmatlar ishlatiladi:
  - [MyMemory](https://mymemory.translated.net): tarjima qiladi va tilni aniqlaydi;
  - [Free Dictionary API](https://dictionaryapi.dev): inglizcha izoh, misol va transkripsiyani beradi;
  - [Datamuse](https://www.datamuse.com/api/): sinonim va antonimlarni beradi.

  Talaffuzni brauzerning o'z ovozi o'qiydi. Inglizcha bo'lmagan so'zlar ingliz tili orqali
  ishlanadi, shuning uchun ularning sinonimlari inglizcha chiqadi. MyMemory bitta qurilma uchun
  kunlik bepul limitga ega.

## Joylashtirish

Sayt Firebase Hosting'da joylashgan. `build.mjs` skripti `index.html`'ni to'liq HTML hujjatga
o'raydi va `public/` papkaga yozadi. Bu qadam joylashtirishdan oldin avtomatik bajariladi.

```bash
firebase deploy --only hosting --project dictionary-web-app-uz
```

## Texnologiyalar

HTML, CSS va JavaScript. Hech qanday kutubxona ishlatilmagan. Shriftlar Google Fonts'dan olinadi:
Unbounded, Manrope va Charis SIL.
