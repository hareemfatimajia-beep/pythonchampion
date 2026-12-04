def match_word(words):
    ctrl = 0
    list = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctrl +=1
            list.append(word)
    print("List of words with first and last character same",list)
    return ctrl
count = match_word(['aba','123','add','fire','high','rider'])
print("Numbers of word having first and last same character amount ",count)