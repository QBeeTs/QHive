from QHive.Devices.DeviceClass import DeviceClass

class WateringClass(DeviceClass):
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        super().__init__(QHive, MACAddress, QBTNum, Mode)

    def DetectWater(self):
        return self.QHive.SendCommand("DetWat", self.QBTNum, 1.0, "N")

    def EnableFlow(self, State):
        if State == "ON":
            return self.QHive.SendCommand("FlowEn", self.QBTNum, 1.0, "N")
        elif State == "OFF":
            return self.QHive.SendCommand("FlowEn", self.QBTNum, 0.0, "N")