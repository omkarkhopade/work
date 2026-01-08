import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout, QFormLayout, QHBoxLayout, QComboBox, QMessageBox
from PyQt5.QtGui import QIcon, QFont
from PyQt5.QtCore import Qt

class PersonalDetailsemp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.setWindowState(Qt.WindowMaximized)

    def initUI(self):
        self.setWindowTitle("Internship")
        self.setWindowIcon(QIcon('icon.png'))
        self.setStyleSheet("background-color: #f0f0f0;")  

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        title_label = QLabel("Internship Details")
        title_label.setFont(QFont("Arial", 56, weight=QFont.Bold))  
        title_label.setStyleSheet("color: white; background-color: blue;")  
        title_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(title_label)

        form_layout = QFormLayout()

        self.opportunity_type_combobox = QComboBox()
        self.opportunity_type_combobox.addItems(["Select option", "Internship", "Job"])
        self.opportunity_type_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='7' color='black'>Opportunity:</font>", self.opportunity_type_combobox)

        self.internship_profile_combobox = QComboBox()
        self.internship_profile_combobox.addItems(["Select Profile",  "Web Development", "Sales", "Telecalling", "Programming", "Accounts",
            "Marketing", "HR", "Digital Marketing", "Finance", "Market/Business Research",
            "Content Writing", "Operations", "General Management", "Software Development", "Graphic Design",
            "Data Science", "Customer Support", "Network Administration", "Database Management", "UI/UX Design",
            "Project Management", "Quality Assurance", "Cybersecurity", "Mobile App Development", "E-commerce",
            "Machine Learning", "Cloud Computing", "Blockchain", "SEO", "Social Media Management",
            "Networking", "Cybersecurity", "Artificial Intelligence", "Customer Service", "Business Analysis",
            "UI/UX Design", "Project Coordination", "Database Administration", "Salesforce Administration", "Market Analysis",
            "Supply Chain Management", "Public Relations", "Healthcare Management", "Event Planning", "Retail Management",
            "Data Entry", "Operating System", "Risk Management", "System Integration", "Business Development",
            "Quality Control", "Human Resources", "Customer Relationship Management", "Strategic Planning", "International Business",
            "Mobile Marketing", "User Interface Design", "System Analysis", "Information Security", "Market Trend Analysis","IT Support","Cloud Security","Event Coordination","Merchandising" ])
        self.internship_profile_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='7' color='black'>Internship Profile:</font>", self.internship_profile_combobox)

        self.skills_input = QLineEdit()
        self.skills_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='7' color='black'>Skills Required:</font>", self.skills_input)

        self.internship_type_combobox = QComboBox()
        self.internship_type_combobox.addItems(["Select type", "In Office", "Hybrid", "Remote"])
        self.internship_type_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='7' color='black'>Internship type:</font>", self.internship_type_combobox)

        self.part_full_time_combobox = QComboBox()
        self.part_full_time_combobox.addItems(["Select option", "Part-Time", "Full-Time"])
        self.part_full_time_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='7' color='black'>Part-Time/Full-Time:</font>", self.part_full_time_combobox)

        self.opening_combobox = QComboBox()
        self.opening_combobox.addItems(["Select option", "5", "10", "15"])
        self.opening_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='7' color='black'>Number of Openings:</font>", self.opening_combobox)

        self.start_date_combobox = QComboBox()
        self.start_date_combobox.addItems(["Select option", "Immediately (within 30 days)", "Later"])
        self.start_date_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='7' color='black'>Internship Start Date:</font>", self.start_date_combobox)

        self.duration_combobox = QComboBox()
        self.duration_combobox.addItems(["Select Duration", "Jan-March", "Jan-Jun", "Jan-Dec"])
        self.duration_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='15' color='black'>Internship Duration:</font>", self.duration_combobox)

        self.interns_detail_input = QLineEdit()
        self.interns_detail_input.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='15' color='black'>Intern's Responsibilities:</font>", self.interns_detail_input)

        self.stipend_combobox = QComboBox()
        self.stipend_combobox.addItems(["Select option", "Fixed", "Unpaid", "Performance Based"])
        self.stipend_combobox.setStyleSheet("border: 5px solid #ccc; border-radius: 10px; padding: 15px;")
        form_layout.addRow("<font size='7' color='black'>Stipend:</font>", self.stipend_combobox)

        button_layout = QHBoxLayout()
        layout.addLayout(form_layout)
        layout.addLayout(button_layout)

        next_button = QPushButton("Next")
        next_button.clicked.connect(self.submit_details)
        next_button.setStyleSheet("background-color: #28a745; color: white; border: none; padding: 20px 40px; border-radius: 10px;")
        layout.addWidget(next_button)

        layout.addStretch()

        self.setLayout(layout)

    def submit_details(self):
        opportunity_type = self.opportunity_type_combobox.currentText()
        skills_required = self.skills_input.text()
        internship_type = self.internship_type_combobox.currentText()
        part_full_time = self.part_full_time_combobox.currentText()
        openings = self.opening_combobox.currentText()
        start_date = self.start_date_combobox.currentText()
        duration = self.duration_combobox.currentText()
        interns_responsibilities = self.interns_detail_input.text()
        stipend = self.stipend_combobox.currentText()

        if opportunity_type == "Select option" or skills_required == "" or internship_type == "Select type" or part_full_time == "Select option" or openings == "Select option" or start_date == "Select option" or duration == "Select Duration" or interns_responsibilities == "" or stipend == "Select option":
            QMessageBox.warning(self, "Details", "Please fill in all required fields.")
        else:
            QMessageBox.information(self, "Details", "Details filled successfully")

    def reset_fields(self):
        self.opportunity_type_combobox.setCurrentIndex(0)
        self.internship_profile_combobox.setCurrentIndex(0)
        self.skills_input.clear()
        self.internship_type_combobox.setCurrentIndex(0)
        self.part_full_time_combobox.setCurrentIndex(0)
        self.opening_combobox.setCurrentIndex(0)
        self.start_date_combobox.setCurrentIndex(0)
        self.duration_combobox.setCurrentIndex(0)
        self.interns_detail_input.clear()
        self.stipend_combobox.setCurrentIndex(0)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = PersonalDetailsemp()
    ex.show()
    sys.exit(app.exec_())
#post internship