n=int(input("enter a number:"))
s1=[]
s2=[]
r=[]

for i in range(n):
    salt=list(map(int,input("enter salt number :")))
    s1.append(salt)
    pepper=list(map(int,input("enter pepper number :")))
    s2.append(pepper)
    r.append(sum(s1[i]+s2[i]))

print(s1)
print(s2)
print(r)
print(max(r))



