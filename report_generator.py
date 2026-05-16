name =str(input("enter student name: "))
backend=int(input("enter backend marks: "))
frontend=int(input("enter frontend marks: "))
design=int(input("enter design marks:"))

def average(backend,frontend,design):
    taverage=(backend+frontend+design)/3
    return taverage 
def grade(avg):
    if(avg >= 80 ):
        return 'A'
    elif(avg >= 70 and avg < 80):
        return 'B'
    elif(avg >= 60 and avg < 70):
        return 'C'
    elif(avg >= 50  and avg < 60):
        return 'D'
    else:
        return 'E'      
              


def student_report(name,backend,frontend,design):
    avg_total=average(backend,frontend,design)
    grades=grade(avg_total)
    report = {
        'name':name,
        'Backend':backend,
        'Frontend':frontend,
        'Design':design,
        'average':avg_total,
        'grade':grades
    }
    return report
report=student_report(name,backend,frontend,design)
print(report)