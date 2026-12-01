stundentname = input("enter student name : ")
stundentclass = input("enter student class : ")
stundentrollnamber = int(input("enter stundent roll namber : "))

englishmarks = int(input("enter english marks : "))
gujaratimarks = int(input("enter gujarati marks : "))
mathematicsmarks = int(input("enter mathematics marks : "))
sciencemarks = int(input("enter science marks : "))
hindimarks = int(input("enter hindi marks : "))

totalmarks = englishmarks + gujaratimarks + mathematicsmarks + sciencemarks + hindimarks

print("\n____school result____")
print("\nstundent name : ",stundentname)
print("student class : ",stundentclass)
print("student roll namber : ",stundentrollnamber)

print("\nenglish marks : ",englishmarks)
print("gujarati marks : ",gujaratimarks)
print("mathematics marks : ",mathematicsmarks)
print("science marks : ",sciencemarks)
print("hindi marks : ",hindimarks)

print("\ntotal marks 500/",totalmarks)

ispass = englishmarks >= 33 and gujaratimarks >= 33 and mathematicsmarks >= 33 and sciencemarks >= 33 and hindimarks >=33 
    
if(ispass):
    print("\nresult : congratulation you are pass")  
else:
    print("\nresult :  sorry you are fali")

percentage = totalmarks/5

print("\npercentage : ",percentage)

if(ispass):
    if(percentage >= 80 ):
        grade = "A+"
        print("\nyour grade is :",grade)
    elif(percentage >= 70 ):
        grade = "A"
        print("\nyour grade is : ",grade)
    elif(percentage >= 60 ):
        grade = "B"
        print("\nyour grade is : ",grade)
    elif(percentage >= 50 ):
        grade = "C"
        print("\nyour grade is : ",grade)
    elif(percentage >= 40 ):
        grade = "D"
        print("\nyour grade is : ",grade) 
else:
        print("\n no grade ")  

if(grade =="A+"):
    print("\nyour gift is scholl beg ")
elif(grade == "A"):
    print("\nyour gift is boll pen ")
elif(grade == "B"):
    print("\nyour gift is pencil box ")
elif(grade == "C"):
    print("\nyour gift is note book")
elif(grade == "D"):
    print("\nyour gift is compass box \n ")