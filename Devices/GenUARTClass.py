from QHive.Devices.DeviceClass import DeviceClass

class GenUARTClass(DeviceClass):
    def __init__(self, QHive, MACAddress, QBTNum, Mode = False):
        super().__init__(QHive, MACAddress, QBTNum, Mode)

