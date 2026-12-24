# collect — ma'lumot yig'ish

Codeforces'dan odamlarning reyting tarixini va yuborgan yechimlarini yuklaydi.
Tadqiqotning birinchi qadami: qolgan modullar shu ma'lumot bilan ishlaydi.

## Ishga tushirish

```powershell
python -m collect --users 3000
python -m collect --handles-file data\targets_v2.txt
```

Birinchi buyruq tasodifiy tanlangan 3000 kishini, ikkinchisi fayldagi ro'yxatda yozilgan odamlarni yuklaydi.
3000 kishini yuklashga 3–4 soat ketadi: har bir odam uchun 2 ta so'rov kerak, Codeforces esa
2 soniyada bitta so'rovga ruxsat beradi.
Dastur to'xtab qolsa, o'sha buyruqni qayta ishga tushiring: yuklangan odamlar qayta yuklanmaydi.

## Fayllar

| Fayl | Vazifasi |
|---|---|
| `__main__.py` | Hamma qadamni bajaradi: ro'yxatni oladi va odamlarni birma-bir yuklaydi |
| `api.py` | Codeforces'ga so'rov yuboradi, xato bo'lsa qayta urinadi |
| `lists.py` | Codeforces'dagi hamma foydalanuvchilar va masalalar ro'yxatini yuklaydi |
| `sampling.py` | Kimlarni yuklashni tasodifiy tanlaydi |
| `users.py` | Bitta odamning tarixini yuklab, faylga yozadi |

## Qanday ishlaydi

- So'rovlar orasida 2,1 soniya kutiladi. Xato bo'lsa, so'rov jami 6 martagacha yuboriladi.
- Reyting 200 ballik oraliqlarga bo'linadi va har biridan navbat bilan bittadan odam olinadi. Aks holda
  namunada past reytingdagilar juda ko'p, yuqori reytingdagilar juda kam bo'lardi.
- 1000 dan pastlar bitta oraliq, 2800 va undan yuqorilar ham bitta oraliq hisoblanadi.
- Fayl avval `.tmp` nomi bilan yoziladi, to'liq yozilgach asl nomini oladi. Dastur to'xtab qolsa, chala fayl
  tayyor hisoblanmaydi va odam keyingi safar qaytadan yuklanadi.
- `akkaunt topilmadi` — akkaunt o'chirilgan yoki nomi o'zgargan, u o'tkazib yuboriladi.
- `yuklab bo'lmadi` — internet yoki Codeforces ishlamagan. Buyruqni qayta ishga tushirsangiz, yana urinadi.

## Natija

- `data/users/<handle>.json.gz` — har bir odam uchun bitta fayl
  - `rating` — qatnashgan contestlari: `[vaqt, contest, oldingi reyting, yangi reyting]`
  - `subs` — yuborgan yechimlari: `[vaqt, natija, contest, masala, qatnashish turi, o'tgan testlar soni]`
- `data/problems.json` — masalalarning reytingi va mavzulari (teglari)
- `data/rated_list.json` — hamma foydalanuvchilar ro'yxati, odamlar shundan tanlanadi.
  O'chirmang: qayta yuklansa, boshqa odamlar tanlanishi mumkin.
