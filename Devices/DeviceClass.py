class DeviceClass():
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        self.QHive = QHive
        self.MACAddress = MACAddress
        self.QBTNum = QBTNum
        self.Mode = Mode
        if Mode != False:
            self.InitializeMode(Mode)

    def InitializeMode(self, Mode):
        self.QHive.SendCommand("Init", self.QBTNum, 0, Mode)["VF"]