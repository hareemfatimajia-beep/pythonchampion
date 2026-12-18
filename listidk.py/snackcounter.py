snack_box1 = {"chips", "juice", "cookies", "ice cream", "apple"}
snack_box2 = {"cookies", "sandwich", "juice", "sandwich", "ice cream"}
print("Snack Box 1:", snack_box1)
print("Snack Box 2:", snack_box2)

snack_box1.add("pear")
print("Snack Box 1 after adding pear:", snack_box1)

common_snacks = snack_box1.intersection(snack_box2)
print("Snacks in both boxes:", common_snacks)

import array as arr
snack_counts = arr.array('i', [6, 4, 5, 3])
print("Snack counts array:", snack_counts)

snack_counts.insert(0, 2)
snack_counts.append(7)
print("Snack counts after adding items:", snack_counts)

count_of_5 = snack_counts.count(5)
print("Number of times 5 appears:", count_of_5)

snack_counts.reverse()
print("Reversed snack counts array:", snack_counts)

print("")
print("===== SCHOOL SNACK COUNTER =====")
print("Snack Box 1:", snack_box1)
print("Snack Box 2:", snack_box2)
print("Shared snacks:", common_snacks)
print("Snack counts:", snack_counts)
print("================================")
