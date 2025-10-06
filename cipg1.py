marks=int(input("Enter the marks:"))
if(marks>=90):
    {
        print("GRADE: A")
}
elif marks>=75:
    {
    print("GRADE: B")
}
elif marks>=40:
    {
    print("GRADE: C")
}
elif marks>=30:
    {
    print("GRADE: D")
}
else:
    {
    print("GRADE: FAIL")
}
m1=int(input("Enter the marks for subject 1:"))
m2=int(input("Enter the marks for subject 2:"))
m3=int(input("Enter the marks for subject 3:"))
m4=int(input("Enter the marks for subject 4:"))
m5=int(input("Enter the marks for subject 5:"))
avg=(m1+m2+m3+m4+m5)/5
print("The Average of all the subjects is ",{avg})