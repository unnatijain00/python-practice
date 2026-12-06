marks_1 = int(input("Enter maths marks : "))
marks_2 = int(input("Enter physics marks : "))
marks_3 = int(input("Enter chemistry marks : "))
total = marks_1 + marks_2 + marks_3
print("total marks : ", total)
percent = float(total/300*100)
print("percentage : ", percent)
if(percent>=75):
    print("A Grade")
elif(percent>=55):
    print("B Grade")
elif(percent>=45):
    print("C Grade")
else:
    print("FAIL")
