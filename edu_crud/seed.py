from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from faker import Faker
import random
from models import Base, Group, Teacher, Student, Subject, Grade

engine = create_engine('sqlite:///database.db')
Session = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

fake = Faker()
session = Session()

# группы
groups = [Group(name=n) for n in ["AD-101", "BD-202", "CD-303"]]
session.add_all(groups)

# преподаватели
teachers = [Teacher(name=fake.name()) for _ in range(4)]
session.add_all(teachers)

# предметы
subjects = [Subject(name=fake.word(), teacher=random.choice(teachers))
            for _ in range(6)]
session.add_all(subjects)

# студенты
students = [Student(fullname=fake.name(), group=random.choice(groups))
            for _ in range(40)]
session.add_all(students)
session.commit()

# оценки
for st in students:
    for sb in subjects:
        for _ in range(random.randint(5, 20)):
            g = Grade(grade=random.randint(1, 12),
                      student=st, subject=sb)
            session.add(g)

session.commit()
print("Seed completed.")
