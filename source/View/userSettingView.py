from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QPushButton,
    QLineEdit
)
from PySide6.QtGui import QIntValidator
from PySide6.QtGui import QPainter, QPixmap
from source.View.Liner import QHLine
class userSetView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()
    def initUI(self):
        vbox = QVBoxLayout()
        vbox.addWidget(self.lbl_bar())
        vbox.addWidget(self.pie_gray_lvl())
        vbox.addWidget(self.pixel_width())
        self.setLayout(vbox)
    def lbl_bar(self):
        lbl_usersetting = QLabel("User Setting")
        font = lbl_usersetting.font()
        font.setPointSize(20)
        lbl_usersetting.setFont(font)
        lbl_usersetting.setAlignment(Qt.AlignCenter)
        # lbl_usersetting.setFixedHeight(40)
        hbox = QHBoxLayout()
        hbox.addWidget(lbl_usersetting)
        wgt = QWidget()
        wgt.setLayout(hbox)
        # wgt.setFixedHeight(40)
        return wgt
    def pie_gray_lvl(self):
        lbl_1_pie = QLabel(" 0 π")
        lbl_2_pie = QLabel(" ¹∕₂ π")
        lbl_3_pie = QLabel(" 1 π")
        lbl_4_pie = QLabel(" ³∕₂ π")
        font = lbl_1_pie.font()
        font.setPointSize(12)
        lbl_1_pie.setFont(font)
        lbl_2_pie.setFont(font)
        lbl_3_pie.setFont(font)
        lbl_4_pie.setFont(font)
        self.le_1_pie = QLineEdit()
        self.le_1_pie.setText("50")
        self.le_1_pie.setAlignment(Qt.AlignCenter)
        self.le_1_pie.setValidator(QIntValidator(0,255, self))
        self.le_1_pie.returnPressed.connect(self.fnc_set_pie)
        self.le_2_pie = QLineEdit()
        self.le_2_pie.setText("103")
        self.le_2_pie.setAlignment(Qt.AlignCenter)
        self.le_2_pie.setValidator(QIntValidator(0,255, self))
        self.le_2_pie.returnPressed.connect(self.fnc_set_pie)
        self.le_3_pie = QLineEdit()
        self.le_3_pie.setText("154")
        self.le_3_pie.setAlignment(Qt.AlignCenter)
        self.le_3_pie.setValidator(QIntValidator(0,255, self))
        self.le_3_pie.returnPressed.connect(self.fnc_set_pie)
        self.le_4_pie = QLineEdit()
        self.le_4_pie.setText("198")
        self.le_4_pie.setAlignment(Qt.AlignCenter)
        self.le_4_pie.setValidator(QIntValidator(0,255, self))
        self.le_4_pie.returnPressed.connect(self.fnc_set_pie)


        hbox01 = QHBoxLayout()
        hbox01.addWidget(lbl_1_pie)
        hbox01.addWidget(self.le_1_pie)
        wgt01 = QWidget()
        wgt01.setLayout(hbox01)
        hbox02 = QHBoxLayout()
        hbox02.addWidget(lbl_2_pie)
        hbox02.addWidget(self.le_2_pie)
        wgt02 = QWidget()
        wgt02.setLayout(hbox02)
        hbox03 = QHBoxLayout()
        hbox03.addWidget(lbl_3_pie)
        hbox03.addWidget(self.le_3_pie)
        wgt03 = QWidget()
        wgt03.setLayout(hbox03)
        hbox04 = QHBoxLayout()
        hbox04.addWidget(lbl_4_pie)
        hbox04.addWidget(self.le_4_pie)
        wgt04 = QWidget()
        wgt04.setLayout(hbox04)

        vbox = QVBoxLayout()
        vbox.addWidget(wgt01)
        vbox.addWidget(wgt02)
        vbox.addWidget(wgt03)
        vbox.addWidget(wgt04)
        # self.fnc_set_pie()
        wgt = QWidget()
        wgt.setLayout(vbox)
        return wgt
    def fnc_set_pie(self):
        list = []
        list.append(int(self.le_1_pie.text()))
        list.append(int(self.le_2_pie.text()))
        list.append(int(self.le_3_pie.text()))
        list.append(int(self.le_4_pie.text()))
        print(list)
        self.controller.set_pie_lvl(list)
    def pixel_width(self):
        lbl_width = QLabel("Line Width : ")
        font = lbl_width.font()
        font.setPointSize(14)
        lbl_width.setFont(font)
        self.le_width = QLineEdit()
        self.le_width.setText("1")
        self.le_width.setAlignment(Qt.AlignCenter)
        self.le_width.setValidator(QIntValidator(1, 4096, self))
        self.le_width.returnPressed.connect(self.fnc_set_width)
        self.le_width.inputRejected.connect(self.out_of_range)
        lbl_pixel = QLabel(" Pixel")
        font1 = lbl_pixel.font()
        font1.setPointSize(12)
        lbl_pixel.setFont(font1)

        hbox10 = QHBoxLayout()
        hbox10.addWidget(self.le_width)
        hbox10.addWidget(lbl_pixel)
        wgt10 = QWidget()
        wgt10.setLayout(hbox10)

        vbox10 = QVBoxLayout()
        vbox10.addWidget(lbl_width)
        vbox10.addWidget(wgt10)
        wgt11 = QWidget()
        wgt11.setLayout(vbox10)
        wgt11.setFixedHeight(100)
        return wgt11
    def fnc_set_width(self):
        num = int(self.le_width.text())
        if (num < 1) or (num > 4096):
            self.le_width.setText("1")
        else:
            self.controller.set_width(num)
    def out_of_range(self):
        self.le_width.setText("1")
    def le_width_update(self, data):
        self.le_width.setText(data)