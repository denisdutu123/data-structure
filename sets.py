se = {1, 56, 99, 1, 56, 0, 3}
print(se)
# adding elements to sets
se.add(5)
print(se)
#adding multiple elements
se.update([78, 9, 66, 80])
print(se)
#removing items
se.pop()
print(se)
se.remove(3)
print(se)
se.discard(98)
print(se)
for i in se:
    print(i)
print(max(se))
print(min(se))
print(sum(se))
#set operations
se1 = {6, 89, 4, 87}
se2 = {6, 91, 45, 90}
print(se1|se2)
#intersection
print(se1 & se2)
#diffrence
print(se2 - se1)
#simetric
print(se1 ^ se2)



