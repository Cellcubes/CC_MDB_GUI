from PySide6.QtCore import Qt


from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QMainWindow,
    QHBoxLayout,
    QSizePolicy,
    QMessageBox
)

from source.View.Liner import QHLine
from source.View.portListView import portListView
from source.View.previewView import previewView
from source.View.userSettingView import userSetView
from source.View.sequenceView import sequenceView
class MainView(QMainWindow):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()

    def initUI(self):
        self.setWindowTitle('MDB_GUI')
        # self.setWindowIcon(QIcon('../../resource/logo.ico'))
        h = self.controller.get_height()
        w = self.controller.get_width()
        self.setGeometry(200, 200, 200+w, 200+h)

        self.plV = portListView(self.controller)
        self.pV = previewView(self.controller)
        self.uV = userSetView(self.controller)
        self.sV = sequenceView(self.controller)
        hbox = QHBoxLayout()
        hbox.addWidget(self.pV)
        hbox.addWidget(self.uV)
        hbox.addWidget(self.sV)
        wgt00 = QWidget()
        wgt00.setLayout(hbox)

        vbox = QVBoxLayout()
        vbox.addWidget(self.plV)
        vbox.addWidget(wgt00)

        widget = QWidget()
        widget.setLayout(vbox)

        self.setCentralWidget(widget)
    def search_port(self):
        self.controller.search_port()
    def update_portList(self, data):
        self.plV.update_port(data)
    def set_port(self, i):
        self.controller.set_port(i)
    def update_state(self, state):
        self.plV.update_state(state)
    def store_to_DBs(self):
        self.controller.store_to_DBs()
    def get_pattern(self):
        self.controller.get_pattern()
    def set_pattern(self, data2):
        self.pV.set_pattern(data2)
    def set_pie_lvl(self, data):
        self.controller.set_pie_lvl(data)
    def set_width(self, data):
        self.controller.set_width(data)
    def set_sort(self, place, pie):
        self.controller.set_sort(place, pie)
    def set_phase(self, i):
        self.controller.set_phase(i)
    def le_width_update(self, data):
        self.uV.le_width_update(data)
    def warning_select_tgt(self):
        sTmsgBox = QMessageBox()
        sTmsgBox.setWindowTitle("Select Port")
        sTmsgBox.setIcon(QMessageBox.Warning)
        sTmsgBox.setText("Please select the Target Port")
        sTmsgBox.setStandardButtons(QMessageBox.Cancel)
        sTmsgBox.setDefaultButton(QMessageBox.Cancel)
        sTmsgBox.exec()
    def successed(self):
        sMsgBox = QMessageBox()
        sMsgBox.setWindowTitle("Success!!")
        sMsgBox.setIcon(QMessageBox.NoIcon)
        sMsgBox.setText("Pattern update Success!!")
        sMsgBox.setStandardButtons(QMessageBox.Cancel)
        sMsgBox.setDefaultButton(QMessageBox.Cancel)
        sMsgBox.exec()
    def fail(self):
        fMsgBox = QMessageBox()
        fMsgBox.setWindowTitle("Fail!!")
        fMsgBox.setIcon(QMessageBox.Critical)
        fMsgBox.setText("Please try again...")
        fMsgBox.setInformativeText("Check connection DrvierBoard")
        fMsgBox.setStandardButtons(QMessageBox.Cancel)
        fMsgBox.setDefaultButton(QMessageBox.Cancel)
        fMsgBox.exec()