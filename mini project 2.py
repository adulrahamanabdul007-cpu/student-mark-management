std_marks = {}
std_marks["mark1"] = int(input("Enter mark1: "))
std_marks["mark2"] = int(input("Enter mark2: "))
std_marks["mark3"] = int(input("Enter mark3: "))
count=0
marks=0
largest=0
for i in std_marks.values():
    count+=1
    marks+=i
    if i>largest:
        largest = i

print("Average=",marks/count)
print("Highest mark",largest)
