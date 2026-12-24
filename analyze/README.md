# analyze — 1-tadqiqot: qanday mashq reyting o'sishi bilan bog'liq?

Har bir odamning tarixi davrlarga bo'linadi:

```
|---- 60 kun: nima yechgan ----| t |---- 90 kun: reyting qancha o'zgargan ----|
```

`t` — biror contest natijasi chiqqan payt. Masalan, odam 60 kunda 25 ta masala yechgan va `t` paytida
reytingi 1400 bo'lgan. 90 kundan keyin reytingi 1480 ga chiqqan. Bu bitta davr, o'sish +80.
Hamma odamlarning shunday davrlari bir-biri bilan solishtiriladi.

60 kun — biz qarab chiqqan muddat. Bu odam har kuni mashq qilgan degani emas.

## Ishga tushirish

```powershell
python -m analyze
```

Avval `collect` bilan ma'lumot yig'ish kerak, aks holda dastur shuni aytib to'xtaydi.
Dastur kam odam (masalan, 25 kishi) bilan ham ishlaydi, lekin bunday natijaga ishonib bo'lmaydi.

## Qadamlar va fayllar

`__main__.py` hamma qadamni tartib bilan bajaradi, o'qishni shundan boshlang.

| Qadam | Fayl | Vazifasi |
|---|---|---|
| 1 | `data.py` | Yig'ilgan ma'lumotni o'qiydi |
| 1 | `windows.py` | Tarixni davrlarga bo'ladi, jadval tuzadi |
| 1 | `practice.py` | 60 kunlik mashqni raqamlar bilan tasvirlaydi |
| 2 | `plots.py` | Grafiklarni chizadi |
| 2 | `levels.py` | Past, o'rta va yuqori reytinglilarni alohida solishtiradi |
| 3 | `regression.py` | Hamma ko'rsatkichlarning o'sish bilan bog'liqligini birga hisoblaydi |

## Qaysi davrlar olinadi

- faqat `collect` tasodifiy tanlagan odamlar olinadi. 2-tadqiqot uchun qo'shilganlar
  maksimal reytingi yuqori bo'lgani uchun tanlangan, ular natijani bir tomonga og'diradi
- dastlabki 6 contest tashlanadi: yangi akkauntning reytingi hali odamning haqiqiy darajasini ko'rsatmaydi
- keyingi 90 kunda kamida 2 ta contest bo'lishi kerak
- `t` dan keyin hali 90 kun o'tmagan davrlar olinmaydi
- contest paytida yechilgan masalalar mashq hisoblanmaydi: ular `t` paytidagi reytingga allaqachon ta'sir qilgan
- bitta odamning davrlari ustma-ust tushmaydi

## Jadvaldagi ustunlar (`out/windows.csv`)

| Ustun | Ma'nosi |
|---|---|
| `handle` | foydalanuvchi |
| `time` | `t` payti: 60 kunlik mashq tugab, 90 kunlik natija boshlanadi (Unix vaqti, soniyada) |
| `rating` | `t` paytidagi reyting |
| `growth` | keyingi 90 kunda reyting qancha o'zgargan |
| `next_contests` | shu 90 kunda nechta contestda qatnashgan |
| `previous_growth` | `t` dan oldingi 90 kunda reyting qancha o'zgargan |
| `solved_count` | 60 kunda nechta masala yechgan |
| `active_days` | 60 kunning nechtasida masala yechgan |
| `difficulty_gap` | yechgan masalalarining reytingi o'z reytingidan o'rtacha necha ball yuqori (manfiy bo'lsa, past) |
| `hard_share` | reytingi o'z reytingidan kamida 100 ball yuqori masalalar ulushi |
| `tag_count` | masalalar nechta har xil mavzudan |
| `upsolve_share` | o'zi qatnashgan contestning contest tugagandan keyin yechilgan masalalari ulushi |
| `fail_share` | yuborilgan yechimlar ichida noto'g'rilari ulushi |
| `band` | `rating` qaysi 200 ballik oraliqda (masalan, 1400 — 1400–1599) |
| `extra_growth` | o'sish shu oraliqdagi o'rtachadan qancha farq qiladi |

`extra_growth` nima uchun kerak: past reytingdagilar odatda tezroq o'sadi. Shuning uchun har kim
reytingi o'ziga yaqin odamlar bilan solishtiriladi.

## Regressiya qanday hisoblanadi

- Ko'rsatkichlar (`solved_count` dan `fail_share` gacha) bir xil o'lchovga keltiriladi. Shunda, masalan,
  "masalalar soni" va "qiyinlik" ni bir-biri bilan solishtirish mumkin.
- `coef` — ko'rsatkichi bir standart og'ishga katta, qolgan hamma narsasi bir xil odamlarning reytingi
  o'rtacha necha ball ko'proq o'sgani. Bu bog'liqlik, sabab emas.
- Odamlarning reyting oralig'i, keyingi contestlar soni va oldingi 90 kunlik o'sishi har xil ekani hisobga olinadi.
- Kamida 5 ta masala yechilgan davrlar olinadi.
- Ishonch oralig'i uchun odamlar 300 marta tasodifiy qayta tanlanadi va hisob takrorlanadi. Davrlar emas, odamlar tanlanadi,
  chunki bitta odamning davrlari bir-biriga o'xshash.

`SAMPLE_USERS` (`data.py`) `collect --users` dagi sondan kam bo'lmasligi kerak.

## Natija (`out/`)

| Fayl | Ichida nima bor |
|---|---|
| `windows.csv` | hamma davrlar jadvali |
| `difficulty_by_level.csv` | reyting va masala qiyinligi bo'yicha qo'shimcha o'sish |
| `regression.csv` | har bir ko'rsatkichning o'sish bilan bog'liqligi (`coef`) va 95% ishonch oralig'i (`lo`, `hi`) |
| `regression_no_momentum.csv` | xuddi shu, lekin oldingi 90 kunlik o'sish hisobga olinmagan |
| `summary.json` | qisqa yig'ma natija |
| `1_…`, `2_…`, `3_…png` | grafiklar |
