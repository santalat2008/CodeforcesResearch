# roadmap — 2-tadqiqot: keyingi darajaga chiqqanlar qancha va qanday masala yechgan?

Har bir daraja uchun ikki guruh solishtiriladi:

- **ko'tarilganlar** — keyingi darajaga chiqqanlar. Darajaga kirgan paytdan keyingisiga chiqqan paytgacha
  bo'lgan davri olinadi.
- **qotib qolganlar** — shu darajaga yetib, keyingisiga hech qachon chiqmaganlar. Darajaga kirganidan keyingi
  365 kuni olinadi.

Masalan: Pupil'dan Specialist'ga chiqqanlar bunga necha kun sarflagan, shu vaqtda nechta va qanday
qiyinlikdagi masala yechgan?

Bu ko'tarilganlar nima qilganini ko'rsatadi. Aynan shu masalalar ko'tarilishga sabab bo'lganini isbotlamaydi.

## Ishga tushirish

```powershell
python -m roadmap
```

Avval `collect` bilan ma'lumot yig'ish kerak. Yuqori darajalarda odam yetarli bo'lishi uchun
[make_targets](../make_targets/README.md) ro'yxatidagilarni ham yuklang.

## Fayllar

| Fayl | Vazifasi |
|---|---|
| `__main__.py` | Hamma qadamni tartib bilan bajaradi |
| `phases.py` | Odam har bir darajada qachondan qachongacha bo'lganini topadi |
| `groups.py` | Odamlarni ko'tarilganlar va qotib qolganlarga ajratadi |
| `stats.py` | Ketgan kun, masalalar soni, qiyinligi, mavzulari va eng ko'p yechilgan masalalarni hisoblaydi |
| `report.py` | Hisobotni yozadi, grafikni chizadi |

## Qoidalar

- Daraja dastlabki 5 contestdan keyingi reyting bo'yicha aniqlanadi: yangi akkauntning reytingi hali odamning
  haqiqiy darajasini ko'rsatmaydi.
- Newbie davriga akkaunt ochilganidan beri yechilgan hamma masala kiradi, kunlar esa birinchi contestdan sanaladi.
  Qolgan darajalar odam u yerga birinchi marta kirgan paytdan boshlanadi.
- Darajaga yuqoridan tushib kelganlar bu daraja bo'yicha olinmaydi: ular oldin yuqoriroqda bo'lgan.
- Contest paytida yechilgan masalalar ham sanaladi (`analyze` da ular sanalmaydi).
- Qotib qolganlar shu 365 kunda kamida 3 ta contestda qatnashgan bo'lishi kerak.
- Darajaga kirganiga hali 365 kun bo'lmaganlar qotib qolgan hisoblanmaydi: ular hali ko'tarilishi mumkin.
- Qiyinlik va mavzularda har bir odam teng hisoblanadi, ko'p masala yechgan odam natijani o'ziga tortmaydi.
- Biror darajadan 30 kishidan kam ko'tarilgan bo'lsa, u hisobotga kirmaydi.

`lift` — mavzuning ko'tarilganlardagi ulushi qotib qolganlardagidan necha baravar katta. 1 dan kichik bo'lsa,
bu mavzu ko'tarilganlarda kamroq uchraydi.

## Natija

- `out/ROADMAP.md` — o'qish uchun hisobot
- `out/roadmap.json` — shu natijalarning to'liq ko'rinishi, JSON formatida
- `out/4_roadmap_difficulty.png` — har bir darajada yechilgan masalalar qiyinligi grafigi
