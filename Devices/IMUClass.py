from QHive.Devices.DeviceClass import DeviceClass

class IMUClass(DeviceClass):
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        super().__init__(QHive, MACAddress, QBTNum, Mode)

    def GetAccel(self, Axis):
        if Axis == "X":
            return self.QHive.SendCommand("GetAccX", self.QBTNum, 1.0, "N")                        
        elif Axis == "Y":
            return self.QHive.SendCommand("GetAccY", self.QBTNum, 1.0, "N")
        elif Axis == "Z":
            return self.QHive.SendCommand("GetAccZ", self.QBTNum, 1.0, "N")

    def GetGyro(self, Axis):
        if Axis == "X":
            return self.QHive.SendCommand("GetGyroX", self.QBTNum, 1.0, "N")
        elif Axis == "Y":
            return self.QHive.SendCommand("GetGyroY", self.QBTNum, 1.0, "N")
        elif Axis == "Z":
            return self.QHive.SendCommand("GetGyroZ", self.QBTNum, 1.0, "N")


