a=int(input("ENter your first sub mark :"))
b=int(input("ENter your second sub mark :"))
c=int(input("ENter your third sub mark :"))
d=int(input("ENter your fourth sub mark :"))
e=int(input("ENter your  fifth sub mark :"))
total=a+b+c+d+e
per=(total/500)*100

if(per>90):
    print(" A Grade",per)
elif(per>80):
    print(" B Grade ",per)
elif(per>70):
    print("C Grade ",per)
else:
    print("D Grade ",per)
                              
