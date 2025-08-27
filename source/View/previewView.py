from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QButtonGroup,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QPushButton,
    QRadioButton
)
from PySide6.QtGui import QPainter, QPixmap
class previewView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()
    def initUI(self):
        vbox = QVBoxLayout()
        vbox.addWidget(self.priview_bar())
        vbox.addWidget(self.mode_bar())
        self.setLayout(vbox)

    def priview_bar(self):
        self.lbl_pixmap = QLabel()
        pix = QPixmap(800, 400)
        self.lbl_pixmap.setPixmap(pix)
        return self.lbl_pixmap
    
    def mode_bar(self):
        self.bgMode = QButtonGroup()
        rModeSn = QRadioButton("Sine Wave")
        rModeSt = QRadioButton("Stripe")
        rModeSt.toggle()

        self.bgMode.addButton(rModeSn)
        self.bgMode.setId(rModeSn, 0)
        self.bgMode.addButton(rModeSt)
        self.bgMode.setId(rModeSt, 1)

        self.bgMode.buttonClicked.connect(self.update_mode)

        hboxM = QHBoxLayout()
        hboxM.addWidget(rModeSn)
        hboxM.addWidget(rModeSt)

        wgtM = QWidget()
        wgtM.setLayout(hboxM)
        return wgtM


    def draw_pattern(self):
         self.pixmap = self.controller.get_pattern
         return self.pixmap
    def set_pattern(self, data):
        self.pixmap = data
        self.lbl_pixmap.setPixmap(self.pixmap)

    def update_mode(self, button):
        print(button.group().checkedId())
        self.controller.set_Mode(button.group().checkedId())
        # print(rb.senderSignalIndex())