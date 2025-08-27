import os, serial.tools.list_ports, serial  #pip intall pyserial
class uart_sender():
    def __init__(self):
        self.init()
    def init(self):
        self.target = None
        self.speed = 115200
        self.timeout = 1
        # ser = serial.Serial(self.target, self.speed)
        # data = "S110004096E"
        # ser.write(bytearray(data,'ascii'))
    def set_data(self, index, list_graylvl, continuous, mode):
        glvl = ["0","0","0","0"]
        continu = None
        if (index < 0) or (index > 4) or (continuous < 0) or (continuous > 4096):
            print("fail")
            return 1
        for i in range(4):
            glvl[i] = format(list_graylvl[i], '03')
        continu = format(continuous, '04')
        data = "S"+str(index) + glvl[0] + glvl[1] + glvl[2] + glvl[3] + str(continu)+"E"
        # print(data)
        if mode == 0:
            data = "Ss00004095E"
        return data
    def send_data(self, data):
        rslt = 0
        # case : no select target port
        if (self.target == None) or (self.target == []):
            print("***** Select the target Port!!! *****")
            return 1
        try:
            ser = serial.Serial(port=self.target, baudrate=self.speed, timeout=self.timeout)
            ser.close()
            ser.open()
            try:
                ser.write(bytearray(data, 'ascii'))
                print("Send Data : " + data)
                res = ser.readline()
                ack = str(res).lstrip('b\'').rstrip('\'')
                print(ack)
                if ack == 'OK':
                    rslt = 0
                    print("Done")
                else:
                    ser.write(bytearray(data, 'ascii'))
                    print("Send Data : " + data)
                    res = ser.readline()
                    ack = str(res).lstrip('b\'').rstrip('\'')
                    if ack == 'OK':
                        rslt = 0
                        print("Done")
                    else:
                        rslt = 1
                        print("Fail")
            except serial.SerialTimeoutException:
                print("*** timeout ***")
            ser.close()

        except serial.SerialException:
            print("Fail. Please reconnect DriverBoard")
            rslt = 1
        return rslt
    def set_target(self, tgt):
        # ser = serial.Serial(self.target, self.speed, timeout=self.timeout)
        # ser.close()
        # ser.open()
        # res = ser.readline()
        # print(str(res))
        # ser.close()
        self.target = tgt
