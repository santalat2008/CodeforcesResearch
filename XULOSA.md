# Tadqiqot xulosasi

## Mundarija

1. [Qisqacha javob](#1-qisqacha-javob)
2. [Ma'lumot qanday yig'ilgan](#2-malumot-qanday-yigilgan)
3. [1-tadqiqot: qanday mashq reyting o'sishi bilan bog'liq?](#3-1-tadqiqot-qanday-mashq-reyting-osishi-bilan-bogliq)
4. [2-tadqiqot: keyingi darajaga chiqqanlar qancha va qanday masala yechgan?](#4-2-tadqiqot-keyingi-darajaga-chiqqanlar-qancha-va-qanday-masala-yechgan)
5. [Darajalar bo'yicha batafsil](#5-darajalar-boyicha-batafsil)
6. [Umumiy xulosa](#6-umumiy-xulosa)
7. [Bundan qanday foydalansa bo'ladi](#7-bundan-qanday-foydalansa-boladi)
8. [Cheklovlar](#8-cheklovlar)

## 1. Qisqacha javob

**Qanday mashq qilganlarning reytingi ko'proq o'sgan?**
O'z reytingidan ancha qiyin masala yechganlarniki. Masalalari o'z reytingidan o'rtacha 300 balldan ko'proq qiyin
bo'lganlar o'ziga yaqin reytingdagilardan 90 kunda o'rtacha 64 ball ko'proq o'sgan. Yechilgan masalalar sonining o'zi
esa deyarli farq bermagan.

**Keyingi darajaga chiqqanlar qancha va qanday masala yechgan?**
Ko'pchilik darajalarda ular oyiga 17–23 ta masala yechgan, chiqa olmaganlar esa 4–12 ta. Ko'tarilganlarning masalalari
hamma darajada biroz qiyinroq ham bo'lgan.

Bularning hammasi bog'liqlik. Aynan shu mashq reytingni oshirgani isbotlanmagan.

## 2. Ma'lumot qanday yig'ilgan

Ma'lumot Codeforces'ning ochiq API xizmatidan 2026-yil 24-dekabrda olingan:

| Nima | Qancha |
|---|---|
| Foydalanuvchilar | 5135 |
| Contest natijalari | 201 725 |
| Yuborilgan yechimlar | 6 732 736 |

Odamlar ikki bosqichda tanlangan:

- **3000 kishi — asosiy namuna.** Reyting 200 ballik oraliqlarga bo'lingan va har biridan navbat bilan tasodifiy
  odam olingan. Shunchaki tasodifiy tanlansa, yuqori reytingdagilar juda kam tushib qolardi.
- **2135 kishi — faqat 2-tadqiqot uchun.** Bular maksimal reytingi 2600 va undan yuqori bo'lganlar hamda 2020-yil
  iyunidan keyin ro'yxatdan o'tgan past va o'rta reytinglilar.

1-tadqiqotda faqat asosiy namuna ishlatilgan. Qo'shimcha odamlar erishgan reytingiga qarab tanlangan, ular
natijani bir tomonga og'dirib yuborardi.

## 3. 1-tadqiqot: qanday mashq reyting o'sishi bilan bog'liq?

### Qanday o'lchandi

Har bir odamning tarixi davrlarga bo'lindi. Bitta davrda uning 60 kunlik mashqi va shundan keyingi 90 kunda reytingi
qancha o'zgargani ko'rildi. Contest paytida yechilgan masalalar mashq hisoblanmadi.

3000 kishidan 1958 tasida yaroqli davr topildi, jami 10 986 ta. Qolganlarda asosan contestlar yetarli bo'lmagan: dastlabki
6 contest hisobga olinmaydi va keyingi 90 kunda kamida 2 ta contest bo'lishi kerak.

### Boshlang'ich reyting o'sishga kuchli bog'liq

| Boshlang'ich reyting | 90 kunda o'rtacha o'sish | Davrlar soni |
|---|---|---|
| 1000 dan past | +100 ball | 292 |
| 1000–1199 | +110 ball | 452 |
| 1200–1399 | +122 ball | 658 |
| 1400–1599 | +113 ball | 922 |
| 1600–1799 | +105 ball | 1243 |
| 1800–1999 | +91 ball | 1438 |
| 2000–2199 | +65 ball | 1552 |
| 2200–2399 | +57 ball | 1401 |
| 2400–2599 | +48 ball | 1142 |
| 2600 va undan yuqori | +19 ball | 1886 |

![Har xil reytingdagilarning 90 kunlik o'sishi](out/1_baseline_by_band.png)

Yuqoriga chiqqan sari o'sish sekinlashadi. Shuning uchun 1300 reytingli odamni 2500 reytingli odam bilan solishtirib
bo'lmaydi. Quyida har kim o'z oralig'idagi odamlar bilan solishtirilgan. **Qo'shimcha o'sish** — o'sish shu
oraliqdagi o'rtachadan necha ball farq qilgani.

Jadvaldagi hamma o'sishlar musbat, lekin bu Codeforces'da hamma o'sadi degani emas: bu yerda faqat contestlarda
qatnashishda davom etganlar bor. Ularning ham 30 foizida reyting 90 kunda o'smagan.

### Masalalarning qiyinligi

60 kunda kamida 10 ta masala yechganlar (± — 95% ishonch oralig'i):

| Masalalarning o'rtacha reytingi | Qo'shimcha o'sish | Davrlar soni |
|---|---|---|
| o'z reytingidan 300 balldan ko'proq oson | −10 ± 5 | 2910 |
| 150–300 ball oson | −6 ± 8 | 931 |
| 0–150 ball oson | +6 ± 9 | 890 |
| 0–150 ball qiyin | −4 ± 10 | 643 |
| 150–300 ball qiyin | **+24 ± 16** | 386 |
| 300 balldan ko'proq qiyin | **+64 ± 15** | 448 |

Bundan uch narsa ko'rinadi:

- **Farq taxminan 150 balldan boshlanadi.** O'z reytingiga yaqin masalalar yechganlar orasida aniq farq yo'q.
- **Juda oson masalalar foyda bermagan.** Ularni yechganlar o'rtachadan biroz kam o'sgan.
- **Qiyin masala yechadiganlar kam.** Davrlarning qariyb yarmida masalalar o'z reytingidan 300 balldan ko'proq oson
  bo'lgan. 300 balldan ko'proq qiyinlari atigi 7 foiz.

Bu natija reytingning hamma darajasida takrorlangan:

| O'z reytingi | 300+ ball oson | 0–300 ball oson | 0–300 ball qiyin | 300+ ball qiyin |
|---|---|---|---|---|
| 1600 dan past | −28 | −14 | +9 | **+98** |
| 1600–2099 | −10 | +5 | +11 | **+61** |
| 2100 va undan yuqori | −9 | +8 | −3 | **+43** |

Reyting qancha past bo'lsa, farq shuncha katta. Oxirgi ustunning har bir katagida 115–170 ta davr bor, shuning uchun
aniq ballga emas, umumiy yo'nalishga qarash kerak.

![60 kunlik mashq va keyingi 90 kundagi o'sish](out/2_practice_vs_growth.png)

### Masalalar soni

| 60 kunda yechilgan masalalar | Qo'shimcha o'sish |
|---|---|
| 0 | +3 ± 7 |
| 1–5 | −5 ± 7 |
| 6–15 | −2 ± 6 |
| 16–30 | +2 ± 7 |
| 31–60 | −4 ± 7 |
| 61 va undan ko'p | +8 ± 7 |

Bu kutilmagan natija: 60 tagacha masala yechganlar orasida aniq farq yo'q. Hatto 60 kunda mashq uchun birorta ham
masala yechmaganlar o'rtachadan orqada qolmagan. Lekin ular ham contestlarda qatnashgan, contestdagi masalalar esa
bu yerda sanalmaydi. Boshqa saytlarda mashq qilgan bo'lishlari ham mumkin.

### Mavzular soni

60 kunda kamida 10 ta masala yechganlar:

| Nechta har xil mavzu | Qo'shimcha o'sish |
|---|---|
| 1–10 | −15 ± 13 |
| 11–15 | −15 ± 9 |
| 16–20 | −2 ± 7 |
| 21–25 | +6 ± 6 |
| 26 va undan ko'p | +14 ± 7 |

Mavzusi ko'p bo'lganlar ko'proq o'sgan. Ko'p masala yechganlarda mavzu ham o'z-o'zidan ko'payadi, lekin masalalar
soni hisobga olinganda ham bu bog'liqlik saqlanib qolgan.

### Hamma ko'rsatkichlar birga

Regressiya hamma ko'rsatkichni birga solishtiradi. U qolgan narsalari bir xil bo'lgan odamlarda bitta ko'rsatkich
farq qilsa, o'sish necha ball farq qilishini ko'rsatadi. Kamida 5 ta masala yechilgan 7412 ta davr olingan.

| Ko'rsatkich | Bog'liqlik, ball | 95% ishonch oralig'i | Ishonsa bo'ladimi |
|---|---|---|---|
| Masalalar o'z reytingidan qancha qiyin | +21 | 14 … 28 | Ha |
| Har xil mavzular soni | +15 | 10 … 19 | Ha, lekin kuchsizroq |
| Qiyin masalalar ulushi | +10 | 3 … 16 | Ha, birinchi qator bilan bir narsani o'lchaydi |
| Yechilgan masalalar soni | +11 | 6 … 25 | Yo'q, pastda tushuntirilgan |
| Masala yechilgan kunlar soni | −20 | −29 … −14 | Yo'q, pastda tushuntirilgan |
| Contestdan keyin yechilganlar ulushi | −6 | −10 … −2 | Yo'q, pastda tushuntirilgan |
| Noto'g'ri yechimlar ulushi | −1 | −5 … 2 | Bog'liqlik topilmadi |

Bog'liqlik ko'rsatkich bir standart og'ishga, ya'ni odamlar orasidagi odatiy farqqa oshgandagi o'zgarishni bildiradi.

![Mashq ko'rsatkichlari va reyting o'sishi](out/3_regression.png)

**Mashq kunlari nega manfiy?** Bu ko'p kun mashq qilish zararli degani emas. Ko'p masala yechgan odam odatda ko'p
kun ham mashq qiladi, shuning uchun regressiya ikkalasining hissasini ishonchli ajrata olmaydi: biriga ortiqcha
musbat, ikkinchisiga ortiqcha manfiy ball beradi. Har biri alohida olinsa, ikkalasida ham aniq bog'liqlik ko'rinmaydi.

**Contestdan keyin yechish (upsolving) zararlimi?** Bunday deb bo'lmaydi. Hisoblash usuli biroz o'zgartirilsa, bu
bog'liqlik yo'qoladi. Demak, bu ma'lumotdan u haqda xulosa chiqarib bo'lmaydi.

### Qiyinlik haqidagi natija qanchalik mustahkam

Balki qiyin masalani asosan tajribasi kam, tez o'sayotgan odamlar yechar? Shuni tekshirish uchun hisob boshqa usullarda
takrorlandi:

- **aniq reyting va shu paytgacha qatnashgan contestlar soni qo'shimcha hisobga olindi:** 300 balldan ko'proq qiyin
  masala yechganlarning ustunligi 64 o'rniga 60 ball bo'ldi;
- **har bir odam faqat o'zi bilan solishtirildi:** odamning o'zi ham qiyinroq masala yechgan davrlaridan keyin ko'proq
  o'sgan.

Ikkala holda ham natija saqlandi.

## 4. 2-tadqiqot: keyingi darajaga chiqqanlar qancha va qanday masala yechgan?

### Qanday o'lchandi

Codeforces darajalari (Newbie, Pupil, Specialist va hokazo) bo'yicha ikki guruh solishtirildi:

- **ko'tarilganlar** — keyingi darajaga chiqqanlar. Ularning darajaga kirganidan keyingisiga chiqquncha bo'lgan
  davri olindi;
- **chiqa olmaganlar** — shu darajaga yetib, keyingisiga hech qachon chiqmaganlar. Ularning darajaga kirganidan keyingi
  365 kuni olindi.

Tahlilga 3983 kishi kirdi. Bitta odam bir nechta darajada sanalishi mumkin. Contest paytida yechilgan masalalar
ham hisobga olindi.

Quyidagi sonlar — **mediana**: odamlarning yarmida bundan kam, yarmida ko'p.

### Ko'tarilganlar tezroq mashq qilgan

30 kunda yechilgan masalalar:

| Daraja | Ko'tarilganlar | Chiqa olmaganlar |
|---|---|---|
| Newbie | 14 | 4 |
| Pupil | 22 | 4 |
| Specialist | 23 | 7 |
| Expert | 20 | 7 |
| Candidate Master | 19 | 9 |
| Master | 17 | 11 |
| International Master | 19 | 11 |
| Grandmaster | 17 | 10 |
| International Grandmaster | 17 | 12 |

Farq past darajalarda eng katta: Pupil'da 5 baravardan ko'proq. Master va undan yuqorida u 1,4–1,8 baravarga tushadi:
u yerda chiqa olmaganlar ham ko'p mashq qiladi.

Farqning bir qismi hisoblash usulidan kelib chiqqan bo'lishi mumkin: chiqa olmaganlarning bir yilida umuman mashq
qilmagan oylari ham bor. Newbie qatoridagi sonlar esa ikkala guruhda ham biroz oshirilgan: masalalar akkaunt
ochilganidan, kunlar birinchi contestdan sanalgan.

[ROADMAP.md](out/ROADMAP.md) dagi sonlar boshqacha ko'rinadi. Masalan, Specialist darajasida ko'tarilganlar 41 ta,
chiqa olmaganlar 80 ta masala yechgan. Ularni to'g'ridan-to'g'ri solishtirib bo'lmaydi: birinchisi 72 kunda,
ikkinchisi bir yilda yechilgan.

### Ko'tarilganlar biroz qiyinroq masala yechgan

Yechilgan masalalar reytingi:

| Daraja | Ko'tarilganlar | Chiqa olmaganlar | Ko'tarilganlarning eng qiyin choragi |
|---|---|---|---|
| Newbie | 900 | 800 | 1100 dan yuqori |
| Pupil | 1100 | 1000 | 1375 dan yuqori |
| Specialist | 1250 | 1100 | 1500 dan yuqori |
| Expert | 1400 | 1250 | 1800 dan yuqori |
| Candidate Master | 1650 | 1400 | 2000 dan yuqori |
| Master | 1800 | 1700 | 2200 dan yuqori |
| International Master | 1900 | 1700 | 2300 dan yuqori |
| Grandmaster | 1900 | 1850 | 2400 dan yuqori |
| International Grandmaster | 2000 | 1900 | 2500 dan yuqori |

Farq hamma darajada bir tomonga: 50 dan 250 ballgacha.

Yana bir narsa e'tiborga loyiq. Pupil va undan yuqorida ko'tarilganlar yechgan masalalarning yarmidan ko'pi o'z
darajasidan **oson** bo'lgan. Ya'ni ular faqat qiyin masala yechmagan: oson masalalar ko'p, lekin ularning yonida
keyingi daraja qiyinligidagi masalalar ham bor.

![Keyingi darajaga chiqqanlar yechgan masalalar](out/4_roadmap_difficulty.png)

### Ko'tarilish uchun qancha vaqt ketgan

Ro'yxatga juda kuchli ishtirokchilar ataylab ko'proq olingan, ular esa quyi darajalardan tez o'tib ketgan. Shuning uchun
ikkinchi ustun oddiy ishtirokchi uchun haqiqatga yaqinroq: unda shu keyingi darajadan yuqoriga hali chiqmaganlar bor.

| Qayerdan qayerga | Hamma ko'tarilganlar | Undan yuqoriga chiqmaganlar |
|---|---|---|
| Newbie → Pupil | 214 kun | 290 kun |
| Pupil → Specialist | 78 kun | 120 kun |
| Specialist → Expert | 72 kun | 127 kun |
| Expert → Candidate Master | 136 kun | 206 kun |
| Candidate Master → Master | 117 kun | 159 kun |
| Master → International Master | 220 kun | 253 kun |
| International Master → Grandmaster | 91 kun | 96 kun |
| Grandmaster → International Grandmaster | 248 kun | 258 kun |
| International Grandmaster → Legendary Grandmaster | 485 kun | — |

Bu faqat ko'tarila olganlarning vaqti. Hamma ham shuncha vaqtda ko'tariladi degani emas.

Ba'zi darajalardan o'tish tez, chunki ularning o'zi tor. Masalan, International Master atigi 100 ballni (2300–2399),
Expert esa 300 ballni (1600–1899) qamrab oladi.

### Mavzular

Hamma darajada eng ko'p yechilgan mavzular deyarli bir xil: `greedy`, `math` va `implementation`. Daraja oshgan sari
`implementation` kamayadi, `dp` va `data structures` ko'payadi:

| Mavzu | Newbie | Specialist | Candidate Master | Grandmaster |
|---|---|---|---|---|
| greedy | 17,1% | 15,1% | 11,8% | 11,0% |
| math | 16,9% | 13,8% | 11,5% | 10,7% |
| implementation | 16,2% | 13,5% | 10,4% | 7,2% |
| dp | 3,5% | 5,8% | 7,6% | 8,2% |
| data structures | 2,5% | 4,1% | 6,0% | 6,5% |

Ko'tarilganlar va chiqa olmaganlar orasida mavzu bo'yicha farq kichik. Eng sezilarlilari:

- **Newbie:** ko'tarilganlarda `two pointers`, `binary search` va `dp` 1,35–1,5 baravar ko'p uchraydi, `implementation`
  va `strings` esa taxminan 25 foizga kam.
- **Pupil'dan Master'gacha:** `dp` 1,1–1,2 baravar ko'p, `greedy` esa 10–17 foizga kam.
- **Candidate Master:** `graphs` va `dfs and similar` taxminan 1,3 baravar ko'p.
- **Grandmaster va undan yuqori:** deyarli farq yo'q.

## 5. Darajalar bo'yicha batafsil

"Ko'pchilikda" — ko'tarilganlarning o'rtadagi 50 foizi.

### Newbie → Pupil

860 kishi ko'tarilgan, 144 kishi chiqa olmagan. Ko'tarilganlar 86 ta masala yechgan (ko'pchilikda 46–186) va 14 ta
contestda qatnashgan. Masalalar asosan 800–1000 reytingli. Bu bosqichda ko'pchilik bir xil klassik masalalardan
boshlaydi: [4A](https://codeforces.com/problemset/problem/4/A) ni ko'tarilganlarning 43 foizi,
[71A](https://codeforces.com/problemset/problem/71/A) ni 36 foizi yechgan. Keyingi darajalarda bunday umumiy masalalar
deyarli yo'q, har kim o'z yo'lidan boradi.

### Pupil → Specialist

1087 kishi ko'tarilgan, 212 kishi chiqa olmagan. 48 ta masala (ko'pchilikda 17–114) va 7 ta contest. Masalalar
asosan 1000–1300 reytingli. Mashq tezligidagi farq aynan shu darajada eng katta: 30 kunda 22 ta va 4 ta.

### Specialist → Expert

1334 kishi ko'tarilgan, 216 kishi chiqa olmagan. 41 ta masala (ko'pchilikda 15–121) va 5 ta contest. Masalalar
asosan 1100–1400 reytingli, eng qiyin choragi 1500 dan boshlanadi.

### Expert → Candidate Master

1695 kishi ko'tarilgan, 305 kishi chiqa olmagan. 68 ta masala (ko'pchilikda 24–172) va 8 ta contest. Masalalar
asosan 1250–1600 reytingli, eng qiyin choragi 1800 dan boshlanadi. Bu daraja oldingi ikkitasidan kengroq (300 ball),
shuning uchun ko'proq vaqt oladi.

### Candidate Master → Master

1587 kishi ko'tarilgan, 237 kishi chiqa olmagan. 65 ta masala (ko'pchilikda 22–152) va 6 ta contest. Masalalar asosan
1500–1800 reytingli. Qiyinlikdagi farq shu darajada eng katta: ko'tarilganlarda 1650, chiqa olmaganlarda 1400.

### Master → International Master

1509 kishi ko'tarilgan, 125 kishi chiqa olmagan. 119 ta masala (ko'pchilikda 41–263) va 7 ta contest. Masalalar asosan
1600–2050 reytingli, eng qiyin choragi 2200 dan boshlanadi.

### International Master → Grandmaster

1383 kishi ko'tarilgan, 45 kishi chiqa olmagan. 45 ta masala (ko'pchilikda 15–127) va 3 ta contest. Chiqa olmaganlar
juda kam, shuning uchun bu darajadagi taqqoslashga ehtiyot bo'lib qarash kerak.

### Grandmaster → International Grandmaster

1380 kishi ko'tarilgan, 99 kishi chiqa olmagan. 125 ta masala (ko'pchilikda 41–285) va 7 ta contest. Har uchinchi odamga
bir yildan ko'p vaqt kerak bo'lgan.

### International Grandmaster → Legendary Grandmaster

265 kishi ko'tarilgan, 705 kishi chiqa olmagan. Chiqa olmaganlar ko'tarilganlardan ko'p bo'lgan yagona daraja shu.
252 ta masala (ko'pchilikda 123–544), 16 ta contest va 485 kun ketgan. Ko'tarilganlarning 64 foiziga bir yildan
ko'p vaqt kerak bo'lgan.

Ko'tarilgan va chiqa olmaganlar sonidan "ko'tarilish ehtimoli" ni hisoblab bo'lmaydi: odamlar tasodifiy emas, erishgan
reytingiga qarab ham tanlangan.

## 6. Umumiy xulosa

**Ikkala tadqiqotda ham takrorlangan natija: reytingi ko'proq o'sganlar qiyinroq masala yechgan.** Ikki tadqiqot
boshqa-boshqa usulda qilingan, shuning uchun bu natija eng ishonchlisi.

**Masalalar soni haqida natijalar har xil.** 1-tadqiqotda u deyarli farq bermadi, 2-tadqiqotda esa ko'tarilganlar
tezroq mashq qilgan. Buning sabablari bor:

- 1-tadqiqot contestda yechilgan masalalarni sanamaydi, 2-tadqiqot sanaydi;
- 1-tadqiqot keyingi 90 kunni ko'radi, 2-tadqiqot esa darajadan chiqqunga qadar bo'lgan davrni;
- 2-tadqiqotda chiqa olmaganlarning mashq qilmagan oylari ham hisobga kiradi.

Shuning uchun "ko'p masala yechish foydasiz" deb ham, "ko'p yechsang, albatta ko'tarilasan" deb ham bo'lmaydi.

## 7. Bundan qanday foydalansa bo'ladi

Bular isbotlangan retsept emas, natijalardan kelib chiqadigan ehtiyotkor maslahatlar:

1. **Faqat oson masala yechmang.** Mashqqa o'z reytingingizdan 150–300 ball va undan qiyin masalalarni ham qo'shing.
2. **Oson masalalardan butunlay voz kechish ham shart emas.** Ko'tarilganlar ularni ham ko'p yechgan.
3. **Mavzularni almashtirib turing.** Mavzusi ko'p bo'lganlar ko'proq o'sgan.
4. **Muntazam mashq qiling.** Ko'pchilik darajalarda ko'tarilganlar oyiga 20 taga yaqin masala yechgan.
5. **Masala sonini quvmang.** Sonning o'zi katta farq bermagan.

## 8. Cheklovlar

- **Sabab isbotlanmagan.** Kuchliroq yoki g'ayratliroq odamlar qiyin masalani o'zi tanlagan bo'lishi mumkin. Unda
  reytingni qiyin masala emas, ularning kuchi yoki g'ayrati oshirgan bo'ladi.
- **Faqat Codeforces ko'rinadi.** Boshqa saytlardagi mashq, kitob, kurs va to'garaklar hisobga olinmagan.
- **Faqat contestlarda qatnashib turganlar o'rganilgan.** Tashlab ketganlar tahlilga kirmagan.
- **Tanlov Codeforces'dagi haqiqiy taqsimotni ko'rsatmaydi.** Odamlar har xil reytingdan ataylab teng olingan,
  kuchlilar esa qo'shimcha qo'shilgan.
- **Yechimni kim yozgani noma'lum.** Birovdan ko'chirilgan yechimlarni bu ma'lumotda ajratib bo'lmaydi.
- **O'rtacha son hamma uchun emas.** Bir xil mashq qilgan odamlarning natijasi ham bir-biridan katta farq qiladi.

Quyidagilar shu xulosa uchun alohida hisoblangan, dastur ularni `out/` papkasiga yozmaydi: 30 kunlik taqqoslash,
"undan yuqoriga chiqmaganlar" ustuni, chiqa olmaganlarning masalalari qiyinligi, mavzular soni jadvali va
"qanchalik mustahkam" bo'limidagi tekshiruvlar. Ma'lumot qaytadan yig'ilsa, bu fayldagi sonlar o'zi yangilanmaydi.
