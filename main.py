import sys



section_info = {}  ## "section" = [[credits],[quota],[hours],[prerequisites]]
with open(sys.argv[1]) as f:  ## sys.argv[1] = catalog.txt
    for line in f:
        line = line.rstrip()
        section,credits,quota,hours,prerequisites = line.split(";")
        hours_list = []
        for h in hours.split(","):
            hours_list.append(h.strip())
        pre_list = []
        for p in prerequisites.split(","):
            pre_list.append(p.strip())        
        section_info[section] = [int(credits),int(quota),hours_list,pre_list]
student_info = {}      ## "student_id" = [[completed_courses], [max_credits]]  
with open(sys.argv[2]) as f:
    for line in f:
        line = line.rstrip()
        student_id,completed_courses, max_credits = line.split(";")
        completed_list = []
        for c in completed_courses.split(","):
            completed_list.append(c.strip())
            
        student_info[student_id] = [completed_list, int(max_credits)]
    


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
    saatler = section_info[section][2]
    if student_id not in student_info:
        return "REJECT UNKNOWN_STUDENT"
    if section not in section_info:
        return "REJECT UNKNOWN_SECTION"
    if section in enrolled[student_id]:
        return "REJECT ALREADY_ENROLLED"
    if section not in enrolled[student_id]:
        for i in enrolled.keys():
            course1, number1 = enrolled[i].split(".")
            if course == course1:
                return "REJECT SAME_COURSE"
    if course in student_info[student_id][0]:
        return "REJECT COMPLETED"
    if section not in enrolled[student_id]:
        for x in section_info[section][-1]:
            if x not in student_info[student_id][0]:
                return "REJECT PREREQ"
    if section not in enrolled[student_id]:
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
    if section not in enrolled[student_id]:
        credit = int(section_info[section][0])
        totalcredit = 0
        for j in enrolled[student_id]:
            k = int(section_info[j][0])
            totalcredit += k
        if totalcredit + credit > student_info[student_id][-1]:
            return "REJECT CREDIT_LIMIT"
    if section not in enrolled[student_id]:
        if len(roster[section]) == int(section_info[section][1]):
            return "REJECT FULL"        
    else:
        roster[section].append(student_id)
        enrolled[student_id].append(section)
        saatler = section_info[section][2].split(",")
        for saat in saatler:
            schedule[student_id].append([saat, section])
        return "OK"        
    
    #1-2-3 ü yaptım ama doğru mu emin değilim sen kalanını yapınca kontrol ederiz
    ##ADD fonksiyonu bitti fakat kontrol lazım son maddeler biraz karmaşıktı ama çalışıyor gibi,
    


def drop(student_id,section):
    if student_id not in student_info:
        return "REJECT UNKNOWN_STUDENT"
    if section not in section_info:
        return "REJECT UNKNOWN_SECTION"
    if section not in enrolled[student_id]:
        return "REJECT NOT_ENROLLED"
    else:
        roster[section].remove(student_id)
        enrolled[student_id].remove(section)
        for lesson in schedule[student_id].copy():
            if lesson[1] == section:
                schedule[student_id].remove(lesson)
            
        return "OK"

dayorder={"Mon":0,"Tue":1,"Wed":2,"Thu":3,"Fri":4}
def daykey(lesson):
    day,times=lesson[0].split(" ")
    return (dayorder[day],times)


def student_schedule(student_id):
    if student_id not in student_info:
        return "REJECT UNKNOWN_STUDENT"
    totalcredit=0
    for section in enrolled[student_id]:
        totalcredit=totalcredit+section_info[section][0]
    yazi=[f"{len(enrolled[student_id])} sections, {totalcredit} credits"]
    for lesson in sorted(schedule[student_id],key=daykey):
        yazi.append("  " + lesson[0] + " " + lesson[1])
    return "\n".join(yazi)

def lesson_roster(section):
    if section not in section_info:
        return "REJECT UNKNOWN_SECTION"
    yazi=[f"{len(roster[section])}/{section_info[section][1]} enrolled"]
    for student_id in roster[section]:
        yazi.append("  " + student_id)
    return "\n".join(yazi)

with open(sys.argv[3]) as f:
    for satir in f:
        girdi=satir.split()
        istek=girdi[0]
        if istek=="ADD":
            print(add(girdi[1],girdi[2]))
        elif istek=="DROP":
            print(drop(girdi[1],girdi[2]))
        elif istek=="SCHEDULE":
            print(student_schedule(girdi[1]))
        elif istek=="ROSTER":
            print(lesson_roster(girdi[1]))


        
    
    #bu kod tamam diye düşünüyom drop kısmını yazdım ama bi bakarsın yine
    ## DROP a scheduledan çıkarma işini eklememiz lazım hallolur bu -yaptim


    
