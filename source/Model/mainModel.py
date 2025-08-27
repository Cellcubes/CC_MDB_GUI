class gray_lv:
    pie_1: int = 50
    pie_2: int = 103
    pie_3: int = 154
    pie_4: int = 198

class pre_gray_lv:
    pie_1: int = 0
    pie_2: int = 120
    pie_3: int = 255
    pie_4: int = 150

class DataModel:
    def __init__(self):
        self.uiHheight = 300
        self.uiWidth = 400
        self.data = None
        self.port_list = []
        self.tgt = None
        self.state = 0
        self.step = 1
        self.gray_lv = gray_lv
        self.pre_gray_lv = pre_gray_lv
        self.sort = "1234"
        self.phase = 4
        self.mode = 1
    def set_mode(self, id):
        self.mode = id
    def get_mode(self):
        return self.mode
    def set_uiHeight(self, y):
        self.uiHheight = y
    def get_uiHeight(self):
        return self.uiHheight
    def set_uiWidth(self, x):
        self.uiWidth = x
    def get_uiWidth(self):
        return self.uiWidth
    def set_data(self, data):
        self.data = data
    def get_data(self):
        return self.data
    def set_port_list(self, data):
        self.port_list = data
    def get_port_list(self):
        return self.port_list
    def set_tgt_port(self, data):
        self.tgt = data
    def get_tgt_port(self):
        return self.tgt
    def set_connect_state(self, state):
        self.state = state
    def get_connect_state(self):
        return self.state
    def set_step(self, step):
        self.step = step
    def get_step(self):
        return self.step
    def set_pie_lv(self, data):
       self.gray_lv.pie_1 = data[0]
       self.gray_lv.pie_2 = data[1]
       self.gray_lv.pie_3 = data[2]
       self.gray_lv.pie_4 = data[3]
    def get_pie_lv(self):
        return self.gray_lv
    def get_pre_pie_lv(self):
        return self.pre_gray_lv
    def set_sort(self, data):
        self.sort = data
    def get_sort(self):
        return self.sort
    def set_phase(self, i):
        self.phase = i
    def get_phase(self):
        return self.phase
