user=input("Username:")
pas=int(input("Password:"))
sl=input("Secret Letter:")
age=int(input("Age:"))
for ch in user:
    print(ch)
sl_found=False
for cha in user:
    if cha==sl:
        print("Match Found")
        sl_found=True
if sl_found:
    print("Secret Verified")
else:
    print("Secret Not Verified")
if pas%2==0:
    print("Strong Password")
if pas%2==1:
    print("Weak Password")
x=3
while x>0:
    print(x)
    x-=1
    if x==0:
        print("SECURITY CHECK COMPLETE")
for i in range(1,6):
    for j in range(i):
        print(j+1,end="")
    print()
if age>12 and age<20 and sl_found and pas%2==0:
    print("ACCESS GRANTED")
else:
    print("ACCESS DENIED")


