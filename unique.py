words = "python is python good language"
values = words.split()
for word in values:
    if values.count(word)==1:
        print(word)
