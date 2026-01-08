import sys
from PyQt5.QtWidgets import QApplication, QLabel, QPushButton, QVBoxLayout, QWidget, QGroupBox, QCheckBox, QComboBox, QGridLayout, QScrollArea, QLineEdit
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, pyqtSlot
from DashBoard import DashBoard# Make sure to import the Job class correctly
 
class MyApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowState(Qt.WindowMaximized)

        self.initUI()
        self.DashBoard_page = DashBoard()

    def initUI(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)

        self.setLayout(layout)

        # Add some vertical spacing above the title label
        layout.addSpacing(20)

        title_label = QLabel("<b>Select your areas of interest</b>")
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        title_label.setStyleSheet("color: #336699")  # Set title label text color
        layout.addWidget(title_label)

        # Add a QComboBox for skills
        self.skills_combo_box = QComboBox()
        self.skills_combo_box.setFont(QFont("Arial", 14))
        self.skills_combo_box.setEditable(True)
        self.skills_combo_box.setPlaceholderText("Select skills or type to filter...")
        self.skills_combo_box.setStyleSheet("color: #333333")  # Set text color
        layout.addWidget(self.skills_combo_box)

        # Add a QLineEdit for additional information
        self.text_field = QLineEdit()
        self.text_field.setPlaceholderText("")
        self.text_field.setFont(QFont("Arial", 14))
        self.text_field.textChanged.connect(self.updateCheckboxes)
        layout.addWidget(self.text_field)

        # Create a scroll area for skills
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)

        skill_widget = QWidget()
        skill_layout = QGridLayout(skill_widget)

        self.group_box = QGroupBox("")
        self.group_box.setAlignment(Qt.AlignTop)  # Align the group box text to the top
        self.group_box_layout = QGridLayout()  # Use QGridLayout for multiple columns
        self.group_box.setLayout(self.group_box_layout)

        # Get the list of skills
        self.areas_of_interest = self.getSkills()

        # Increase the font size of checkboxes
        checkbox_font = QFont("Arial", 12)

        self.checkboxes = []

        for i, area in enumerate(self.areas_of_interest):
            checkbox = QCheckBox(area)
            checkbox.setChecked(False)
            checkbox.setFont(checkbox_font)
            checkbox.setStyleSheet("color: #333333")  # Set checkbox text color
            self.group_box_layout.addWidget(checkbox, i // 4, i % 4)  # Arrange in 4 columns
            self.checkboxes.append(checkbox)

        skill_layout.addWidget(self.group_box)
        skill_widget.setLayout(skill_layout)
        scroll_area.setWidget(skill_widget)
        layout.addWidget(scroll_area)

        self.submit_button = QPushButton("Submit")
        self.submit_button.setStyleSheet("background-color: #0000FF; color: #FFFFFF")  # Set button background and text color
        layout.addWidget(self.submit_button)
        self.submit_button.clicked.connect(self.showDashboard)

        self.setWindowTitle('PyQt5 Interest Form')
        self.setGeometry(100, 500, 800, 600)  # Set the window size
        self.setStyleSheet("background-color: #FFFFFF")  # Set main window background color to white
        self.show()

        # Populate the QComboBox with all skills initially
        self.skills_combo_box.addItems(self.areas_of_interest)

        # Connect the QComboBox textChanged signal to update the checkboxes
        self.skills_combo_box.lineEdit().textChanged.connect(self.updateCheckboxes)


    def getSkills(self):
        return [
            "Web Development", "Sales", "Telecalling", "Programming", "Accounts",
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
            "Mobile Marketing", "User Interface Design", "System Analysis", "Information Security", "Market Trend Analysis","IT Support","Cloud Security","Event Coordination","Merchandising"
        ]

    @pyqtSlot(str)
    def updateCheckboxes(self, text):
        for checkbox in self.checkboxes:
            checkbox.setVisible(checkbox.text().lower().startswith(text.lower()))

    def showDashboard(self):
        self.DashBoard_page.show()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyApp()
    sys.exit(app.exec_())