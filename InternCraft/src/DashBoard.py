import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QHBoxLayout, QScrollArea, QTextBrowser, QListWidget
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt
from ResumeForm import ResumeForm

class JobDetailsPage(QWidget):
    def __init__(self, job_title, company_name, job_description, responsibilities, ctc, start_date, skills, requirements, openings, salary, perks, duration, about_company):
        super().__init__()
        self.job_title = job_title
        self.company_name = company_name
        self.job_description = job_description
        self.responsibilities = responsibilities
        self.ctc = ctc
        self.start_date = start_date
        self.skills = skills
        self.requirements = requirements
        self.perks = perks
        self.duration = duration
        self.about_company = about_company
        self.setWindowState(Qt.WindowMaximized)


        self.setWindowTitle('Job Details')
        self.Resume_page = ResumeForm()

        # Header
        header_label = QLabel('Job Details')
        header_label.setStyleSheet("font-size: 98px; font-weight: bold; color: #333; margin-bottom: 20px;background-color: #1E90FF")

        # Job title
        job_title_label = QLabel(job_title)
        job_title_label.setStyleSheet("font-size: 24px; font-weight: bold; color: #333;")

        # Company name
        company_name_label = QLabel(company_name)
        company_name_label.setStyleSheet("font-size: 20px; color: #666;")

        # Job description
        job_description_label = QTextBrowser()
        job_description_label.setHtml(job_description)
        job_description_label.setStyleSheet("color: #333;")

        # Responsibilities
        responsibilities_label = QTextBrowser()
        responsibilities_label.setHtml(responsibilities)
        responsibilities_label.setStyleSheet("color: #333;")

        # Skills required
        skills_label = QLabel('Key Skills:')
        #skills_label.setStyleSheet("font-weight: bold; color: #333;")
        skills_label.setStyleSheet("font-weight: bold; color: #333; font-size: 16px;")
        skills_list = QListWidget()
        for skill in skills:
            skills_list.addItem(skill)

        # Salary
        salary_label = QLabel(f'Stipend: {salary}')
        salary_label.setStyleSheet("font-weight: bold; color: #333;")

        # Perks
        perks_label = QLabel('Perks:')
        perks_label.setStyleSheet("font-weight: bold; color: #333;")
        perks_list = QListWidget()
        perks_list.addItem(perks)

        # Other requirements
        requirements_label = QLabel(requirements)
        requirements_label.setStyleSheet("color: #333;")

        # Number of openings
        openings_label = QLabel(f'Number of openings: {openings}')
        openings_label.setStyleSheet("font-weight: bold; color: #333;")

        # About company
        about_company_label = QLabel('About Company')
        about_company_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #333;")
        about_company_text = QTextBrowser()
        about_company_text.setHtml(about_company)
        about_company_text.setStyleSheet("color: #333;")

        # Apply button
        apply_button = QPushButton('Apply now')
        apply_button.setStyleSheet("background-color: #4CAF50; color: white; border: none; padding: 10px 24px; text-align: center; text-decoration: none; display: inline-block; font-size: 16px; margin: 4px 2px; cursor: pointer;")
        apply_button.clicked.connect(self.show_resume)

        # Add UI elements to layout
        layout = QVBoxLayout()
        layout.addWidget(header_label)
        layout.addWidget(job_title_label)
        layout.addWidget(company_name_label)
        layout.addWidget(job_description_label)
        layout.addWidget(responsibilities_label)
        layout.addWidget(skills_label)
        layout.addWidget(skills_list)
        layout.addWidget(salary_label)
        layout.addWidget(perks_label)
        layout.addWidget(perks_list)
        layout.addWidget(requirements_label)
        layout.addWidget(openings_label)
        layout.addWidget(about_company_label)
        layout.addWidget(about_company_text)
        layout.addWidget(apply_button)
        layout.setSpacing(20)

        # Set margin and spacing
        layout.setContentsMargins(40, 20, 40, 20)

        # Add layout to scroll area
        scroll_content = QWidget()
        scroll_content.setLayout(layout)
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setWidget(scroll_content)

        # Set main layout
        main_layout = QVBoxLayout()
        main_layout.addWidget(scroll_area)
        main_layout.setContentsMargins(0, 0, 0, 0)
        self.setLayout(main_layout)

    def show_resume(self):
        self.Resume_page.show()



