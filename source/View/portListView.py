from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QComboBox,
    QPushButton,
    QSizePolicy
)
class portListView(QWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.initUI()
    def initUI(self):
        hbox0 = QHBoxLayout()
        hbox0.addWidget(self.connection_Bar(), 1)
        hbox0.addWidget(self.port_search_bar(), 5)
        hbox0.addWidget(self.button_group(), 2)
        self.setLayout(hbox0)
        self.setSizePolicy(QSizePolicy.Minimum, QSizePolicy.Minimum)

    def port_search_bar(self):
        lbl_Select_Port = QLabel("Select Port")
        lbl_Select_Port.setFixedWidth(100)
        # lbl_Select_Port.setAlignment(Qt.AlignRight)

        self.cb = QComboBox(self)
        self.cb.activated[int].connect(self.on_cb_Activated)
        # self.cb.setFixedWidth(200)

        btn_port_search = QPushButton("🔍")
        font1 = btn_port_search.font()
        font1.setPointSize(14)
        btn_port_search.setFont(font1)
        lbl_Select_Port.setFont(font1)
        self.cb.setFont(font1)
        btn_port_search.setFixedWidth(80)
        btn_port_search.clicked.connect(self.search_port)

        hbox = QHBoxLayout()
        # hbox.addSpacing(2)
        hbox.addWidget(lbl_Select_Port, 1)
        hbox.addWidget(self.cb, 1)
        hbox.addWidget(btn_port_search, 1)

        wgt = QWidget()
        wgt.setLayout(hbox)
        wgt.setSizePolicy(QSizePolicy.Minimum,QSizePolicy.Minimum)
        return wgt
    def on_cb_Activated(self, i):
        self.controller.set_port(i)
    def search_port(self):
        self.controller.search_port()
    def update_port(self, data):
        self.cb.clear()
        for i in data:
            self.cb.addItem(i, userData=i)
    def set_port(self, i):
        self.controller.set_port(i)
    def connection_Bar(self):
        lbl_connect = QLabel("Connect : ")
        # lbl_connect.setAlignment(Qt.AlignRight)

        self.connect_state = QLabel("🔴") #🟢
        # self.connect_state.setAlignment(Qt.AlignLeft)
        font1 = lbl_connect.font()
        font1.setPointSize(14)
        lbl_connect.setFont(font1)
        self.connect_state.setFont(font1)

        hbox1 = QHBoxLayout()
        hbox1.addWidget(lbl_connect, 2)
        hbox1.addWidget(self.connect_state, 1)

        wgt1 = QWidget()
        wgt1.setLayout(hbox1)
        wgt1.setSizePolicy(QSizePolicy.Minimum,QSizePolicy.Minimum)
        return wgt1
    def update_state(self, state):
        if state == 1:
            self.connect_state.setText("🟢")
        else:
            self.connect_state.setText("🔴")
    def button_group(self):
        btn_store = QPushButton("Store")
        font1 = btn_store.font()
        font1.setPointSize(14)
        btn_store.setFont(font1)
        btn_store.clicked.connect(self.on_store_Activated)

        hbox2 = QHBoxLayout()
        hbox2.addWidget(btn_store)

        wgt2 = QWidget()
        wgt2.setLayout(hbox2)
        wgt2.setSizePolicy(QSizePolicy.Minimum,QSizePolicy.Minimum)
        return wgt2
    def on_store_Activated(self):
        self.controller.store_to_DBs()
