import sys
from PyQt5.QtGui import QPixmap, QFont
from PyQt5.QtWidgets import QApplication, QDialog, QStackedWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtCore import *
import mysql.connector
from LoginInfo import LoginPage

class WelcomeScreen(QDialog):
    def __init__(self):
        super(WelcomeScreen, self).__init__()

        self.setFixedSize(1114, 867)
        #self.setWindowState(Qt.WindowMaximized)
        self.logininfo = LoginPage()

        self.label = QLabel(self)
        self.label.setGeometry(-6, -5, 1131, 881)
        self.label.setStyleSheet("background-image:url(D:\InternCraft\Assests\LoginFinal.jpg)")
        self.label.setText("")
        self.label.setPixmap(QPixmap("D:\InternCraft\Assests\LoginFinal.jpg"))
        self.label.setScaledContents(True)

        self.label_2 = QLabel(self)
        self.label_2.setGeometry(440, 20, 241, 71)
        self.label_2.setStyleSheet("font: italic 28pt \"Lucida Fax\"; font: 22pt \"Goudy Old Style\";")
        self.label_2.setText("Welcome Back !!")

        self.label_3 = QLabel(self)
        self.label_3.setGeometry(310, 220, 121, 31)
        self.label_3.setStyleSheet("font: 14pt \"Lucida Fax\";")
        self.label_3.setText("Username: ")

        self.label_4 = QLabel(self)
        self.label_4.setGeometry(310, 280, 121, 31)
        self.label_4.setStyleSheet("font: 14pt \"Lucida Fax\";")
        self.label_4.setText("Password:")

        self.username = QLineEdit(self)
        self.username.setGeometry(460, 220, 261, 31)
        self.username.setStyleSheet("font: 14pt \"MS Shell Dlg 2\";")

        self.password = QLineEdit(self)
        self.password.setGeometry(460, 280, 261, 31)
        self.password.setStyleSheet("font: 14pt \"MS Shell Dlg 2\";")
        self.password.setEchoMode(QLineEdit.Password)

        self.Login = QPushButton(self)
        self.Login.setGeometry(520, 380, 121, 51)
        self.Login.setStyleSheet("background-color:transparent; font: 14pt \"MS Shell Dlg 2\"; border-radius:20px; border-style:solid; border-color:black; border-width:2px;")
        self.Login.setText("Login")
        self.Login.clicked.connect(self.login)

        self.Signup = QPushButton(self)
        self.Signup.setGeometry(520, 540, 121, 51)
        self.Signup.setStyleSheet("background-color:transparent; border-radius:20px; border-style:solid; border-color:black; font: 14pt \"MS Shell Dlg 2\"; border-width:2px;")
        self.Signup.setText("Sign Up")
        self.Signup.clicked.connect(self.signup)

        self.label_5 = QLabel(self)
        self.label_5.setGeometry(520, 480, 141, 31)
        self.label_5.setText("Don't have an account?")

        self.label_6 = QLabel(self)
        self.label_6.setGeometry(560, 500, 61, 31)
        self.label_6.setText("Sign Up !!")

        self.error = QLabel(self)
        self.error.setGeometry(460, 330, 261, 20)
        self.error.setStyleSheet("font: 10pt \"MS Shell Dlg 2\"; color:rgb(255, 0, 0)")
        self.error.setText("")
        self.error.setAlignment(Qt.AlignCenter)

    def login(self):
        user = self.username.text()
        pwd = self.password.text()
        

        if len(user) == 0 or len(pwd) == 0:
            self.error.setText("Incorrect credentials")
        else:
            try:
                mydb = mysql.connector.connect(
                    host='localhost',
                    user='root',
                    passwd='Spw@1711',
                    port='3306',
                    database='test')
                cur = mydb.cursor()
                cur.execute('SELECT * from account_details where Username=%s and Password=%s', (user, pwd))

                if cur.fetchone():
                    self.error.setText("Successful")
                    # Redirect to PersonalDetails after successful login
                    self.logininfo.show()
                    
                else:
                    self.error.setText("Incorrect credentials or Pwd")
            except Exception as es:
                print("Error:", es)

    def signup(self):
        obj = SignUp()
        widget.addWidget(obj)
        widget.setCurrentIndex(widget.currentIndex() + 1)

