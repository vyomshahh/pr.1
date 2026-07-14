marks=[50,34,80,95,100,25,67,89,69,34,21,67,45,90,76,76,56,45,34,56]
print("========Welcome To Functional Treat Program========")
print("Total number of students are:",len(marks))
print("=================================")
print("Maximum marks of student are:",max(marks))
print("=================================")
print("Minimum marks of student are:",min(marks))
print("=================================")
print("Average marks of students are:",sum(marks)/20)
print("=================================")
count=0
for i in range(20):
    if marks[i]>=40:
        count+=1
print ("Total students passed:",count)
print("=================================")
count1=0
for i in range(20):
    if marks[i]<=40:
        count1+=1
print("Total Students failed:",count1)
print("=================================")
count2=0
for i in range(20):
    if marks[i]==100:
        count2+=1
print("Total students who scored 100 marks:",count2)
print("=================================")
print("Pass percentage is:",(count/20)*100,"%")
print("=================================")
print("Ascending order of marks are:",sorted(marks))
print("=================================")
print("Decending order of marks are:",sorted(marks,reverse=True))
print("=================================")
mark=sorted(marks)
print("Second Highest Marks are:",mark[-2])
print("=================================")
print("Second Lowest Marks are:",mark[1])
print("=================================")
alla=all(m>=40 for m in marks)
failall=any(m<40 for m in marks)
print("Did all students passed?",alla)
print("=================================")
print("Did any student fail?",failall) 
print("=================================")
inp=int(input("Enter marks you want to check:"))
if inp in marks:
    print("Yes the marks exists")
else:
    print("Marks doesn't exists") 
print("=================================")
     
counta=0
countb=0
countc=0
countd=0
counte=0
countf=0
for i in range(20):
    if marks[i]>=90:
        counta+=1
    elif 90>marks[i]>=80:
        countb+=1
    elif 80>marks[i]>=70:
        countc+=1
    elif 70>marks[i]>=60:
        countd+=1
    elif 60>marks[i]>=40:
        counte+=1
    else:
        countf+=1
print("Total students who scored grade A:",counta)
print("=================================")
print("Total students who scored grade B:",countb)
print("=================================")
print("Total students who scored grade C:",countc)
print("=================================")

print("Total students who scored grade D:",countd)
print("=================================")

print("Total students who scored grade E:",counte)
print("=================================")

print("Total students who scored grade F:",countf)
print("=================================")

