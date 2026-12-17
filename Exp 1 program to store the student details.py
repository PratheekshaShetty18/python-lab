arr=[]
def std(arr):
    n=int(input("enter the number of students"))
    for i in range (n):
        name=input("enter the name")
        m1=int(input("enter the sub 1 marks"))
        m2=int(input("enter the sub2 marks"))
        m3=int(input("eter the sub 3 mark"))
        total=m1+m2+m3
        avg=total/3
        usn=input("enter the usn of the student")
        arr.inseret(i,[name,usn,m1,m2,m3,total,avg])
    print(arr)
std(arr)