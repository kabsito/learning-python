visited_coutries = ["Alaska", "Guam", "France"]
times = [1,3,2]
a = zip(visited_coutries, times)
print (list(a))

y = [1,2,3]
x = ["a", "b", "c"]
w = zip(y,x)

for number, text in w:
    print("Number", number, "Text", text)
    
    
g = [1,2,3,4]#If the list is longer it will finish when the ahortest finishes
h = ["One", "Two"]
i = zip(g,h)
for n,t in i:
    print("Number",n, "Text", t)
    
z = [1,2,3,4,5,6]
zz = zip(z)
print (list(zz))

n = [(1,"One"), (2,"Two"), (3,"Three")]
m, o = zip(*n)#Unpacking

print(m)
print(o)