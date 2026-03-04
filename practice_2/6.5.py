word1 = input("Введите первое слово: ")
word2 = input("Введите второе слово: ")

common = ""

for s in range(len(word1)):
    for e in range(s + 1, len(word1) + 1):
        substring = word1[s:e]
        if substring in word2:
            if len(substring) > len(common):
                common = substring

print(f"Общая подстрока: '{common}'")