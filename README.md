# Codeforces'da reyting qanday o'sadi?

Bu tadqiqot Codeforces foydalanuvchilarining ochiq ma'lumotlari asosida ikki savolga javob izlaydi:

1. **Qanday mashq qilganlarning reytingi ko'proq o'sadi?**
   Masalan, ko'p masala yechganlarnikimi yoki qiyin masala yechganlarnikimi?
2. **Keyingi darajaga chiqqanlar qancha va qanday masala yechgan?**
   Masalan, Pupil'dan Specialist'ga chiqqanlar bunga necha kun sarflagan va nechta masala yechgan?

**Topilgan javoblar: [XULOSA.md](XULOSA.md)**

## Loyiha tuzilishi

| Papka yoki fayl | Vazifasi |
|---|---|
| [collect](collect/README.md) | Codeforces'dan ma'lumot yig'adi |
| [analyze](analyze/README.md) | 1-savolga javob beradi |
| [make_targets](make_targets/README.md) | 2-savol uchun qo'shimcha odamlarni tanlaydi |
| [roadmap](roadmap/README.md) | 2-savolga javob beradi |
| `common.py` | Hamma papkalarga kerak bo'lgan umumiy funksiyalar |
| `data/` | Yig'ilgan ma'lumot, taxminan 180 MB |
| `out/` | Tayyor natijalar |

`data/` va `out/` papkalari dastur ishga tushirilganda o'zi paydo bo'ladi.

Har bir papkaning o'z README fayli bor. Unda qoidalar va ularning sabablari yozilgan.

## O'rnatish

Bir marta bajariladi:

```powershell
python -m venv venv
.\venv\Scripts\pip install -r requirements.txt
```

## Ishga tushirish

Buyruqlarni shu tartibda bajaring.

**1. Tasodifiy tanlangan 3000 kishining ma'lumotini yig'ish** (3–4 soat)

```powershell
.\venv\Scripts\python -m collect --users 3000
```

**2. 1-savolga javob olish**

```powershell
.\venv\Scripts\python -m analyze
```

**3. 2-savol uchun qo'shimcha odamlarni tanlash**

```powershell
.\venv\Scripts\python -m make_targets
```

**4. Tanlangan odamlarning ma'lumotini yig'ish** (2–3 soat)

```powershell
.\venv\Scripts\python -m collect --handles-file data\targets_v2.txt
```

**5. 2-savolga javob olish**

```powershell
.\venv\Scripts\python -m roadmap
```

Ma'lumot yig'ish to'xtab qolsa, o'sha buyruqni qayta bajaring: u to'xtagan joyidan davom etadi.

## Natijalar

Hammasi `out/` papkasida:

| Fayl | Ichida nima bor |
|---|---|
| `1_baseline_by_band.png` | har xil reytingdagilar 90 kunda o'rtacha qancha o'sgani |
| `2_practice_vs_growth.png` | mashq turi va reyting o'sishi |
| `3_regression.png` | mashqning hamma ko'rsatkichlari birga solishtirilgani |
| `difficulty_by_level.csv` | masala qiyinligi va o'sish: past, o'rta va yuqori reytinglilar alohida |
| `ROADMAP.md` | keyingi darajaga chiqqanlar haqida hisobot |
| `4_roadmap_difficulty.png` | ular yechgan masalalarning qiyinligi |
| `roadmap.json` | shu natijalarning to'liq ko'rinishi, JSON formatida |

Qolgan fayllar [analyze](analyze/README.md) papkasining README faylida tushuntirilgan.

## Natijani qanday tushunish kerak

- **Bu bog'liqlik, sabab emas.** Masalan, qiyin masala yechganlarning reytingi ko'proq o'sgan bo'lsa, bunga
  aynan qiyin masalalar sabab bo'lgani isbotlanmaydi. Balki kuchliroq odamlar qiyinroq masala tanlagandir.
- **Faqat Codeforces'dagi mashq ko'rinadi.** Boshqa saytlarda yechilgan masalalar hisobga olinmaydi.
- **Contestlarda qatnashib turganlar o'rganiladi.** Codeforces'ni erta tashlab ketganlar tahlilga kirmaydi.
- **Odamlar har xil reytingdan ataylab teng olingan.** Shuning uchun ularning soni Codeforces'dagi haqiqiy
  taqsimotni ko'rsatmaydi.
