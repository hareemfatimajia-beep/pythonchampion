test_dict = {"I":6, "love":8, "crocheting": 5, "everyday": 2}

print("The original dicionary :" + str(test_dict))

K = 2

res = 0
for i in test_dict:
    if test_dict[i] == K:
        res = res + 1

print("Frequency of key is :",  str(res))