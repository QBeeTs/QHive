
class WateringClass():
    def __init__(self, QHive, MACAddress, QBTNum):
        self.QHive = QHive
        self.MACAddress = MACAddress
        self.QBTNum = QBTNum

    def DetectWater(self):
        return self.QHive.SendCommand("DetWat", self.QBTNum, 1.0, "N")

    def EnableFlow(self, State):
        if State == "ON":
            return self.QHive.SendCommand("FlowEn", self.QBTNum, 1.0, "N")
        elif State == "OFF":
            return self.QHive.SendCommand("FlowEn", self.QBTNum, 0.0, "N")