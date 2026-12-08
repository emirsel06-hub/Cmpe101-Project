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
    


roster={}
for section in section_info:  #sectionı yazınca içindeki öğrencileri veriyo
    roster[section]=[]

enrolled={}
for student_id in student_info:     #öğrenciyi yazınca derslerini veriyo
    enrolled[student_id]=[]
    

def add(student_id,section):
    if student_id not in student_info:
        return "REJECT UNKNOWN_STUDENT"
    if section not in section_info:
        return "REJECT UNKNOWN_SECTİON"
    if section in enrolled[student_id]:
        return "REJECT ALREADY_ENROLLED"
    
    #1-2-3 ü yaptım ama doğru mu emin değilim sen kalanını yapınca kontrol ederiz


def drop(student_id,section):
    if student_id not in studen_info:
        return "REJECT UNKNOWN_STUDENT"
    if section not in section_info:
        return "REJECT UNKNOWN_SECTİON"
    if section not in enrolled[student_id]:
        return "REJECT NOT_ENROLLED"
    else:
        roster[section].remove(student_id)
        enrolled[student_id].remove(section)
        return "OK"
    
    #bu kod tamam diye düşünüyom drop kısmını yazdım ama bi bakarsın yine



    