class DashBoard(QDialog):
    def __init__(self):
        super(DashBoard, self).__init__()

        self.setFixedSize(1114, 867)

        self.label = QLabel(self)
        self.label.setGeometry(-6, -5, 1131, 881)
        self.label.setStyleSheet("background-image:url(D:\InternCraft\Assests\LoginFinal.jpg)")
        self.label.setText("")
        self.label.setPixmap(QPixmap("D:\InternCraft\Assests\LoginFinal.jpg"))
        self.label.setScaledContents(True)

        self.label_2 = QLabel(self)
        self.label_2.setGeometry(500, 10, 141, 71)
        self.label_2.setStyleSheet("font: 75 24pt \"MS Shell Dlg 2\";")
        self.label_2.setText("Sign Up ")

        self.Exit = QPushButton(self)
        self.Exit.setGeometry(20, 20, 121, 51)
        self.Exit.setStyleSheet("background-color:transparent; font: 75 14pt \"MS Shell Dlg 2\"; border-radius:20px; border-style:solid; border-color:black; border-width:4px;")
        self.Exit.setText("Exit")
        self.Exit.clicked.connect(self.exit)

    def exit(self):
        obj = WelcomeScreen()
        widget.addWidget(obj)
        widget.setCurrentIndex(widget.currentIndex() + 1)

