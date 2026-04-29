# Python Assignment On Student Grading System

print("STUDENT GRADING SYSTEM")


student_full_name = input("Enter student's full name: ")

exam = int(input("Enter exam score (0 - 25): "))
assessment = int(input("Enter assessment score (0 - 15): "))
fees_paid = int(input("Enter fees paid amount: "))

# Total Score
total_score= exam + assessment

# Checking Exam Status
if exam >= 25:
    student_exam_status = "PASSED"
else:
    student_exam_status = "FAILED"

# Checking ASSESSMENT STATUS
if assessment >= 15:
    student_assessment_status = "PASSED"
else:
    student_assessment_status = "FAILED"


# GRADING LOGIC


student_certificate = False
student_result = ""

# Requirement 1
if exam >= 25 and assessment >= 15:
    student_result = "PASSED"

# Requirement 2 (Condoned Cases)
elif total_score == 39 and (
    (exam == 25 and assessment == 14) or
    (exam == 24 and assessment == 15)
):
    student_result = "CONDONED"

# Requirement 6
elif exam < 25 and assessment < 15:
    student_result = "REPEATED"

# Requirement 4
else:
    student_result = "FAILED"
    
    

# CERTIFICATE CHECK
if (student_result == "PASSED" or student_result == "CONDONED") and fees_paid >= 100:
    student_certificate = True


# REPORT SECTION


print("\n STUDENT REPORT ")

print("Student Name:", student_full_name)
print("Exam Score:", exam)
print("Assessment Score:", assessment)
print("Total Score:", total_score)

print("\nComponent Performance")
print("Exam Component:", student_exam_status)
print("Assessment Component:", student_assessment_status)

print("\nFinal Result:", student_result)




# CERTIFICATE STATUS
if student_certificate:
    print("Certificate Status: CERTIFICATE ISSUED")
else:
    print("Certificate Status: NO CERTIFICATE")
    
    

# FEES STATUS
if fees_paid >= 100:
    print("Fees Status: FULLY PAID")
else:
    print("Fees Status: FEES NOT FULLY PAID")