son=int(input("3 xonali son kiriting:"))
birlar=son%10
onlar=(son//10)%10
yuzlar=son//100

yigindi=birlar+onlar+yuzlar
teskari=birlar*100+onlar*10+yuzlar

print("yig'indisi: ", yigindi)
print("teskarisi: ", teskari)