b1 = {"apple","mango","banana","apple","kiwi"}
b2 = {"apple","kiwi","banana","orange","banana"}
print("basket 1 :",b1)
print("basket 2 :",b2)

b1.add("strawberry")
print("Basket 1 adding new fruit",b1)

common_fruits = b1.intersection(b2)
print("Fruit in both basket are :",common_fruits)

import array as arr
fruit_count = arr.array('i',[3,5,2,4])
print("Fruit count arrays:",fruit_count)

fruit_count.insert(0,1)
fruit_count.append(6)
print("Fruit counts when adding items",fruit_count)

count_of_4 = fruit_count.count(4)
print("Number of times 4 appears",count_of_4)

fruit_count.reverse()
print("Reversded fruit count array",fruit_count)

