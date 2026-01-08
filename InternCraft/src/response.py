import sys
import os
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QPushButton
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import Qt, QTimer

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Process Complete")
        self.setStyleSheet("background-color: white;")
        self.setWindowState(Qt.WindowMaximized)

        self.layout = QVBoxLayout()

        self.background_label = QLabel(self)
        self.background_label.setAlignment(Qt.AlignCenter)

        gif_path = os.path.join(r"D:\InternCraft\Assests\tickW.gif")
        movie = QMovie(gif_path)
        movie.setScaledSize(self.size())  # Adjusted size to match the window size
        self.background_label.setMovie(movie)
        movie.start()

        self.layout.addWidget(self.background_label)
        self.layout.addSpacing(50)  # Add some space

        self.thanks_label = QLabel("You will receive the confirmation soon!", self)
        self.thanks_label.setAlignment(Qt.AlignCenter)
        self.thanks_label.setStyleSheet("font-size: 24pt; color: #4CAF50; font-weight: bold;")
        self.layout.addWidget(self.thanks_label)

        self.close_button = QPushButton("Done", self)
        self.close_button.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold;font-size:10")
        self.close_button.clicked.connect(self.close)
        self.layout.addWidget(self.close_button)

        self.setLayout(self.layout)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.change_text_color)
        self.color_index = 0
        self.colors = ["#4CAF50", "#607D8B"]  # Green and Grey
        self.timer.start(1000)

    def change_text_color(self):
        self.thanks_label.setStyleSheet(f"font-size: 24pt; color: {self.colors[self.color_index]}; font-weight: bold;")
        self.color_index = (self.color_index + 1) % len(self.colors)

def cleanup():
    # Add any necessary cleanup code here
    pass

if __name__ == "__main__":
    app = QApplication(sys.argv)

    app.aboutToQuit.connect(cleanup)

    # Simulate the process
    import time
    time.sleep(3)

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())
