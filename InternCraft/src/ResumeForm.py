import sys
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *


from response import MainWindow

class ResumeForm(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle('Your Resume')
        self.setWindowState(Qt.WindowMaximized)

        # Creating an instance of the MainWindow class
        self.ThankYoupage = MainWindow()

        self.initUI()

    def initUI(self):
        layout = QVBoxLayout()
        #3498db


        self.setWindowState(Qt.WindowMaximized)
        # Set background color to white
        self.setStyleSheet("background-color: white;")

        # Title
        title_label = QLabel('Resume', self)
        title_label.setFont(QFont("Arial", 50, QFont.Bold))  # Setting font to bold
        title_label.setAlignment(Qt.AlignCenter)  # Aligning the title to the center
        title_label.setStyleSheet("color: white; background-color: #3498db ;")
        #title_label.setStyleSheet("color:grey;")
        layout.addWidget(title_label)

        # Applying gradient background
        gradient = QLinearGradient(0, 0, 0, self.height())
        gradient.setColorAt(0, QColor('#ffffff'))  # Start color
        gradient.setColorAt(1, QColor('#dcdcdc'))  # End color
        palette = QPalette()
        palette.setBrush(QPalette.Window, gradient)
        self.setPalette(palette)

        # Function to create shadow effect
        def add_shadow(widget):
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(10)
            shadow.setColor(QColor(0, 0, 0, 160))
            shadow.setOffset(5, 5)
            widget.setGraphicsEffect(shadow)

        # Name field
        self.name_label = QLabel('Name:', self)
        self.name_label.setFont(QFont("Arial", 12, QFont.Bold))
        self.name_input = QLineEdit(self)
        self.name_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        

        self.name_label.setStyleSheet("color: blue;")
        
        self.name_label.setFont(QFont("Arial", 12,QFont.Bold))
        add_shadow(self.name_input)

        # Email field
        self.email_label = QLabel('Email:', self)
        self.email_label.setFont(QFont("Arial", 12, QFont.Bold))
        
        self.email_input = QLineEdit(self)
        self.email_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        self.email_label.setStyleSheet("color: blue;")
        self.email_label.setFont(QFont("Arial", 12,QFont.Bold))
        add_shadow(self.email_input)

        # Phone field
        self.phone_label = QLabel('Phone:', self)
        self.phone_label.setFont(QFont("Arial", 12, QFont.Bold))
        
        self.phone_input = QLineEdit(self)
        self.phone_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        self.phone_label.setStyleSheet("color: blue;")
        self.phone_input.setFont(QFont("Arial", 10))
        add_shadow(self.phone_input)

        # Education field
        self.education_label = QLabel('Education:', self)
        self.education_label.setFont(QFont("Arial", 12, QFont.Bold))
        self.education_input = QTextEdit(self)
        self.education_label.setStyleSheet("color: blue;")
        self.education_input.setFont(QFont("Arial", 10))
        add_shadow(self.education_input)

        # Projects field
        self.projects_label = QLabel('Personal Projects:', self)
        self.projects_label.setFont(QFont("Arial", 12, QFont.Bold))
        self.projects_input = QTextEdit(self)
        self.projects_label.setStyleSheet("color: blue;")
        self.projects_input.setFont(QFont("Arial", 10))
        add_shadow(self.projects_input)

        # Skills field
        self.skills_label = QLabel('Skills:', self)
        self.skills_label.setFont(QFont("Arial", 12, QFont.Bold))
        self.skills_label.setStyleSheet("color: blue;")
        self.skills_list = QListWidget(self)
        self.skills_list.setFont(QFont("Arial", 10))
        self.skills_list.setSelectionMode(QListWidget.MultiSelection)
        self.skills_list.setStyleSheet("QListWidget::item:selected { background-color: #007bff; color: white; }")
        self.skills_list.addItem("Java")
        self.skills_list.addItem("Python")
        self.skills_list.addItem("SpringBoot")
        self.skills_list.addItem("Data Science")
        self.skills_list.addItem("C++")
        self.skills_list.addItem("JavaScript")
        self.skills_list.addItem("HTML/CSS")
        self.skills_list.addItem("React")
        self.skills_list.addItem("Angular")
        self.skills_list.addItem("Node.js")
        self.skills_list.addItem("SQL")
        self.skills_list.addItem("NoSQL")
        self.skills_list.addItem("Machine Learning")
        self.skills_list.addItem("Deep Learning")
        self.skills_list.addItem("Data Analysis")
        add_shadow(self.skills_list)

        # Submit button
        self.submit_button = QPushButton('Submit', self)
        self.submit_button.clicked.connect(self.submitForm)
        self.submit_button.setStyleSheet("background-color: #28a745; color: white; border: none; padding: 10px 20px; border-radius: 5px;")
        self.submit_button.setFont(QFont("Arial", 12, QFont.Bold))
        add_shadow(self.submit_button)

        # Add widgets to layout
        layout.addWidget(self.name_label)
        layout.addWidget(self.name_input)
        layout.addWidget(self.email_label)
        layout.addWidget(self.email_input)
        layout.addWidget(self.phone_label)
        layout.addWidget(self.phone_input)
        layout.addWidget(self.education_label)
        layout.addWidget(self.education_input)
        layout.addWidget(self.projects_label)
        layout.addWidget(self.projects_input)
        layout.addWidget(self.skills_label)
        layout.addWidget(self.skills_list)
        layout.addWidget(self.submit_button)

        self.setLayout(layout)

    def submitForm(self):
        name = self.name_input.text()
        email = self.email_input.text()
        phone = self.phone_input.text()
        education = self.education_input.toPlainText()
        projects = self.projects_input.toPlainText()

        # Check if at least one skill is selected
        if self.skills_list.selectedItems():
            skills = [item.text() for item in self.skills_list.selectedItems()]
        else:
            QMessageBox.warning(self, 'Warning', 'Please select at least one skill.')
            return

        # Exception handling for empty fields
        if not name or not email or not phone or not education or not projects:
            QMessageBox.warning(self, 'Warning', 'Please fill in all fields.')
            return

        # Exception handling for email field
        if '@' not in email:
            QMessageBox.warning(self, 'Warning', 'Please enter a valid email address.')
            return

        # Here you can do something with the submitted data, such as saving it to a file or database
        print("Name:", name)
        print("Email:", email)
        print("Phone:", phone)
        print("Education:", education)
        print("Personal Projects:", projects)
        print("Skills:", ', '.join(skills))

        # After successful submission, show the Thank You page
        self.show_thankyoupage()

    def show_thankyoupage(self):
        self.ThankYoupage.show()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    form = ResumeForm()
    form.show()
    sys.exit(app.exec_())

