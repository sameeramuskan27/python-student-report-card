student_name="shahrukh khan"
roll_no=51
maths_marks=94.5
science_marks=89.0
english_marks=95.5
total_marks=maths_marks+science_marks+english_marks
student_attendence=True
print("=" * 32)
print("STUDENT REPORT CARD")
print("=" * 32)
print("Name of the student:",student_name)
print("Roll number        :",roll_no)
print("Student present today:",student_attendence)
print("-" * 32)
print("Subject marks")
print("maths          :",maths_marks)
print("science        :",science_marks)
print("english        :",english_marks)
print("-" * 32)
print("Total marks out of 300    :",total_marks)
print("Total percentage          :",int(total_marks/300*100), "%")
print("Percentage above 75       :",total_marks/300*100>75)
print("Average marks             :",total_marks/3)
print("Difference between highest and lowest marks:",english_marks-science_marks)
