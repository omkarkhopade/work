import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QFormLayout, QComboBox, QFileDialog, QGridLayout, QMessageBox
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt
from PostInternShip import PersonalDetailsemp


class PersonalDetails(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Employee Details")
        self.setWindowState(Qt.WindowMaximized)
        self.setWindowIcon(QIcon('icon.png'))
        self.setStyleSheet("background-color: #f0f0f0;")  # Set background color
        self.initUI_ui()

    def initUI_ui(self):
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        title_label = QLabel("Personal Details")
        title_label.setFont(QFont("Arial", 24, weight=QFont.Bold))  # Decreased font size
        title_label.setStyleSheet("color: white; background-color: blue;")
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)

        form_layout = QFormLayout()

        self.first_name_input = QLineEdit()
        self.first_name_input.setStyleSheet("border: 1px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>First Name:</font>", self.first_name_input)

        self.last_name_input = QLineEdit()
        self.last_name_input.setStyleSheet("border: 1px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>Last Name (optional):</font>", self.last_name_input)

        self.email_input = QLineEdit()
        self.email_input.setStyleSheet("border: 1px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>Email:</font>", self.email_input)

        self.designation_combobox = QComboBox()
        self.designation_combobox.addItems(["Select designation", "Software Engineer", "Data Scientist", "Web Developer"])
        self.designation_combobox.setStyleSheet("border: 1px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>Designation:</font>", self.designation_combobox)

        self.contact_input = QLineEdit()
        self.contact_input.setStyleSheet("border: 1px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>Contact Number:</font>", self.contact_input)

        layout.addLayout(form_layout)

        next_button = QPushButton("Next")
        next_button.clicked.connect(self.next_button_clicked)
        next_button.setStyleSheet("background-color: #28a745; color: white; border: none; padding: 20px 40px; border-radius: 10px;")
        layout.addWidget(next_button)

        layout.addStretch()

        self.setLayout(layout)

    def next_button_clicked(self):
        self.hide()
        self.organization_details = OrganizationDetails()
        self.organization_details.show()


class OrganizationDetails(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Organization Details")
        self.setWindowState(Qt.WindowMaximized)
        self.setWindowIcon(QIcon('icon.png'))
        self.setStyleSheet("background-color: #f0f0f0;")
        self.initUI_ui()

    def initUI_ui(self):
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        title_label = QLabel("Organization Details")
        title_label.setFont(QFont("Arial", 24, weight=QFont.Bold))
        title_label.setStyleSheet("color: white; background-color: blue;")
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)

        form_layout = QFormLayout()

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("e.g. John Doe")
        self.name_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>Organization Name :</font>", self.name_input)

        self.description_input = QLineEdit()
        self.description_input.setPlaceholderText("e.g. Independent Architect")
        self.description_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>Organization Description:</font>", self.description_input)

        self.city_input = QLineEdit()
        self.city_input.setPlaceholderText("e.g. Mumbai")
        self.city_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>Organization City :</font>", self.city_input)

        self.industry_combobox = QComboBox()
        self.industry_combobox.addItems(["Select Industry", "Architecture", "Law", "Freelancing", "Engineering"])
        self.industry_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>Industry :</font>", self.industry_combobox)

        self.emp_count_combobox = QComboBox()
        self.emp_count_combobox.addItems(["Select an option", "1-10", "11-50", "51-200", "201-500", "501-1000", "1000+"])
        self.emp_count_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 11px;")
        form_layout.addRow("<font color='blue'>No of employee :</font>", self.emp_count_combobox)

        layout.addLayout(form_layout)

        next_button = QPushButton("Next")
        next_button.clicked.connect(self.details)
        
        next_button.setStyleSheet("background-color: #28a745; color: white; border: none; padding: 20px 40px; border-radius: 10px;")
        next_button.clicked.connect(self.next_button_clicked)
        layout.addWidget(next_button)

        layout.addStretch()

        self.setLayout(layout)


    def next_button_clicked(self):
        self.hide()
        self.organization_details = PersonalDetailsemp()
        self.organization_details.show()

    def details(self):
        Organization_name = self.name_input.text()
        Organization_Details = self.description_input.text()
        City = self.city_input.text()
        Industry = self.industry_combobox.currentText()
        No_of_employees = self.emp_count_combobox.currentText()

        # Now you can do something with the collected data, e.g., show a message box
        QMessageBox.information(self, "Details", f"Organization Name: {Organization_name}\nOrganization Details: {Organization_Details}\nCity: {City}\nIndustry: {Industry}\nNo of Employees: {No_of_employees}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    personal_details = PersonalDetails()
    personal_details.show()
    sys.exit(app.exec_())
# employee details