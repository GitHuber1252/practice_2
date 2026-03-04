word1 = input("Введите первое слово: ")
word2 = input("Введите второе слово: ")

def f(word1, word2):
    if len(word2) != len(word1) + 1:
        return False
    
    for i in range(len(word2)):
        temp = word2[:i] + word2[i+1:]
        if temp == word1:
            return True
    
    return False

print(f(word1, word2))
    