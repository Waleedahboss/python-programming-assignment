# gpa_calculator.py - Client 05

def convert_score_to_points(score_val):
    # Standard academic layout conversion scale lookup
    if score_val >= 70:
        return 'A', 5
    elif score_val >= 60:
        return 'B', 4
    elif score_val >= 50:
        return 'C', 3
    elif score_val >= 45:
        return 'D', 2
    elif score_val >= 40:
        return 'E', 1
    else:
        return 'F', 0

def run_gpa_tool():
    print("::: RUNNING :::")
    print("Student GPA Calculator Ledger Panel")
    print("::: RUNNING :::")
    
    student_courses = []
    
    while True:
        name = input("Enter course name code (or type 'done' to calculate): ").strip()
        if name.lower() == 'done':
            break
            
        try:
            score = float(input(f"Enter numeric score mark for {name}: "))
            units = int(input(f"Enter credit units weight value for {name}: "))
            
            # Run calculation helper function
            grade_letter, grade_points = convert_score_to_points(score)
            
            # Store in simple dictionary structure row
            course_record = {
                'title': name,
                'mark': score,
                'letter': grade_letter,
                'credits': units,
                'points_value': grade_points
            }
            student_courses.append(course_record)
            
        except ValueError:
            print("Input error code. Make sure score is a decimal and unit is an integer.")
            
    if len(student_courses) == 0:
        print("No student records added to compile data frames.")
        return
        
    sum_credit_units = 0
    sum_grade_points = 0
    
    for item in student_courses:
        sum_credit_units = sum_credit_units + item['credits']
        # Grade points earned = Credit Units * Scale Points Value
        sum_grade_points = sum_grade_points + (item['credits'] * item['points_value'])
        
    final_cumulative_gpa = sum_grade_points / sum_credit_units
    
    print("\nRegistered Records Output List:")
    for item in student_courses:
        print(f"Course: {{item['title']}} | Score: {{item['mark']}} | Grade: {{item['letter']}} | Units: {{item['credits']}}")
    print("--------------------------------------------------")
    print(f"Total Credit Units Calculated: {sum_credit_units}")
    print(f"Final Student GPA Score: {final_cumulative_gpa:.2f}")

if __name__ == '__main__':
    run_gpa_tool()
