import random
import json
import sqlite3

sql_connection = sqlite3.connect("student_data.db")
cursor = sql_connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    enrollment INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    phone INTEGER,
    password TEXT
)
""")

StudentInfo = {}
StudentLoginCredentials = {}
UserLoggedIn = False
CurrentLoginSession = None


def registerStudentInfo() -> None:
    print("Welcome to the registration portal!")

    enrollNoOfStudent = len(StudentInfo) + 1   
    nameOfStudent = input("Please enter your name: ")
    ageOfStudent = input("Please enter your age: ")
    contactOfStudent = input("Please enter your contact number: ")

    StudentInfo[enrollNoOfStudent] = {
                                      "Student Name" : nameOfStudent,
                                      "Student Age" : ageOfStudent,
                                      "Student enrollment Number" : enrollNoOfStudent,
                                      "Student Contact" : contactOfStudent
                                        }

    print(f"Your enrollment number is: {enrollNoOfStudent}")
    print("Now please create a password for accessing the portal:")

    studentPassword = input("Please create a password:")

    StudentLoginCredentials[enrollNoOfStudent] = {
                                                "Student Enrollment" : enrollNoOfStudent,
                                                "Student Password" : studentPassword
                                                }
    
    cursor.execute("INSERT INTO students (enrollment, name, age, phone, password) VALUES (?, ?, ?, ?, ?)", 
               (enrollNoOfStudent, nameOfStudent, ageOfStudent, contactOfStudent, studentPassword))
    sql_connection.commit()   


    print("Thank you for registering, your details have been submitted!")

    mainMenu()

def logUserIn() -> None:
    global UserLoggedIn
    global CurrentLoginSession

    print("Enter your enrollment number: ")
    userEnrollmentNo = int(input())

    if userEnrollmentNo in StudentLoginCredentials:
        print("Enter password: ")
        password = input()

        if password in StudentLoginCredentials[userEnrollmentNo]["Student Password"]:

            UserLoggedIn = True #noqa


            CurrentLoginSession = userEnrollmentNo
            print("You have been logged in! Returning you to the main menu!\n")

        else:
            print("Incorrect Password")

    else:
        print("Your enrollment number does not exist, please create a new user\n")

    mainMenu()

def startStudentQuiz() -> None:
    if UserLoggedIn is False:
        print("Please log in first!")

        mainMenu()
    
    else:
        points = 0
        print(f"Starting Student Quiz for Student: {CurrentLoginSession}")

        print("First section: DBMS")

        with open("quizDataDBMS.json", "r") as DBMSfile:
            data = json.load(DBMSfile)

            attemptedQuestions = []
            while len(attemptedQuestions) < 5:

                questionNo = random.randint(0, 4)

                if data[questionNo]["question"] in attemptedQuestions:
                    continue

                else:
                    attemptedQuestions.append(data[questionNo]["question"])

                print(f"Question {len(attemptedQuestions)}: {data[questionNo]["question"]}")
                answer = input("Answer: ")

                if answer == "":
                    print("Please type in an answer")
                    attemptedQuestions.pop()
                    continue

                elif answer not in ["a", "b", "c", "d"]:
                    print("Invalid option, please select a, b, c, d")
                    attemptedQuestions.pop()
                    continue

                elif answer == data[questionNo]["answer"]:
                    points += 1

                else:
                    continue
            
        print(f"DBMS quiz ended, no of correct answers: {points}")

        print("Second section: Python")

        with open("quizDataPY.json", "r") as DBMSfile:
            data = json.load(DBMSfile)

            attemptedQuestions = []
            while len(attemptedQuestions) < 5:

                questionNo = random.randint(0, 4)

                if data[questionNo]["question"] in attemptedQuestions:
                    continue

                else:
                    attemptedQuestions.append(data[questionNo]["question"])

                print(f"Question {len(attemptedQuestions)}: {data[questionNo]["question"]}")
                answer = input("Answer: ")

                if answer == "":
                    print("Please type an answer")
                    attemptedQuestions.pop()
                    continue

                elif answer not in ["a", "b", "c", "d"]:
                    print("Invalid option, please select a, b, c, d")
                    attemptedQuestions.pop()
                    continue

                elif answer == data[questionNo]["answer"]:
                    points += 1

                else:
                    continue
            
        print(f"Python quiz ended, no of correct answers: {points}")

        print("Second section: Python")

        with open("quizDataDSA.json", "r") as DBMSfile:
            data = json.load(DBMSfile)

            attemptedQuestions = []
            while len(attemptedQuestions) < 5:

                questionNo = random.randint(0, 4)

                if data[questionNo]["question"] in attemptedQuestions:
                    continue

                else:
                    attemptedQuestions.append(data[questionNo]["question"])

                print(f"Question {len(attemptedQuestions)}: {data[questionNo]["question"]}")
                answer = input("Answer: ")

                if answer == "":
                    print("Please type an answer")
                    attemptedQuestions.pop()
                    continue
                
                elif answer not in ["a", "b", "c", "d"]:
                    print("Invalid option, please select a, b, c, d")
                    attemptedQuestions.pop()
                    continue

                elif answer == data[questionNo]["answer"]:
                    points += 1

                else:
                    continue
            
        print(f"DSA quiz ended, no of correct answers: {points}")

        print("Going to main menu!")
        mainMenu()

def displayUserProfile() -> None:
    if UserLoggedIn is False:
        print("Please log in first!")

        mainMenu()

    else:
        print("Account details: ")
        print(StudentInfo[CurrentLoginSession])

        mainMenu()

def updateUserProfile() -> None:
    global UserLoggedIn
    global CurrentLoginSession

    if UserLoggedIn is False:
        print("Please log in first")

        mainMenu()

    else:
        print("Please enter your details to update them")
        updName = input("Please enter your name: ")
        updAge = input("Please enter your age: ")
        updContact = input("Please enter your contact number: ")

        StudentInfo[CurrentLoginSession] = {
                                      "Student Name" : updName,
                                      "Student Age" : updAge,
                                      "Student enrollment Number" : CurrentLoginSession,
                                      "Student Contact" : updContact
                                        }
        
        print("Your details have been updated!")
        mainMenu()

def logUserOut() -> None:
    global UserLoggedIn
    
    if UserLoggedIn is False:
        print("User is already logged out!")

    else:
        UserLoggedIn = False
        print("Logged out successfully!")

    mainMenu()

def mainMenu() -> None:
    print("Welcome to the portal, " \
    "enter a number and you will be directed to the respective service")

    inputFromUser = int(input('''
          1. Register Student
          2. Login
          3. Start quiz
          4. View Profile
          5. Update Profile
          6. Log out
          7. Return to main menu
          8. Exit portal
          '''))

    inputFromUser = inputFromUser - 1
    PortalMenus[inputFromUser]()


PortalMenus = [registerStudentInfo, logUserIn, startStudentQuiz, displayUserProfile, updateUserProfile, logUserOut, mainMenu, exit]


mainMenu()
