import sys
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLabel, QHBoxLayout, QGridLayout
from PyQt5.QtGui import QPixmap, QIcon
from PyQt5.QtCore import Qt, QSize
from AboutUs import AboutUs
from Login import *
from empLogin import *

class HomePage(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.AboutUspage = AboutUs()
        self.login = WelcomeScreen()
        self.empLogin = WelcomeempScreen()

    def initUI(self):

        self.setWindowState(Qt.WindowMaximized)
        # Set background color to white
        self.setStyleSheet("background-color: white;")

        # Create buttons for navigation
        button1 = QPushButton()
        button1.setIcon(QIcon('D:\\InternCraft\\Assests\\logo.jpg'))  # Set icon for the button
        button1.setIconSize(QSize(170, 170))  # Set icon size
        button1.setStyleSheet("background-color: transparent; border: none;")  # Set transparent background
        button1.setFlat(True)  # Make the button flat

        button2 = QPushButton('Candidate Login')
        button3 = QPushButton('Employee Login')
        button4 = QPushButton('About Us')
        button4.clicked.connect(self.show_about_us)  # Connect button click to handler

        button2.clicked.connect(self.show_login)
        button3.clicked.connect(self.show_login3)

        # Set button styles
        buttons = [button2, button3, button4]
        for button in buttons:
            button.setStyleSheet("background-color: #3498db; color: white; border-radius: 10px;")
            button.setFixedSize(150, 60)

        # Create layout for navigation buttons
        nav_layout = QHBoxLayout()
        nav_layout.addWidget(button1)

        # Create a spacer to push buttons to the right
        nav_layout.addStretch()

        # Add buttons 2, 3, and 4 to the right side 
        nav_layout.addWidget(button2)
        nav_layout.addWidget(button3)
        nav_layout.addWidget(button4)

        # Create labels, buttons, and line edits for main content
        header_label = QLabel("Make your dream career a reality!")
        header_label.setStyleSheet(
            "font-size: 64px; font-weight: bold; color: grey; text-align: center;"
            "text-shadow: 8px 8px 8px rgba(0, 0, 0, 0.5);"
        )

        # Create layout for main content
        content_layout = QVBoxLayout()
        content_layout.addWidget(header_label)

        # Create layout for images
        self.images_layout = QGridLayout()
        self.load_images()
        content_layout.addLayout(self.images_layout)

        # Set up main layout
        main_layout = QVBoxLayout(self)
        main_layout.addLayout(nav_layout)
        main_layout.addLayout(content_layout)

        self.setWindowTitle("Home Page")

    def load_images(self):
        # Add multiple images to the layout
        images = ["D:\\InternCraft\\Assests\\ad1.jpg", "D:\\InternCraft\\Assests\\ad3.jpg", "D:\\InternCraft\\Assests\\ad2.jpg"]  # List of image paths
        row = 0
        col = 0
        for img_path in images:
            pixmap = QPixmap(img_path)
            image_label = QLabel()
            image_label.setPixmap(pixmap.scaled(700, 700, Qt.KeepAspectRatio))  # Set image size
            self.images_layout.addWidget(image_label, row, col)
            col += 1
            if col == 3:  # Max 3 images per row
                col = 0
                row += 1

    def show_about_us(self):
        self.AboutUspage.show()

    def show_login(self):
        self.login.show()

    def show_login3(self):
        self.empLogin.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    home_page = HomePage()
    home_page.showMaximized()  # Open in maximized size
    sys.exit(app.exec_())
