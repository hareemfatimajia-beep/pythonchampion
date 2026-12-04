l = [1,2,4,7,3,6,0,9,8,10]
print("Original list",l)

count = 0

for i in l:
    count +=i

avg = count/len(l)

print("Sum is =",count)
print("Average is = ",avg)

l.sort()

print("Smallest element is",l[0])

print("largest element is",l[-1])