import sys
from PyQt5.QtWidgets import *                                   # all widgets

class StudentApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Student Result System")

        self.name = QLineEdit()                                 # input 1
        self.marks = QLineEdit()                                # input 2
        self.course = QComboBox()                               # input 3
        self.course.addItems(["BCA", "BBA", "BCom"])
        self.ug = QRadioButton("UG")                            # input 4
        self.pg = QRadioButton("PG")
        self.ug.setChecked(True)
        self.result = QLabel("Result will appear here")         # output

        submit = QPushButton("Submit")
        clear = QPushButton("Clear")
        exit_btn = QPushButton("Exit")
        submit.clicked.connect(self.process)                    # button actions
        clear.clicked.connect(self.clear)
        exit_btn.clicked.connect(self.close)

        form = QFormLayout(self)                                # layout
        form.addRow("Name:", self.name)
        form.addRow("Marks (0-100):", self.marks)
        form.addRow("Course:", self.course)
        form.addRow("Level:", self.ug)
        form.addRow("", self.pg)
        form.addRow(submit)
        form.addRow(clear)
        form.addRow(exit_btn)
        form.addRow(self.result)

    def process(self):
        name = self.name.text()
        if name == "" or not self.marks.text().isdigit():       # input check
            self.result.setText("Error: enter a name and valid marks")
            return
        m = int(self.marks.text())
        grade = "A" if m >= 75 else "B" if m >= 60 else "C" if m >= 40 else "Fail"
        level = "UG" if self.ug.isChecked() else "PG"
        self.result.setText(f"{name} | {self.course.currentText()} ({level}) | Marks: {m} | Grade: {grade}")

    def clear(self):
        self.name.clear()
        self.marks.clear()
        self.course.setCurrentIndex(0)
        self.ug.setChecked(True)
        self.result.setText("Result will appear here")


app = QApplication(sys.argv)
window = StudentApp()
window.show()
sys.exit(app.exec_())
