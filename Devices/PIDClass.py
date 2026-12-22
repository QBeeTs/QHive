from QHive.Devices.DeviceClass import DeviceClass

class PIDClass(DeviceClass):
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        super().__init__(QHive, MACAddress, QBTNum, Mode)

    def ReadVoltage(self):
        return self.QHive.SendCommand("ReadVolt", self.QBTNum, 1.0, "N")

    def SetVoltage(self, Value):
        return self.QHive.SendCommand("SetVolt", self.QBTNum, Value, "N")

    def SetVoltageRange(self, Range):
        if (Range == "5V"):
            return self.QHive.SendCommand("SetRange", self.QBTNum, 5.0, "N")
        elif (Range == "10V"):
            return self.QHive.SendCommand("SetRange", self.QBTNum, 10.0, "N")

    def SetRate(self, Sampling):            
        return self.QHive.SendCommand("SetRate", self.QBTNum, Sampling, "N")

    def SetP(self, Value):
        return self.QHive.SendCommand("SetP", self.QBTNum, Value, "N")

    def SetI(self, Value):
        return self.QHive.SendCommand("SetI", self.QBTNum, Value, "N")

    def SetD(self, Value):
        return self.QHive.SendCommand("SetD", self.QBTNum, Value, "N")

    def SetSetPoint(self, Value):
        return self.QHive.SendCommand("SetSP", self.QBTNum, Value, "N")

    def SetOffset(self, Value):
        return self.QHive.SendCommand("SetOS", self.QBTNum, Value, "N")

    def SetHighLimit(self, Value):
        return self.QHive.SendCommand("SetHL", self.QBTNum, Value, "N")

    def SetLowLimit(self, Value):
        return self.QHive.SendCommand("SetLL", self.QBTNum, Value, "N")

    def SetPID(self, P, I, D, SetPoint, Offset):
        self.SetP(P)
        self.SetI(I)
        self.SetD(D)
        self.SetSetPoint(SetPoint)
        self.SetOffset(Offset) 

    def StartPID(self):
        return self.QHive.SendCommand("StartPID", self.QBTNum, 1.0, "N")


