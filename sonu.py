name = input("Enter Student Name: ")
english = int(input("Enter marks in English: "))
hindi = int(input("Enter marks in Hindi: "))
maths = int(input("Enter marks in Maths: "))
science = int(input("Enter marks in Science: "))
sst = int(input("Enter marks in SST: "))
total = english + hindi + maths + science + sst
percentage = total / 5
if english < 33 or hindi < 33 or maths < 33 or science < 33 or sst < 33:
    result = "FAIL"
    division = "No Division"
    rank = "No Rank"
else:
    result = "PASS"

    
    if percentage >= 60:
        division = "First Division"
    elif percentage >= 45:
        division = "Second Division"
    else:
        division = "Third Division"

    
    if percentage >= 90:
        rank = "1st Rank"
    elif percentage >= 75:
        rank = "2nd Rank"
    elif percentage >= 60:
        rank = "3rd Rank"
    else:
        rank = "No Rank"
print("\n STUDENT RESULT ")
print("Student Name :", name)
print("English      :", english)
print("Hindi        :", hindi)
print("Maths        :", maths)
print("Science      :", science)
print("SST          :", sst)
print("------------------------------------")
print("Total Marks  :", total, "/ 500")
print("Percentage   :", round(percentage, 2), "%")
print("Result       :", result)
print("Division     :", division)
print("Rank         :", rank)