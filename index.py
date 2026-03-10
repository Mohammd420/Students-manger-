import sqlite3

class Students:
    def __init__(self):
        self.name = ''
        self.class_name = ''
        self.uid = 1

    def student_setup(self):
        std_name = input('Student Name: ')
        std_class = input('Student Class: ')
        self.name = std_name
        self.class_name = std_class

class Database:
    def __init__(self):
        self.db = sqlite3.connect('std_mg.db')
        self.cr = self.db.cursor()
        self.commit = self.db.commit()

    def connect (self):
        try:
            #fields and columns
            self.db.execute(
                'CREATE TABLE if not exists `students` (name text, class text, uid integer)')
        except sqlite3.Error as er:
            print('Connection Error!',er)

    def insert (self,name,class_std,uid): 
        try :
            self.cr.execute(
                    f'insert into `students`values("{name}", "{class_std}","{uid}")')
            self.db.commit()
        except sqlite3.Error as er:
            print('insert error !',er)

    def delete(self,deleted_name,uid):
        try :
            deleted_name = input('Write Student Name:')
            self.cr.execute(f'delete from students where name = "{deleted_name}" and uid = {uid}')
            self.db.commit()
        except sqlite3.Error as er:
            print('delete error !',er)

    def show_data(self,uid):
        try :
            self.cr.execute(f'select * from students where uid = {uid}')
            data = self.cr.fetchall()

            if data:
                for i in data:
                    print('-'*20)
                    print(f'Student name: {i[0]}')
                    print(f'Student class: {i[1]}')
                    print(f'Student uid: {i[2]}')
                    print('-'*20)
            else:
                print('No Data')
            self.db.commit()
        except sqlite3.Error as er :
            print('insert error !',er)

class Main:
    def __init__(self):
        self.database = Database()
        self.students = Students()

    def run(self):
        self.database.connect()
        while True:
            print('1- Add')
            print('2- Show')
            print('3- delete')
            print('4- exit')

            choice = input('Choice:')
            if choice == '1':
                self.students.student_setup()
                self.database.insert(self.students.name,self.students.class_name,self.students.uid)
            elif choice == '2':
                self.database.show_data(self.students.uid)
            elif choice == '3':
                self.database.delete(self.students.name,self.students.uid)
            else:
                self.database.db.close()
                print('Database was close!')
                break

main = Main()
main.run()
