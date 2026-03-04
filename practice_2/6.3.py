t = input("Введите слова ")
res = ""
word = "" 

for i in t:
    if i != " ":
        word += i  
    else:
        res += word[::-1] + " "  
        word = ""  

res += word[::-1]

print(res)