class DashBoard(QWidget):
    def __init__(self):
        super().__init__()
        self.job_details_page = None
        self.initUI()
        self.setWindowState(Qt.WindowMaximized)


    def initUI(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)  

        # Filter row
        filter_row = QWidget()
        filter_row.setStyleSheet("background-color: #007BFF;")
        filter_row_layout = QVBoxLayout()

        title_label = QLabel("ab naukri ki tension ko bolo bye!")
        title_label.setFont(QFont("Arial", 20, weight=QFont.Bold))
        title_label.setStyleSheet("color: white;")
        filter_row_layout.addWidget(title_label, alignment=Qt.AlignCenter)

        subtitle_label = QLabel("Find Salaries up to 30 lakhs")
        subtitle_label.setFont(QFont("Arial", 16, weight=QFont.Normal))
        subtitle_label.setStyleSheet("color: white;")
        filter_row_layout.addWidget(subtitle_label, alignment=Qt.AlignCenter)

        filter_row.setLayout(filter_row_layout)
        layout.addWidget(filter_row)

        # Scrollable area for buttons
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_content = QWidget()
        scroll_area.setWidget(scroll_content)
        scroll_layout = QVBoxLayout(scroll_content)

        button_height = 150  # Adjust the height of each button
        # Box 1
        box1_layout = QVBoxLayout()

        role1_label = QLabel("JAVA DEVELOPMENT")
        role1_label.setFont(QFont("Arial", 14, weight=QFont.Bold))
        box1_layout.addWidget(role1_label)

        company1_label = QLabel("ABC Tech Solutions")
        company1_label.setFont(QFont("Arial", 12, weight=QFont.Light))
        box1_layout.addWidget(company1_label)

        row1_layout = QHBoxLayout()
        ctc1_label = QLabel("STIPEND: 8,000-15,000 /month")
        exp1_label = QLabel("DURATION: 3 Months")
        start_date1_label = QLabel("START DATE: 4/03/2024")
        ctc1_label.setFont(QFont("Arial", 10))
        exp1_label.setFont(QFont("Arial", 10))
        start_date1_label.setFont(QFont("Arial", 10))
        row1_layout.addWidget(ctc1_label)
        row1_layout.addWidget(exp1_label)
        row1_layout.addWidget(start_date1_label)
        box1_layout.addLayout(row1_layout)

        box1 = QPushButton()
        box1.setLayout(box1_layout)
        box1.setStyleSheet("QPushButton { background-color: white; border: 1px solid #ccc; text-align: left; padding: 10px; }")
        box1.setFixedHeight(button_height)
        box1.clicked.connect(self.openJobDetailsPage)  # Connect to openJobDetailsPage method
        scroll_layout.addWidget(box1)

        #Box2
        box2_layout = QVBoxLayout()

        role2_label = QLabel("Android App Development")
        role2_label.setFont(QFont("Arial", 14, weight=QFont.Bold))
        box2_layout.addWidget(role2_label)

        company2_label = QLabel("Jarvics Technologies")
        company2_label.setFont(QFont("Arial", 12, weight=QFont.Light))
        box2_layout.addWidget(company2_label)

        row2_layout = QHBoxLayout()
        ctc2_label = QLabel("STIPEND: 10 Thousand")
        exp2_label = QLabel("DURATION: 3 months")
        start_date2_label = QLabel("START DATE: 21/03/2024")
        ctc2_label.setFont(QFont("Arial", 10))
        exp2_label.setFont(QFont("Arial", 10))
        start_date2_label.setFont(QFont("Arial", 10))
        row2_layout.addWidget(ctc2_label)
        row2_layout.addWidget(exp2_label)
        row2_layout.addWidget(start_date2_label)
        box2_layout.addLayout(row2_layout)

        box2 = QPushButton()
        box2.setLayout(box2_layout)
        box2.setStyleSheet("QPushButton { background-color: white; border: 1px solid #ccc; text-align: left; padding: 10px; }")
        box2.setFixedHeight(button_height)
        box2.clicked.connect(self.openJobDetailsPage2)  # Connect to openJobDetailsPage2 method
        scroll_layout.addWidget(box2)

        # Box 3
        box3_layout = QVBoxLayout()

        role3_label = QLabel("Python Develpoment")
        role3_label.setFont(QFont("Arial", 14, weight=QFont.Bold))
        box3_layout.addWidget(role3_label)

        company3_label = QLabel("Creative Designs Inc.")
        company3_label.setFont(QFont("Arial", 12, weight=QFont.Light))
        box3_layout.addWidget(company3_label)

        row3_layout = QHBoxLayout()
        ctc3_label = QLabel("STIPEND: 15,000 /month")
        exp3_label = QLabel("DURATION: 6 months")
        start_date3_label = QLabel("START DATE: 01/03/2024")
        ctc3_label.setFont(QFont("Arial", 10))
        exp3_label.setFont(QFont("Arial", 10))
        start_date3_label.setFont(QFont("Arial", 10))
        row3_layout.addWidget(ctc3_label)
        row3_layout.addWidget(exp3_label)
        row3_layout.addWidget(start_date3_label)
        box3_layout.addLayout(row3_layout)

        box3 = QPushButton()
        box3.setLayout(box3_layout)
        box3.setStyleSheet("QPushButton { background-color: white; border: 1px solid #ccc; text-align: left; padding: 10px; }")
        box3.setFixedHeight(button_height)
        box3.clicked.connect(self.openJobDetailsPage3)  # Connect to openJobDetailsPage3 method
        scroll_layout.addWidget(box3)

        # Box 4
        box4_layout = QVBoxLayout()

        role4_label = QLabel("Flutter Development")
        role4_label.setFont(QFont("Arial", 14, weight=QFont.Bold))
        box4_layout.addWidget(role4_label)

        company4_label = QLabel("Global Marketing Group")
        company4_label.setFont(QFont("Arial", 12, weight=QFont.Light))
        box4_layout.addWidget(company4_label)

        row4_layout = QHBoxLayout()
        ctc4_label = QLabel("STIPEND: 20,000")
        exp4_label = QLabel("DURATION: 3 months")
        start_date4_label = QLabel("START DATE: 01/04/2023")
        ctc4_label.setFont(QFont("Arial", 10))
        exp4_label.setFont(QFont("Arial", 10))
        start_date4_label.setFont(QFont("Arial", 10))
        row4_layout.addWidget(ctc4_label)
        row4_layout.addWidget(exp4_label)
        row4_layout.addWidget(start_date4_label)
        box4_layout.addLayout(row4_layout)

        box4 = QPushButton()
        box4.setLayout(box4_layout)
        box4.setStyleSheet("QPushButton { background-color: white; border: 1px solid #ccc; text-align: left; padding: 10px; }")
        box4.setFixedHeight(button_height)
        box4.clicked.connect(self.openJobDetailsPage4)  # Connect to openJobDetailsPage3 method
        scroll_layout.addWidget(box4)

        # Box 5
        box5_layout = QVBoxLayout()

        role5_label = QLabel("Web Development")
        role5_label.setFont(QFont("Arial", 14, weight=QFont.Bold))
        box5_layout.addWidget(role5_label)

        company5_label = QLabel("Finance Solutions Ltd.")
        company5_label.setFont(QFont("Arial", 12, weight=QFont.Light))
        box5_layout.addWidget(company5_label)

        row5_layout = QHBoxLayout()
        ctc5_label = QLabel("STIPEND: 12,000")
        exp5_label = QLabel("DURATION: 4 months")
        start_date5_label = QLabel("START DATE: 15/03/2024")
        ctc5_label.setFont(QFont("Arial", 10))
        exp5_label.setFont(QFont("Arial", 10))
        start_date5_label.setFont(QFont("Arial", 10))
        row5_layout.addWidget(ctc5_label)
        row5_layout.addWidget(exp5_label)
        row5_layout.addWidget(start_date5_label)
        box5_layout.addLayout(row5_layout)

        box5 = QPushButton()
        box5.setLayout(box5_layout)
        box5.setStyleSheet("QPushButton { background-color: white; border: 1px solid #ccc; text-align: left; padding: 10px; }")
        box5.setFixedHeight(button_height)
        box5.clicked.connect(self.openJobDetailsPage5)  # Connect to openJobDetailsPage3 method
        scroll_layout.addWidget(box5)

        layout.addWidget(scroll_area)  # Add scroll_area to main layout

        self.setLayout(layout)

    def openJobDetailsPage(self):
        job_data =  {
            'job_title': 'Java Development',
            'company_name': 'ABC Tech Solutions',
            'job_description': '<p>We are looking for a java developer to join our team. You will be responsible for developing high-quality software products and collaborating with our team to ensure the success of our projects.</p>',
            'responsibilities': '<ul><li>Work closely with software developers to develop the best implementations</li><li>Develop efficient, reusable, reliable, and scalable software</li><li>Build features and modules from scratch</li><li>Maintain existing features and modules</li></ul>',
            'ctc': '15,000 /month',
            'start_date': '04/03/2024',
            'skills': ["Python", "Java", "C++"],
            'requirements': 'A developer is responsible for several Java-related duties throughout the software development lifecycle, from concept and design to testing.',
            'openings': '12',
            'salary': '15,000',
            'perks': 'Certificate, Letter of recommendation, 5 days a week',
            'duration': '3 months',
            'about_company': '<p>Recruit CRM builds software for small & growing executive search firms, headhunting firms, and recruitment agencies. We do everything from managing applicants to generating invoices in one place. Recruit CRM allows you to work together without juggling between emailing clients, CRM & ATS.</p>'
        }
        self.job_details_page = JobDetailsPage(**job_data)
        self.job_details_page.setWindowTitle('Job Details')
        self.job_details_page.setGeometry(100, 100, 800, 600)
        self.job_details_page.show()
        

    def openJobDetailsPage2(self):
        job_data =  {
            'job_title': 'Android App Development',
            'company_name': 'XYZ Technologies',
            'job_description': 'Design, develop, and maintain high-performance Android applications, collaborating with cross-functional teams. Code quality, testing, continuous learning, and optimization are key aspects. Proficiency in Java/Kotlin, Android Studio, and strong problem-solving skills required. Experience with RESTful APIs, UI/UX design principles, and familiarity with version control systems preferred. Bachelor degree in Computer Science or related field is typical.',
            'responsibilities': '1. Collaborate with senior developers to design, develop, and implement software solutions using Java Spring Boot.Write clean, efficient, and maintainable code while adhering to coding standards and best practices.Assist in troubleshooting and resolving technical issues to ensure optimal performance of applications.',
            'ctc': '10,000',
            'start_date': '21/03/2024',
            'skills': [ "Java", "Kotlin","JavaFx"],
            'requirements': '',
            'openings': '3',
            'salary': '10,000',
            'perks': '5 days a week, Informal dress code, Certificate',
            'duration': '6 months',
            'about_company': 'Our primary focus is on creating innovative solutions that cater to the evolving needs of our clients'
            
        }

        self.job_details_page = JobDetailsPage(**job_data)
        self.job_details_page.setWindowTitle('Job Details')
        self.job_details_page.setGeometry(100, 100, 800, 600)
        self.job_details_page.show()

    def openJobDetailsPage3(self):
        job_data =  {
            'job_title': 'Python Development',
            'company_name': 'Creative Designs Inc.',
            'job_description': 'Jarvics Technologies deploy the best industrial processes and technology frameworks to help metamorphose our client vision into actionable software solutions. We are committed to conferring our clients with long-term company gains and benefits. Having expertise in every sector of the IT industry, we are staunch towards achieving excellence and leaving a positive impact on our clients. We provide a wide range of offshore web development and mobile app development services to help you exploit the power of technology, consulting, and exploiting your online business investment.',
            'responsibilities': 'Debug and troubleshoot issues, identify bottlenecks, and optimize performance,Develop and maintain Python-based applications, tools, and scripts',
            'ctc': '10,000',
            'start_date': '01/03/2024',
            'skills': ["Python", "Flask", "Machine Learning"],
            'requirements': 'Understand Python programming fundamentals,Be familiar with Python libraries like TensorFlow and scikit-learn,Have strong problem-solving skills and a willingness to learn',
            'openings': '8',
            'salary': '10,000',
            'perks': 'Certificate ,Letter of recommendation, Informal dress code',
            'duration': '15,000',
            'about_company': 'Creative Designs Inc is a fin-tech startup founded by alumni of IIT, IIM, and veterans from the insurance industry with actuarial science and strategy backgroundsFynTune Solution Private Limited is a fin-tech startup founded by alumni of IIT, IIM, and veterans from the insurance industry with actuarial science and strategy backgrounds'
        }
        
        self.job_details_page = JobDetailsPage(**job_data)
        self.job_details_page.setWindowTitle('Job Details')
        self.job_details_page.setGeometry(100, 100, 800, 600)
        self.job_details_page.show()

    def openJobDetailsPage4(self):
        job_data =  {
            'job_title': 'Flutter Development',
            'company_name': 'ABC Tech Solutions',
            'job_description': '1. Assist in the design, development, and maintenance of Flutter-based mobile applications for Android and iOS platforms under the guidance of our development team\n2. Write clean and maintainable code using Flutter and Dart programming languages\n3. Collaborate with cross-functional teams, such as UI/UX designers and backend developers, to create a seamless user experience\n4. Participate in debugging and troubleshooting application issues during the development process\n5. Engage actively in code reviews and offer constructive feedback to fellow developers',
            'responsibilities': '1. Creating a Flutter-based mobile app for Android & iOS.Handling the endpoint connections with the backend.Working on database management, and authentication using Google and Facebook.Working on complete user experience & smooth workings of the application.',
            'ctc': '8 Lakhs',
            'start_date': '01/03/2024',
            'skills': ["Dart", "Flutter", "C++"],
            'requirements': 'Knowledge of Dart and specilizarion in flutter framework',
            'openings': '1',
            'salary': '8 lakhs',
            'perks': 'Certifications in Android Development, Web Development',
            'duration': '1 year',
            'about_company': 'At ABC, we are building the future of transportation. We believe that drone technology has the potential to revolutionize the way people and goods move around the world.'
        }
        self.job_details_page = JobDetailsPage(**job_data)
        self.job_details_page.setWindowTitle('Job Details')
        self.job_details_page.setGeometry(100, 100, 800, 600)
        self.job_details_page.show()

    def openJobDetailsPage5(self):
        job_data =  {
            'job_title': 'Web Development',
            'company_name': 'ABC Tech Solutions',
            'job_description': '<p>we offer comprehensive solutions in software development, web design, mobile applications, and digital marketing. Our commitment to excellence and innovation ensures that clients receive cutting-edge solutions to enhance their competitiveness in the digital landscape.</p>',
            'responsibilities': '<ul><li>Work closely with software developers to develop the best implementations</li><li>Develop efficient, reusable, reliable, and scalable software</li><li>Build features and modules from scratch</li><li>Maintain existing features and modules</li></ul>',
            'ctc': '8000',
            'start_date': '01/01/2022',
            'skills': ["Python", "Java", "C++"],
            'requirements': 'Requirements go here',
            'openings': '1',
            'salary': '8000',
            'perks': 'Certificate ,Flexible work hours',
            'duration': '1 year',
            'about_company': '<p>Recruit CRM builds software for small & growing executive search firms, headhunting firms, and recruitment agencies. We do everything from managing applicants to generating invoices in one place. Recruit CRM allows you to work together without juggling between emailing clients, CRM & ATS.</p>'
            }
        self.job_details_page = JobDetailsPage(**job_data)
        self.job_details_page.setWindowTitle('Job Details')
        self.job_details_page.setGeometry(100, 100, 800, 600)
        self.job_details_page.show()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = DashBoard()
    window.setWindowTitle('Job Search Dashboard')
    window.setGeometry(100, 100, 800, 600)
    window.show()
    sys.exit(app.exec_())
