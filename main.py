import sys


section_info = {}  ## "section" = [credits,quota,hours,prerequisites]
with open(sys.argv[1]) as f:  ## sys.argv[1] = catalog.txt
    for line in f:
        line = line.rstrip()
        line = line.rstrip("\n")
        section,credits,quota,hours,prerequisites = line.split(";")
        section_info[section] = [credits,quota,hours,prerequisites]
student_info = {}      ## "student_id" = [completed_courses, max_credits]  
with open(sys.argv[2]) as f:
    for line in f:
        line = line.rstrip()
        line = line.rstrip("\n")
        student_id,completed_courses, max_credits = line.split(";")
        student_info[student] = [completed_courses, max_credits]
    
    