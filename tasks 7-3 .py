text = "mang kasir aplikasi sederhana"

word_count = 0
char_count = 0

if text != "":
    word_count = 1

for char in text:
    if char == " ":
        word_count += 1
    else:
        char_count += 1

print("Words:", word_count)
print("Characters:", char_count)