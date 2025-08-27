from source.Model.mainModel import DataModel
from source.View.mainView import MainView
import os, serial.tools.list_ports, serial  #pip intall pyserial
from PySide6.QtGui import QPainter, QPixmap, QPen, QColor, QBrush
from PySide6.QtCore import Qt, QRect
from source.Control.uart_sender import uart_sender
class MainController():
    def __init__(self):
        self.model = DataModel()
        self.view = MainView(self)
        self.sender = uart_sender()
        self.get_pattern()
        # self.get_pattern()
    #     self.init()
    # def init(self):
    #     self.xq = QPixmap(0,0)
    def get_height(self):
        return self.model.get_uiHeight()
    def get_width(self):
        return self.model.get_uiWidth()
    def show_main_view(self):
        self.view.show()
    def get_data_from_model(self):
        return self.model.get_data()
    def search_port(self):
        ports = serial.tools.list_ports.comports()
        tgt_list = []
        for port in ports:
            tgt_list.append(port.name)
        print(tgt_list)
        self.model.set_port_list(tgt_list)
        self.view.update_portList(self.model.get_port_list())
        self.model.set_tgt_port(tgt_list[0])
    def set_port(self, tgt_index):
        self.model.set_tgt_port(self.model.get_port_list()[tgt_index])
        print(self.model.get_tgt_port())
        ser = serial.Serial(self.model.get_tgt_port())
        self.connected()
        print(ser.portstr)
        ser.write("test".encode())
        ser.close()
        self.disconnected()
    def connected(self):
        self.model.set_connect_state(1)
        self.view.update_state(self.model.get_connect_state())
    def disconnected(self):
        self.model.set_connect_state(0)
        self.view.update_state(self.model.get_connect_state())
    def update_state(self):
        self.view.update_state(self.model.get_connect_state())
    def store_to_DBs(self):
        if self.model.get_tgt_port() == None:
            self.view.warning_select_tgt()
            return 0
        self.view.update_state(1)
        self.sender.set_target(self.model.get_tgt_port())  # set Target Port
        mode = self.model.get_mode()
        phase = self.model.get_phase()
        glvl_list = self.model.get_pie_lv()
        sortingNum = self.model.get_sort()
        sortGlvl  = [0,0,0,0]
        sortGlvl[0] = eval('glvl_list.pie_' + sortingNum[:1])
        sortGlvl[1] = eval('glvl_list.pie_' + sortingNum[1:2])
        sortGlvl[2] = eval('glvl_list.pie_' + sortingNum[2:3])
        sortGlvl[3] = eval('glvl_list.pie_' + sortingNum[3:])
        print(sortGlvl)
        step = self.model.get_step()
        data = self.sender.set_data(phase, sortGlvl, step, mode)
        ack = self.sender.send_data(data)
        if ack == 0:
            self.view.successed()
        else:
            self.view.fail()
        self.view.le_width_update(str(step))
        self.view.update_state(0)
    def get_pattern(self):
        pixmap = QPixmap(self.model.get_uiWidth(), self.model.get_uiHeight())
        painter = QPainter(pixmap)
        step = self.model.get_step()
        gray_lvl = self.model.get_pre_pie_lv()
        phase = self.model.get_phase()
        sortingNum = self.model.get_sort()
        sortGlvl = [0,0,0,0]
        sortGlvl[0] = eval('gray_lvl.pie_' + sortingNum[:1])
        sortGlvl[1] = eval('gray_lvl.pie_' + sortingNum[1:2])
        sortGlvl[2] = eval('gray_lvl.pie_' + sortingNum[2:3])
        sortGlvl[3] = eval('gray_lvl.pie_' + sortingNum[3:4])
        print("***"+sortingNum[2:3])
        for i in range(0, self.model.get_uiHeight(), step):
            rect = QRect(0, i, self.model.get_uiWidth(), step)
            pie_lvl = int(i / step) % phase
            lv = sortGlvl[pie_lvl]
            painter.fillRect(rect, QColor(self.rgb_to_hex(lv, lv, lv)))
        painter.end()
        self.view.set_pattern(pixmap)
    def rgb_to_hex(self, r, g, b):
        rslt = '#' + hex(r)[2:].zfill(2) + hex(g)[2:].zfill(2) + hex(b)[2:].zfill(2)
        return rslt
    def set_pie_lvl(self, data):
        self.model.set_pie_lv(data)
        print(self.model.get_pie_lv())
        self.get_pattern()
    def set_width(self, data):
        self.model.set_step(data)
        print(self.model.get_step())
        self.get_pattern()
    def set_sort(self, place, pie):
        sort = self.model.get_sort()
        value = str(pie)
        if place == 'A':
            sort = value + sort[1:]
        elif place == 'B':
            sort = sort[:1] + value + sort[2:]
        elif place == 'C':
            sort = sort[:2] + value + sort[3:]
        elif place == 'D':
            sort = sort[:3] + value
        self.model.set_sort(sort)
        print(sort)
        self.get_pattern()
    def set_phase(self, i):
        self.model.set_phase(i + 1)
        self.get_pattern()
    def set_Mode(self, mode_id):
        self.model.set_mode(mode_id)
