my_list = [1,2,3,4,4,4]
print(my_list)
#append method
my_list.append(5)
print(my_list)
#method  extend
my_list.extend([6,7,8])
print(my_list)
#remove method
my_list.remove(8)
print(my_list)
#pop method
popped=my_list.pop(6)
print(my_list,"the popped number:", popped)
#clear method
zue=my_list.copy()

print(zue)
#count method
count=my_list.count(3)
print(count)
#sort
sorted=my_list.sort()
print(sorted)