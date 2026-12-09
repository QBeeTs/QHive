import time

class VoltMeterClass():
    def __init__(self, QHive, MACAddress, QBTNum):
        self.QHive = QHive
        self.MACAddress = MACAddress
        self.QBTNum = QBTNum

    def ReadVoltage(self):
        return self.QHive.SendCommand("ReadVolt", self.QBTNum, 1.0, "N")

    def SetRate(self, Sampling):
        return self.QHive.SendCommand("SetRate", self.QBTNum, Sampling, "N")