class SignUp(QDialog):
    def __init__(self):
        super(SignUp, self).__init__()
        self.setFixedSize(1114, 867)

        self.label = QLabel(self)
        self.label.setGeometry(-6, -5, 1131, 881)
        self.label.setStyleSheet("background-image:url(D:\InternCraft\Assests\LoginFinal.jpg)")
        self.label.setText("")
        self.label.setPixmap(QPixmap("D:\InternCraft\Assests\LoginFinal.jpg"))
        self.label.setScaledContents(True)

        self.label_2 = QLabel(self)
        self.label_2.setGeometry(500, 10, 141, 71)
        self.label_2.setStyleSheet("font: 75 24pt \"MS Shell Dlg 2\";")
        self.label_2.setText("Sign Up ")

        self.label_3 = QLabel(self)
        self.label_3.setGeometry(210, 220, 121, 31)
        self.label_3.setStyleSheet("font: 14pt \"Lucida Fax\";")
        self.label_3.setText("Name")

        self.label_4 = QLabel(self)
        self.label_4.setGeometry(210, 280, 121, 31)
        self.label_4.setStyleSheet("font: 14pt \"Lucida Fax\";")
        self.label_4.setText("Ph No:")

        self.name = QLineEdit(self)
        self.name.setGeometry(460, 220, 261, 31)
        self.name.setStyleSheet("font: 14pt \"MS Shell Dlg 2\";")

        self.phnum = QLineEdit(self)
        self.phnum.setGeometry(460, 280, 261, 31)
        self.phnum.setStyleSheet("font: 14pt \"MS Shell Dlg 2\";")

        self.label_5 = QLabel(self)
        self.label_5.setGeometry(210, 340, 121, 31)
        self.label_5.setStyleSheet("font: 14pt \"Lucida Fax\";")
        self.label_5.setText("Username:")

        self.label_6 = QLabel(self)
        self.label_6.setGeometry(210, 400, 121, 31)
        self.label_6.setStyleSheet("font: 14pt \"Lucida Fax\";")
        self.label_6.setText("Password:")

        self.label_7 = QLabel(self)
        self.label_7.setGeometry(210, 460, 161, 31)
        self.label_7.setStyleSheet("font: 14pt \"Lucida Fax\";")
        self.label_7.setText("Confirm Password:")

        self.username = QLineEdit(self)
        self.username.setGeometry(460, 340, 261, 31)
        self.username.setStyleSheet("font: 14pt \"MS Shell Dlg 2\";")

        self.password = QLineEdit(self)
        self.password.setGeometry(460, 400, 261, 31)
        self.password.setStyleSheet("font: 14pt \"MS Shell Dlg 2\";")
        self.password.setEchoMode(QLineEdit.Password)

        self.confirmPassword = QLineEdit(self)
        self.confirmPassword.setGeometry(460, 460, 261, 31)
        self.confirmPassword.setStyleSheet("font: 14pt \"MS Shell Dlg 2\";")
        self.confirmPassword.setEchoMode(QLineEdit.Password)

        self.Signup = QPushButton(self)
        self.Signup.setGeometry(520, 560, 121, 51)
        self.Signup.setStyleSheet("background-color:transparent; font: 14pt \"MS Shell Dlg 2\"; border-radius:20px; border-style:solid; border-color:black; border-width:2px;")
        self.Signup.setText("Sign Up")
        self.Signup.clicked.connect(self.signup)

        self.Signup_2 = QPushButton(self)
        self.Signup_2.setGeometry(520, 620, 121, 51)
        self.Signup_2.setStyleSheet("background-color:transparent; font: 14pt \"MS Shell Dlg 2\"; border-radius:20px; border-style:solid; border-color:black; border-width:2px;")
        self.Signup_2.setText("Go Back")
        self.Signup_2.clicked.connect(self.goback)

        self.error = QLabel(self)
        self.error.setGeometry(460, 510, 261, 20)
        self.error.setStyleSheet("font: 10pt \"MS Shell Dlg 2\"; color:rgb(255, 0, 0)")
        self.error.setText("")
        self.error.setAlignment(Qt.AlignCenter)

    def signup(self):
        name = self.name.text()
        Phnum = self.phnum.text()
        pwd = self.password.text()
        user = self.username.text()
        confirmpwd = self.confirmPassword.text()

        if not (name and Phnum and pwd and user and confirmpwd):
            self.error.setText("Please fill all Credentials")
        elif pwd != confirmpwd:
            self.error.setText("Passwords don't match")
        else:
            try:
                with mysql.connector.connect(
                        host='localhost',
                        user='root',
                        passwd='Spw@1711',
                        port='3306',
                        database='test') as mydb:

                    cur = mydb.cursor()

                    # Check if the username already exists
                    cur.execute('SELECT * FROM test.account_details WHERE Username = %s', (user,))
                    if cur.fetchone():
                        self.error.setText("Username already exists")
                        return

                    id_query = "SELECT max(id) FROM test.account_details"
                    cur.execute(id_query)
                    result = cur.fetchone()
                    id = int(result[0]) + 1 if result and result[0] else 1

                    sql = "INSERT INTO test.account_details(id, Name, PhNum, Username, Password) VALUES(%s, %s, %s, %s, %s)"
                    cur.execute(sql, (id, name, Phnum, user, pwd))
                    mydb.commit()

                    self.error.setText("Sign Up Successful")
                    self.error.setStyleSheet("color:green")
                    self.error.setFont(QFont('MS Shell Dlg 2', 14))

            except Exception as es:
                print("Error:", es)
                self.error.setText("Error during sign up")

    def goback(self):
        obj = WelcomeScreen()
        widget.addWidget(obj)
        widget.setCurrentIndex(widget.currentIndex() + 1)

# MAIN CODE
if __name__ == "__main__":
    app = QApplication(sys.argv)
    welcome = WelcomeScreen()
    widget = QStackedWidget()
    widget.addWidget(welcome)
    widget.setFixedHeight(875)
    widget.setFixedWidth(1125)
    widget.show()
    
    try:
        sys.exit(app.exec())
    except:
        print("exiting")
