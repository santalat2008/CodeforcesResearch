# make_targets — qo'shimcha odamlarni tanlash

2-tadqiqot (`roadmap`) darajadan darajaga o'tganlarni o'rganadi. Tasodifiy namunada bunday odamlar
yetarli bo'lmagani uchun bu modul qo'shimcha odamlarni tanlaydi.
U faqat ro'yxat tuzadi, ularning tarixini `collect` yuklaydi.

Kimlar tanlanadi:

- maksimal reytingi 2600 va undan yuqori bo'lganlarning hammasi: eng yuqori darajalarda odam kam
- 2020-yil 1-iyundan boshlab ochilgan akkauntlar, maksimal reytingi bo'yicha to'rtta oraliqning har biridan
  325 tagacha: 1200–1399, 1400–1599, 1600–1899, 1900–2099

2020-yil iyuni nega: shu vaqtdan boshlab yangi akkauntlarning reytingi 0 dan boshlanadi.
Shuning uchun ularning Newbie'dan boshlab qanday ko'tarilganini to'liq ko'rish mumkin.

Allaqachon yuklangan odamlar ro'yxatga kirmaydi.

## Ishga tushirish

Avval `collect --users 3000` tugagan bo'lishi kerak.

```powershell
python -m make_targets
python -m collect --handles-file data\targets_v2.txt
```

`data/targets_v2.txt` allaqachon bor bo'lsa, dastur uni o'zgartirmaydi va to'xtaydi.
Sababi: odamlar yuklab bo'lingach ro'yxat qayta tuzilsa, ular "allaqachon yuklangan" deb tushib qoladi
va ro'yxat butunlay boshqacha chiqadi.

## Fayllar

| Fayl | Vazifasi |
|---|---|
| `__main__.py` | Hamma foydalanuvchilar ro'yxatini oladi, tanlanganlarni faylga yozadi |
| `select.py` | Kimlar tanlanishini hal qiladi |

## Natija

- `data/targets_v2.txt` — tanlangan odamlar, har qatorda bitta handle
- `data/rated_list_v2.json` — hamma foydalanuvchilar: maksimal reytingi va ro'yxatdan o'tgan vaqti bilan
