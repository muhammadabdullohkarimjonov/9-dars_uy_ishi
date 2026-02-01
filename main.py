
# 1. Sonlar ro‘yxati berilgan.
# `map()` va `lambda` yordamida har bir sonni 3 ga ko‘paytiring.
numbers = [1, 2, 3, 4, 5]
summa = map(lambda son: son * 3, numbers)
print(list(summa))

# 2. Sonlar ro‘yxatidan `map()` orqali
# har bir sonning kvadratini hisoblang
numbers = [1, 2, 3, 4, 5]
kvadrati = map(lambda num: num ** 2, numbers)
print(list(kvadrati))

# 3. Berilgan satrlar ro‘yxatida
# `map()` yordamida har bir satrni katta harflarga o‘tkazing.
texts = ["hello", "world", "salom", "dunyo"]
katta_harflar = map(str.upper, texts)
print(list(katta_harflar))

# 4. Ismlar ro‘yxatidan `map()` orqali
# har bir ismning uzunligini hisoblang.
names = ["Toxir", "Sobir", "Bakir"]
len_names = map(len, names)
print(list(len_names))

# 5. Sonlar ro‘yxatida `map()` yordamida
# manfiy sonlarni musbatga aylantiring (`abs` ishlatilmasin).
numbers = [-11, -22, -33, -44, -55]
manfiy_to_musbat = map(lambda num: -num if num < 0 else num, numbers)
print(list(manfiy_to_musbat))

# 6. Narxlar ro‘yxati berilgan.
# `map()` orqali har bir narxga 15% qo‘shilgan holatini hisoblang.
def narxlar(narx: int):
    return narx + (narx // 100 * 15)
summa = [1500, 2000, 2500, 3000]
res = map(narxlar, summa)
print(list(res))

# 7. Sonlar ro‘yxatida `map()` yordamida
# juft sonlarni 0 ga, toq sonlarni esa o‘z holicha qoldiring.
numbers = [1, -3, 2, -4, 6, -5]
def juft_to_0(nums: int):
    if nums % 2 == 0:
        return 0
    else:
        return nums
result = map(juft_to_0, numbers)
print(list(result))

# 8. Satrlar ro‘yxatida `map()` orqali
# har bir satr oxiriga `!` belgisi qo‘shing.
texts = ["hello", "world", "salom", "dunyo"]
def add(text):
    return text + "!"
res = map(add, texts)
print(list(res))

## 🔹 `filter()` + `lambda` (9–15)
# 9. Sonlar ro‘yxatidan `filter()` yordamida
# faqat juft sonlarni ajrating.
numbers = [1, 3, 2, 4, 6, 5]
juft_sonlar = filter(lambda num: num % 2 == 0, numbers)
print(list(juft_sonlar))

# 10. Sonlar ro‘yxatidan
# 0 dan katta bo‘lgan sonlarni `filter()` bilan oling.
numbers = [1, -3, 2, -4, 6, -5]
new_numbers = filter(lambda num: num > 0, numbers)
print(list(new_numbers))

# 11. Satrlar ro‘yxatidan
# uzunligi 5 ta belgidan katta bo‘lgan so‘zlarni ajrating.
texts = ["hello world", "salom", "dunyo"]
new_text = filter(lambda text: len(text) > 5, texts)
print(list(new_text))

# 12. Sonlar ro‘yxatidan `filter()` yordamida
# 5 ga bo‘linadigan sonlarni tanlab oling.
numbers = [1, 5, 7, 8, 10, 12, 15]
new_nums = filter(lambda num: num % 5 == 0, numbers)
print(list(new_nums))

# 13. Ismlar ro‘yxatidan
# `A` harfi bilan boshlanadigan ismlarni ajrating.
names = ["Toxir", "Aziz", "Bakir", "Azim", "Anvar"]
A_names = filter(lambda name: name.startswith("A"), names)
print(list(A_names))

# 14. Sonlar ro‘yxatidan
# manfiy bo‘lmagan (0 va musbat) sonlarni `filter()` bilan oling.
numbers = [1, -3, 2, 0, -4, 6, -5]
new_numbers = filter(lambda nums: nums >= 0, numbers)
print(list(new_numbers))

# 15. Satrlar ro‘yxatidan
# ichida `python` so‘zi bor bo‘lgan satrlarni `filter()` orqali toping.
programming_leanguage = ["C", "C++", "Goo", "Python", "JavaScrip"]
new_text = filter(lambda text: text == "Python", programming_leanguage)
print(list(new_text))


