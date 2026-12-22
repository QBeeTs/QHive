from QHive.Devices.DeviceClass import DeviceClass

class PPSClass(DeviceClass):
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        super().__init__(QHive, MACAddress, QBTNum, Mode)

    def GetEnable(self):
        return self.QHive.SendCommand("GetEn", self.QBTNum, 1.0, "N")
   
    def SetEnable(self, Value):
        if Value == "ON":
            return self.QHive.SendCommand("SetEn", self.QBTNum, 1.0, "N")
        elif Value == "OFF":
            return self.QHive.SendCommand("SetEn", self.QBTNum, 0.0, "N")

    def GetCurrent(self):
        return self.QHive.SendCommand("GetCurr", self.QBTNum, 1.0, "N")

    def SetCurrent(self, Value):
        return self.QHive.SendCommand("SetCurr", self.QBTNum, Value, "N")

    def GetVoltage(self):
        return self.QHive.SendCommand("GetV", self.QBTNum, 1.0, "N") 
   
    def SetVoltage(self, Value):
        return self.QHive.SendCommand("SetV", self.QBTNum, Value, "N")

    def SetVLimit(self, VLim):
        return self.QHive.SendCommand("SetVLim", self.QBTNum, VLim, "N")

    def SetCurrLimit(self, ILim):
        return self.QHive.SendCommand("SetCurrLim", self.QBTNum, ILim, "N")

