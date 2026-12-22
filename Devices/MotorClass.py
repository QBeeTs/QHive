from QHive.Devices.DeviceClass import DeviceClass

class MotorClass(DeviceClass):
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        super().__init__(QHive, MACAddress, QBTNum, Mode)

    def GetPosition(self, Device):
        if Device == "Motor0":
            return self.QHive.SendCommand("GetPos0", self.QBTNum, 0.0, "N")
        elif Device == "Motor1":
            return self.QHive.SendCommand("GetPos1", self.QBTNum, 0.0, "N")

    
    def SetOutput(self, Device, State):
        if Device == "Motor0":
            return self.QHive.SendCommand("GetOP0", self.QBTNum, State, "N")
        elif Device == "Motor1":            
            return self.QHive.SendCommand("GetOP1", self.QBTNum, State, "N")
        
    def SetCurrent(self, Device, Current):
        if Device == "Motor0":
            return self.QHive.SendCommand("SetCur0", self.QBTNum, Current, "N")
        elif Device == "Motor1":
            return self.QHive.SendCommand("SetCur1", self.QBTNum, Current, "N")

    def GetPositions(self):
        Pos0 = self.GetPosition("Motor0")
        Pos1 = self.GetPosition("Motor1")
        return Pos0, Pos1

    def MoveTo(self, Device, Position):
        if Device == "Motor0":
            return self.QHive.SendCommand("MoveTo0", self.QBTNum, Position, "N")
        elif Device == "Motor1":
            return self.QHive.SendCommand("MoveTo1", self.QBTNum, Position, "N")
        
    def MoveRelatively(self, Device, Angle):
        if Device == "Motor0":
            Value = self.GetPosition("Motor0")["VF"]
            return self.QHive.SendCommand("MoveTo0", self.QBTNum, Value+Angle, "N")
        elif Device == "Motor1":
            Value = self.GetPosition("Motor1")["VF"]      
            return self.QHive.SendCommand("MoveTo1", self.QBTNum, Value+Angle, "N")


    def SetMode(self, Device, Mode):
        if Device == "Motor0":
            return self.QHive.SendCommand("SetMode0", self.QBTNum, Mode, "N")
        elif Device == "Motor1":
            return self.QHive.SendCommand("SetMode1", self.QBTNum, Mode, "N")
            

