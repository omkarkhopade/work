import sys
from PyQt5.QtGui import QPixmap, QFont, QColor, QPalette, QLinearGradient, QBrush
from PyQt5.QtWidgets import QApplication, QDialog, QVBoxLayout, QLabel, QHBoxLayout, QFrame
from PyQt5.QtCore import Qt

class AboutUs(QDialog):
    def __init__(self):
        super(AboutUs, self).__init__()
        self.setWindowTitle("InternCraft - About Us")
        self.setWindowState(Qt.WindowMaximized)
        self.setup_ui()

    def setup_ui(self):
        # Set background gradient
        palette = QPalette()
        gradient = QLinearGradient(0, 0, 0, 600)
        gradient.setColorAt(0.0, QColor(240, 248, 255))  # Alice Blue
        gradient.setColorAt(1.0, QColor(173, 216, 230))  # Light Blue
        palette.setBrush(QPalette.Window, QBrush(gradient))
        self.setPalette(palette)

        # Sir Image
        sir_image = QLabel(self)
        sir_image.setPixmap(QPixmap("D:/InternCraft/Assests/sirImage.jpg"))  # Use forward slashes
        sir_image.setFixedSize(750, 700)

        # Team Content
        team_label = QLabel(
            "1. Palash Pingale\n"
            "2. Samarth Walunj\n"
            "3. Unmesh Bhunia\n"
            "4. Omkar Khopade\n"
            "5. Soham Songire\n\n\n"
        )
        team_label.setStyleSheet("font-size: 18px; color: #2E4053;")  # Dark Blue

        # Mentor Content
        mentor_label = QLabel("Our Mentor")
        mentor_label.setStyleSheet("font-size: 36px; font-weight: bold; color: #007BFF;")  # Dark Blue

        mentor_words = (
            "Shashi Bagal sir, our mentor, is nothing short of a genius.\n"
            "He patiently resolved every doubt, dedicating extra time to\n"
            "ensure our understanding.\n"
            "Every lecture felt like a Eureka moment, and the \n"
            "regular assignments challenged us to tackle new problem \n"
            "statements from various Angles.\n"
            "And also Shashi sir provides invaluable career guidance,\n"
            "saying the way for a promising future.\n"
            "Thank You Every Member & Super-x team for your Support"
        )

        mentor_context_label = QLabel(mentor_words)
        mentor_context_label.setStyleSheet("font-size: 20px; color:#2E4053 ;")  # Dark Blue

        # Group Mentor Content
        group_mentor_label = QLabel("Group Mentor")
        group_mentor_label.setStyleSheet("font-size: 36px; font-weight: bold; color:#007BFF;")  # Dark Blue

        group_mentor_words = (
            "Rahul Atkar "
        )

        group_mentor_context_label = QLabel(group_mentor_words)
        group_mentor_context_label.setStyleSheet("font-size: 20px; color: #2E4053;")  # Dark Blue

        # Create a VBox to hold the content
        content_vbox = QVBoxLayout()
        content_vbox.setAlignment(Qt.AlignCenter)
        content_vbox.setContentsMargins(40, 40, 40, 40)

        # Change the text color of "Meet the InternCraft Team" to blue
        meet_the_team_label = QLabel("Meet the InternCraft Team")
        meet_the_team_label.setStyleSheet("font-size: 36px; font-weight: bold; color: #007BFF;")  # Royal Blue

        content_vbox.addWidget(meet_the_team_label)
        content_vbox.addWidget(team_label)
        content_vbox.addWidget(mentor_label)
        content_vbox.addWidget(mentor_context_label)
        content_vbox.addWidget(group_mentor_label)
        content_vbox.addWidget(group_mentor_context_label)

        # Create an HBox to hold the image and content
        image_and_content_hbox = QHBoxLayout()
        image_and_content_hbox.setAlignment(Qt.AlignCenter)
        image_and_content_hbox.addWidget(sir_image)
        image_and_content_hbox.addLayout(content_vbox)

        # Create a QFrame for styling
        frame = QFrame(self)
        frame.setStyleSheet("background-color: white; border-radius: 10px;")  # White with rounded corners

        # Set up the main layout
        main_layout = QVBoxLayout(self)
        main_layout.addWidget(frame)
        frame.setLayout(image_and_content_hbox)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    about_us = AboutUs()
    about_us.showMaximized()  # Open in maximized size
    sys.exit(app.exec_())
