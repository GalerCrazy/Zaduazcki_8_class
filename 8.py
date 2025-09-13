a = int(input())
f = False
for i in range(2,int(a**0.5)+1):
    if a%i==0:
        f = True
if f:
    print("Сложное")
else:
    print("Простое")