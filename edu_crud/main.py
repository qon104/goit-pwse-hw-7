import argparse
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Group, Teacher, Student, Subject, Grade

engine = create_engine('sqlite:///database.db')
Session = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

def create_obj(session, model, name):
    obj = model(name=name)
    session.add(obj)
    session.commit()
    print(f"{model.__name__} created: {obj.id} {obj.name if hasattr(obj,'name') else obj.fullname}")

def list_obj(session, model):
    for item in session.query(model).all():
        print(item.__dict__)

def update_obj(session, model, id_, name):
    obj = session.query(model).get(id_)
    if not obj:
        print("Not found"); return
    if hasattr(obj, 'name'):
        obj.name = name
    elif hasattr(obj, 'fullname'):
        obj.fullname = name
    session.commit()
    print("Updated.")

def remove_obj(session, model, id_):
    obj = session.query(model).get(id_)
    if obj:
        session.delete(obj)
        session.commit()
        print("Removed.")
    else:
        print("Not found.")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-a","--action", choices=["create","list","update","remove"], required=True)
    parser.add_argument("-m","--model", choices=["Group","Teacher","Student","Subject"], required=True)
    parser.add_argument("-n","--name")
    parser.add_argument("--id", type=int)
    args = parser.parse_args()

    session = Session()
    models = {"Group":Group,"Teacher":Teacher,"Student":Student,"Subject":Subject}
    model = models[args.model]

    if args.action == "create":
        create_obj(session, model, args.name)
    elif args.action == "list":
        list_obj(session, model)
    elif args.action == "update":
        update_obj(session, model, args.id, args.name)
    elif args.action == "remove":
        remove_obj(session, model, args.id)

if __name__ == "__main__":
    main()
