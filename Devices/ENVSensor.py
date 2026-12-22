from QHive.Devices.DeviceClass import DeviceClass

class ENVClass(DeviceClass):
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        super().__init__(QHive, MACAddress, QBTNum, Mode)

    def GetTemperature(self):
        return self.QHive.SendCommand("GetT", self.QBTNum, 1.0, "N")["VF"]

    def GetAverageTemperature(self, Samples):
        return self.QHive.SendCommand("GetTM", self.QBTNum, Samples, "N")["VF"]

    def GetHumidity(self):
        return self.QHive.SendCommand("GetH", self.QBTNum, 1.0, "N")["VF"]
    
    def GetAverageHumidity(self, Samples):
        return self.QHive.SendCommand("GetHM", self.QBTNum, Samples, "N")["VF"]

    def GetPressure(self):
        return self.QHive.SendCommand("GetP", self.QBTNum, 1.0, "N")["VF"]

    def GetAveragePressure(self, Samples):
        return self.QHive.SendCommand("GetPM", self.QBTNum, Samples, "N")["VF"]
