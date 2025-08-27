from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QPushButton,
    QLineEdit,
    QRadioButton,
    QGroupBox,
    QButtonGroup
)
from PySide6.QtGui import QIntValidator
from PySide6.QtGui import QPainter, QPixmap
from source.View.Liner import QHLine
class sequenceView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()
    def initUI(self):
        vbox = QVBoxLayout()
        vbox.addWidget(self.lbl_bar())
        vbox.addWidget(self.phase_bar())
        vbox.addWidget(self.sort_bar())
        # vbox.addWidget(self.pixel_width())
        self.setLayout(vbox)
    def lbl_bar(self):
        lbl_sequenceSetting = QLabel("Sequence")
        font = lbl_sequenceSetting.font()
        font.setPointSize(20)
        lbl_sequenceSetting.setFont(font)
        lbl_sequenceSetting.setAlignment(Qt.AlignCenter)
        # lbl_sequenceSetting.setFixedWidth(100)
        hbox = QHBoxLayout()
        hbox.addWidget(lbl_sequenceSetting)
        wgt = QWidget()
        wgt.setLayout(hbox)
        # wgt.setFixedHeight(40)
        return wgt
    def phase_bar(self):
        lbl_phase = QLabel("Number of Phase")
        font = lbl_phase.font()
        font.setPointSize(14)
        lbl_phase.setFont(font)

        cb_phase = QComboBox()
        cb_phase.addItem("1", userData = 1)
        cb_phase.addItem("2", userData = 2)
        cb_phase.addItem("3", userData = 3)
        cb_phase.addItem("4", userData = 4)
        cb_phase.setCurrentIndex(3)
        cb_phase.activated[int].connect(self.on_cb_phase_Activated)

        hbox = QHBoxLayout()
        hbox.addWidget(lbl_phase)
        hbox.addWidget(cb_phase)

        wgt = QWidget()
        wgt.setLayout(hbox)
        # wgt.setFixedHeight(40)
        return wgt
    def sort_bar(self):
        vbox01 = QVBoxLayout()
        vbox01.addWidget(self.index_bar())
        vbox01.addWidget(self.g1st_bar())
        vbox01.addWidget(self.g2nd_bar())
        vbox01.addWidget(self.g3rd_bar())
        vbox01.addWidget(self.g4th_bar())

        wgt = QWidget()
        wgt.setLayout(vbox01)
        return wgt
    def index_bar(self):
        lbl_0 = QLabel("   \t")
        lbl_pie_0 = QLabel(" 0π ")
        lbl_pie_12 = QLabel(" ¹∕₂π ")
        lbl_pie_1 = QLabel(" 1π ")
        lbl_pie_32 = QLabel(" ³∕₂π ")
        font1 = lbl_0.font()
        font1.setPointSize(12)
        lbl_0.setFont(font1)
        lbl_pie_0.setFont(font1)
        lbl_pie_12.setFont(font1)
        lbl_pie_1.setFont(font1)
        lbl_pie_32.setFont(font1)

        hbox = QHBoxLayout()
        hbox.addWidget(lbl_0)
        hbox.addWidget(lbl_pie_0)
        hbox.addWidget(lbl_pie_12)
        hbox.addWidget(lbl_pie_1)
        hbox.addWidget(lbl_pie_32)

        wgt01 = QWidget()
        wgt01.setLayout(hbox)
        return wgt01

        # 1st radioBox Group
    def g1st_bar(self):
        self.gpboxA = QButtonGroup()
        self.gpboxA.setObjectName("A")
        lbl_1st = QLabel("1st\t")
        font1 = lbl_1st.font()
        font1.setPointSize(12)
        lbl_1st.setFont(font1)

        rBoxA1 = QRadioButton()
        rBoxA1.toggle()
        # self.rBoxA1.toggled.connect(self.update)
        rBoxA2 = QRadioButton()
        rBoxA3 = QRadioButton()
        rBoxA4 = QRadioButton()
        self.gpboxA.addButton(rBoxA1)
        self.gpboxA.setId(rBoxA1, 1)
        self.gpboxA.addButton(rBoxA2)
        self.gpboxA.setId(rBoxA2, 2)
        self.gpboxA.addButton(rBoxA3)
        self.gpboxA.setId(rBoxA3, 3)
        self.gpboxA.addButton(rBoxA4)
        self.gpboxA.setId(rBoxA4, 4)
        self.gpboxA.buttonClicked.connect(self.update)
        hboxA = QHBoxLayout()
        hboxA.addWidget(lbl_1st)
        hboxA.addWidget(rBoxA1)
        hboxA.addWidget(rBoxA2)
        hboxA.addWidget(rBoxA3)
        hboxA.addWidget(rBoxA4)
        wgtA = QWidget()
        wgtA.setLayout(hboxA)
        return wgtA
        # 2nd radioBox Group
    def g2nd_bar(self):
        self.gpboxB = QButtonGroup()
        self.gpboxB.setObjectName("B")
        lbl_2nd = QLabel("2nd\t")
        font1 = lbl_2nd.font()
        font1.setPointSize(12)
        lbl_2nd.setFont(font1)

        rBoxB1 = QRadioButton()
        rBoxB2 = QRadioButton()
        rBoxB2.toggle()
        rBoxB3 = QRadioButton()
        rBoxB4 = QRadioButton()

        hboxB = QHBoxLayout()
        hboxB.addWidget(lbl_2nd)
        hboxB.addWidget(rBoxB1)
        self.gpboxB.addButton(rBoxB1)
        self.gpboxB.setId(rBoxB1, 1)
        hboxB.addWidget(rBoxB2)
        self.gpboxB.addButton(rBoxB2)
        self.gpboxB.setId(rBoxB2, 2)
        hboxB.addWidget(rBoxB3)
        self.gpboxB.addButton(rBoxB3)
        self.gpboxB.setId(rBoxB3, 3)
        hboxB.addWidget(rBoxB4)
        self.gpboxB.addButton(rBoxB4)
        self.gpboxB.setId(rBoxB4, 4)
        self.gpboxB.buttonClicked.connect(self.update)

        wgtB = QWidget()
        wgtB.setLayout(hboxB)
        return wgtB
        # 3rd radioBox Group
    def g3rd_bar(self):
        self.gpboxC = QButtonGroup()
        self.gpboxC.setObjectName("C")
        lbl_3rd = QLabel("3rd\t")
        font1 = lbl_3rd.font()
        font1.setPointSize(12)
        lbl_3rd.setFont(font1)

        rBoxC1 = QRadioButton()
        rBoxC2 = QRadioButton()
        rBoxC3 = QRadioButton()
        rBoxC3.toggle()
        rBoxC4 = QRadioButton()

        hboxC = QHBoxLayout()
        hboxC.addWidget(lbl_3rd)
        hboxC.addWidget(rBoxC1)
        self.gpboxC.addButton(rBoxC1)
        self.gpboxC.setId(rBoxC1, 1)
        hboxC.addWidget(rBoxC2)
        self.gpboxC.addButton(rBoxC2)
        self.gpboxC.setId(rBoxC2, 2)
        hboxC.addWidget(rBoxC3)
        self.gpboxC.addButton(rBoxC3)
        self.gpboxC.setId(rBoxC3, 3)
        hboxC.addWidget(rBoxC4)
        self.gpboxC.addButton(rBoxC4)
        self.gpboxC.setId(rBoxC4, 4)
        self.gpboxC.buttonClicked.connect(self.update)
        wgtC = QWidget()
        wgtC.setLayout(hboxC)
        return wgtC
        # 4th radioBox Group
    def g4th_bar(self):
        self.gpboxD = QButtonGroup()
        self.gpboxD.setObjectName("D")
        lbl_4th = QLabel("4th\t")
        font1 = lbl_4th.font()
        font1.setPointSize(12)
        lbl_4th.setFont(font1)

        rBoxD1 = QRadioButton()
        rBoxD2 = QRadioButton()
        rBoxD3 = QRadioButton()
        rBoxD4 = QRadioButton()
        rBoxD4.toggle()

        hboxD = QHBoxLayout()
        hboxD.addWidget(lbl_4th)
        hboxD.addWidget(rBoxD1)
        self.gpboxD.addButton(rBoxD1)
        self.gpboxD.setId(rBoxD1, 1)
        hboxD.addWidget(rBoxD2)
        self.gpboxD.addButton(rBoxD2)
        self.gpboxD.setId(rBoxD2, 2)
        hboxD.addWidget(rBoxD3)
        self.gpboxD.addButton(rBoxD3)
        self.gpboxD.setId(rBoxD3, 3)
        hboxD.addWidget(rBoxD4)
        self.gpboxD.addButton(rBoxD4)
        self.gpboxD.setId(rBoxD4, 4)
        self.gpboxD.buttonClicked.connect(self.update)
        wgtD = QWidget()
        wgtD.setLayout(hboxD)
        return wgtD
    def update(self, button):
        # rb = self.gpboxA.checkedId()
        self.controller.set_sort(button.group().objectName(),button.group().checkedId())
        print(button.group().objectName())
        print(button.group().checkedId())
        # print(rb.senderSignalIndex())
    def on_cb_phase_Activated(self, i):
        self.controller.set_phase(i)



