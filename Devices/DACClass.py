from QHive.Devices.DeviceClass import DeviceClass

class DACClass(DeviceClass):
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        super().__init__(QHive, MACAddress, QBTNum, Mode)

    def SetVoltage(self, Channel, Value):
        if Channel == 0:
            return self.QHive.SendCommand("SetVolt0", self.QBTNum, Value, "N")
        elif Channel == 1:
            return self.QHive.SendCommand("SetVolt1", self.QBTNum, Value, "N")
 
    def SetVoltages(self, Values):
        Command1 = self.QHive.SendCommand("SetVolt0", self.QBTNum, Values[0], "N")
        Command2 = self.QHive.SendCommand("SetVolt1", self.QBTNum, Values[0], "N")
        return Command1, Command2

    def SetVoltageRange(self, Range):
        if (Range == "5V"):
            Command = self.QHive.SendCommand("SetRange", self.QBTNum, 5.0, "N")
        elif (Range == "10V"):
            Command = self.QHive.SendCommand("SetRange", self.QBTNum, 10.0, "N")
        return Command
