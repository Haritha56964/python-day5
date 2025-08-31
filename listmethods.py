"""
list is a collection/group of items/values/elements
they can be enclosed within the square brackets[]seperated by (,)
list methods: append/extend/count/mutability/index/remove/pop/insert
syntax: listname.methodname()
"""
#append: this method is used to add the elements at the end
list1=["edinburgh","scotland","london"]
print(list1)
list1.append("brihingam")
print(list1)
#extend:this method is used to added the elements at the end but
# as a sublist
list1.extend(["paris","malta"])
print(list1)
#count: this method counts the number of repeated elements in a list
flowers=["rose","mary","rose","jasmine","hibiscus"]
flowers.count(("rose"))
print(flowers)
#mutability: changing the elements
mylist4=["hello","ece",123,34,56,56+78j]
print(mylist4)
mylist4[2]="agri"
print(mylist4)
#pop: removes the elements using index
mylist5=[12,34,565.78.9,34+56j,"hello"]
print(mylist5)
mylist5.pop(2)
print(mylist5)
#remove: removes the element directly
#that are present in a list
mylist5.remove(34)
print(mylist5)
#count: it counts the number of occurance
#of a item in a list
mylist6=[22,33,33,22,55,22,44,67,56,22]
print(mylist6.count(22))
"NOTE:it will take atmost  only one argument"
#insert: it just inserts the element into the list
#using the index
mylist7=[22,33,44,77,88]
print(mylist7)
mylist7.insert(1,"hello")
print(mylist7)
"NOTE:in insert method no element is removed"
"they just replaces the position"
#index: this method tells the position of the element
#it tells the first occurance when an element
mylist8=[22,44,55,55,44,66,67,89]
print(mylist8.index(44)) #1
print(mylist8.index(55)) #2
#reverse: it just reverse the elements
mylist8.reverse()
print(mylist8)
#copy: it just copy the elements in a list
#one list to another
mylist9=[22,33,44,55,66,77]
print(mylist9)
mylist10=mylist9.copy()
print(mylist10)
#clear: it clears the elements in a list
print(Mylist10.clear())
print(mylist10)
#sort: it just arranges the elements in a sorting way
mylist11=[22,11,77,9,89,0]
mylist11.sort()
print(mylist11)
mylist12=["m","a","k","b","c","s","k","j"]
mylist12.sort()
print(mylist12)
mylist13=[12,123,"hlo"]
mylist13.sort()
print(mylist13)
#in built functions
mylist12=[23,34,56,89]
print(len(mylist12))
print(max(mylist12))
print(min(mylist12))
print(sum(mylist12))