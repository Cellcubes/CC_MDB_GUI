from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel
)
class subView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()
    def initUI(self):
        vbox = QVBoxLayout()
        lbl_test = QLabel("test")
        vbox.addWidget(lbl_test)
        self.setLayout(vbox)

