from sqlalchemy import create_engine, func, desc
from sqlalchemy.orm import sessionmaker
from models import Student, Grade, Subject, Teacher, Group

engine = create_engine('sqlite:///database.db')
Session = sessionmaker(bind=engine)
session = Session()

def select_1():
    # 5 студентов с наибольшим средним баллом
    return (session.query(Student.fullname,
                          func.round(func.avg(Grade.grade), 2).label('avg'))
            .select_from(Grade)
            .join(Student)
            .group_by(Student.id)
            .order_by(desc('avg'))
            .limit(5)
            .all())

def select_2(subject_name):
    # студент с наивысшим средним баллом по предмету
    return (session.query(Student.fullname,
                          func.round(func.avg(Grade.grade), 2).label('avg'))
            .join(Grade).join(Subject)
            .filter(Subject.name == subject_name)
            .group_by(Student.id)
            .order_by(desc('avg')).first())

def select_3(subject_name):
    # средний балл по группам по предмету
    return (session.query(Group.name,
                          func.round(func.avg(Grade.grade), 2))
            .join(Student).join(Grade).join(Subject)
            .filter(Subject.name == subject_name)
            .group_by(Group.id).all())

def select_4():
    return session.query(func.round(func.avg(Grade.grade), 2)).scalar()

def select_5(teacher_name):
    return (session.query(Subject.name)
            .join(Teacher)
            .filter(Teacher.name == teacher_name).all())

def select_6(group_name):
    return (session.query(Student.fullname)
            .join(Group)
            .filter(Group.name == group_name).all())

def select_7(group_name, subject_name):
    return (session.query(Student.fullname, Grade.grade)
            .join(Group).join(Grade).join(Subject)
            .filter(Group.name == group_name, Subject.name == subject_name)
            .all())

def select_8(teacher_name):
    return (session.query(func.round(func.avg(Grade.grade), 2))
            .join(Subject).join(Teacher)
            .filter(Teacher.name == teacher_name)
            .scalar())

def select_9(student_name):
    return (session.query(Subject.name)
            .join(Grade).join(Student)
            .filter(Student.fullname == student_name).distinct().all())

def select_10(student_name, teacher_name):
    return (session.query(Subject.name)
            .join(Grade).join(Student).join(Teacher)
            .filter(Student.fullname == student_name,
                    Teacher.name == teacher_name).distinct().all())
