from QHive.Devices.DeviceClass import DeviceClass

class VoltMeterClass(DeviceClass):
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        super().__init__(QHive, MACAddress, QBTNum, Mode)

    def ReadVoltage(self):
        return self.QHive.SendCommand("ReadVolt", self.QBTNum, 1.0, "N")

    def SetRate(self, Sampling):
        return self.QHive.SendCommand("SetRate", self.QBTNum, Sampling, "N")
