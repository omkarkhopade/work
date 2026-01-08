import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QFormLayout, QComboBox, QMessageBox
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt
from Skills import MyApp  

class LoginPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login Page")
        self.setWindowState(Qt.WindowMaximized)  # Set window state to maximized
        self.setWindowIcon(QIcon('icon.png'))
        self.setStyleSheet("background-color: #f0f0f0;")
        
        self.setup_ui()
        self.setWindowState(Qt.WindowMaximized)

    def setup_ui(self):
        
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        title_label = QLabel("Let's Get Started!")
        title_label.setFont(QFont("Arial", 56, weight=QFont.Bold))
        title_label.setStyleSheet("color:grey;")
        layout.addWidget(title_label)

        form_layout = QFormLayout()

        self.first_name_input = QLineEdit()
        self.first_name_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>First Name:</font>", self.first_name_input)

        self.last_name_input = QLineEdit()
        self.last_name_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>Last Name (optional):</font>", self.last_name_input)

        self.email_input = QLineEdit()
        self.email_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>Email:</font>", self.email_input)

        self.contact_input = QLineEdit()
        self.contact_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>Contact Number:</font>", self.contact_input)

        self.city_input = QLineEdit()
        self.city_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>Current City:</font>", self.city_input)

        self.gender_combobox = QComboBox()
        self.gender_combobox.addItems(["Select Gender", "Male", "Female", "Other"])
        self.gender_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>Gender:</font>", self.gender_combobox)

        self.course_combobox = QComboBox()
        self.course_combobox.addItems(["Select Qualification", "Diploma", "Undergraduate", "Postgraduate"])
        self.course_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>Select Qualification:</font>", self.course_combobox)

        self.find_more_courses_button = QPushButton("Find More Options")
        self.find_more_courses_button.clicked.connect(self.find_more_courses)
        self.find_more_courses_button.setStyleSheet("background-color: #007bff; color: white; border: black; padding: 9px 13px; border-radius: 15px;")
        form_layout.addRow("", self.find_more_courses_button)

        self.college_name_input = QLineEdit()
        self.college_name_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>College Name:</font>", self.college_name_input)

        self.stream_input = QLineEdit()
        self.stream_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>Stream (optional):</font>", self.stream_input)

        self.start_year_input = QLineEdit()
        self.start_year_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>Start Year:</font>", self.start_year_input)

        self.end_year_input = QLineEdit()
        self.end_year_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue',font size ='5'>End Year:</font>", self.end_year_input)

        layout.addLayout(form_layout)

        login_button = QPushButton("Login")
        login_button.clicked.connect(self.login)
        login_button.setStyleSheet("background-color: #28a745; color: white; border: none; padding: 20px 40px; border-radius: 10px;")
        layout.addWidget(login_button)

        layout.addStretch()

        self.setLayout(layout)
    

    def find_more_courses(self):
        QMessageBox.information(self, "Find More Options", "More options can be found on our website.")

    def login(self):
        first_name = self.first_name_input.text()
        last_name = self.last_name_input.text()
        email = self.email_input.text()
        contact = self.contact_input.text()
        city = self.city_input.text()
        gender = self.gender_combobox.currentText()
        course = self.course_combobox.currentText()
        college_name = self.college_name_input.text()
        stream = self.stream_input.text()
        start_year = self.start_year_input.text()
        end_year = self.end_year_input.text()

        try:
            # Check if required fields are empty
            if not first_name or not email or not contact or not city or gender == "Select Gender" or course == "Select Course" or not college_name or not start_year or not end_year:
                raise ValueError("Please fill in all required fields.")

            # Check if email is valid
            if "@" not in email:
                raise ValueError("Invalid email format")

            # Check if contact number contains only digits
            if not contact.isdigit():
                raise ValueError("Contact number should contain only digits")

            # If all checks pass, display login successful message
            QMessageBox.information(self, "Login", "Login Successful!")
            self.hide()
            self.showSkills()

        except ValueError as e:
            QMessageBox.warning(self, "Login", str(e))

    def showSkills(self):
        self.skills_page = MyApp()
        self.skills_page.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    login_page = LoginPage()
    login_page.showMaximized()
    sys.exit(app.exec_())
