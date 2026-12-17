import sys



section_info = {}  ## "section" = [[credits],[quota],[hours],[prerequisites]]
with open(sys.argv[1]) as f:  ## sys.argv[1] = catalog.txt
    for line in f:
        line = line.rstrip()
        line = line.rstrip("\n")
        section,credits,quota,hours,prerequisites = line.split(";")
        section_info[section] = [credits,quota,[hours],[prerequisites]]
student_info = {}      ## "student_id" = [[completed_courses], [max_credits]]  
with open(sys.argv[2]) as f:
    for line in f:
        line = line.rstrip()
        line = line.rstrip("\n")
        student_id,completed_courses, max_credits = line.split(";")
        student_info[student_id] = [[completed_courses], max_credits]
    


roster={}
for section in section_info:  #sectionı yazınca içindeki öğrencileri veriyo
    roster[section]=[]

enrolled={}
for student_id in student_info:     #öğrenciyi yazınca derslerini veriyo
    enrolled[student_id]=[]

schedule = {}#öğrenciyi yazınca [gün saat:dakika, dersin adı]
for student_id in student_info:
    schedule[student_id] = []
## schedule dictionarysini bi türlü sort edip schedule fonksiyonunu yazacağız o da hallolur.

def add(student_id,section):
    course, number = section.split(".")
    saatler = section_info[section][2].split(",")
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
        for ders in schedule[student_id]:
            hours = ders[:-1]
            for hour in hours:
                day1, number1 = hour.split(" ")
                s1, e1 = number1.split("-")
                a, b = s1.split(":")
                a = int(a)
                b = int(b)
                s1 = 60*a + b
                c,d = e1.split(":")
                c = int(c)
                d = int(d)
                e1 = 60*c + d
                for i in saatler:
                    day2, number2 = hour.split(" ")
                    s2, e2 = number2.split("-")
                    x, y = s2.split(":")
                    x = int(x)
                    y = int(y)
                    s2 = 60*x + y
                    z,t = e2.split(":")
                    z = int(z)
                    t = int(t)
                    e2 = 60*z+t
                    if day1 == day2:
                        if s1 < e2 and s2 < e1:
                            return "REJECT CONFLICT"
    elif section not in enrolled[student_id]:
        credit = int(section_info[section][0])
        totalcredit = 0
        for j in enrolled[student_id]:
            k = int(section_info[j][0])
            totalcredit += k
        if totalcredit + credit > student_info[student_id][-1]:
            return "REJECT CREDIT_LIMIT"
    elif section not in enrolled[student_id]:
        if len(roster[section]) == section_info[section][1]:
            return "REJECT FULL"        
    else:
        roster[section].append(student_id)
        enrolled[student_id].append(section)
        saatler = section_info[section][2].split(",")
        for saat in saatler:
            schedule[student_id].append(saat)
        schedule[student_id].append(section)
        return "OK"
        
             

        
        
    
    #1-2-3 ü yaptım ama doğru mu emin değilim sen kalanını yapınca kontrol ederiz
    ##ADD fonksiyonu bitti fakat kontrol lazım son maddeler biraz karmaşıktı ama çalışıyor gibi,
    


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
    ## DROP a scheduledan çıkarma işini eklememiz lazım hallolur bu


    
