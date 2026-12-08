import sys



section_info = {}  ## "section" = [[credits],[quota],[hours],[prerequisites]]
with open(sys.argv[1]) as f:  ## sys.argv[1] = catalog.txt
    for line in f:
        line = line.rstrip()
        line = line.rstrip("\n")
        section,credits,quota,hours,prerequisites = line.split(";")
        section_info[section] = [[credits],[quota],[hours],[prerequisites]]
student_info = {}      ## "student_id" = [[completed_courses], [max_credits]]  
with open(sys.argv[2]) as f:
    for line in f:
        line = line.rstrip()
        line = line.rstrip("\n")
        student_id,completed_courses, max_credits = line.split(";")
        student_info[student_id] = [[completed_courses], [max_credits]]
    


roster={}
for section in section_info:  #sectionı yazınca içindeki öğrencileri veriyo
    roster[section]=[]

enrolled={}
for student_id in student_info:     #öğrenciyi yazınca derslerini veriyo
    enrolled[student_id]=[]
    

def add(student_id,section):
    course, number = section.split(".")
    if student_id not in student_info:
        return "REJECT UNKNOWN_STUDENT"
    elif section not in section_info:
        return "REJECT UNKNOWN_SECTİON"
    elif section in enrolled[student_id]:
        return "REJECT ALREADY_ENROLLED"
    elif section not in enrolled[student_id]:
        for i in enrolled.keys():
            course1, number1 = enrolled[i].split(".")
            if course == course1:
                return "REJECT SAME_COURSE"
    elif course in student_info[student_id][0]:
        return "REJECT COMPLETED"
    elif section not in enrolled[student_id]:
        for x in section_info[section][-1]:
            if x not in student_info[student_id][0]:
                return "REJECT PREREQ"
    elif section not in enrolled[student_id]:
        for y in enrolled.keys():
             gun_saat = section_info[y][2].split(",")
             for z in gun_saat:
                 gun, saat = gun_saat.split(" ")

        
        
    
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


    
