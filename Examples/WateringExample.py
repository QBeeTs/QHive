import QHive.Devices.QHive as QH
import QHive.Devices.WateringClass as Watering
import time

MACAddress = "MACADDRESS"
AP = QH.QHive("COM6")
time.sleep(0.1)

AP.RegQBT(1, MACAddress)
time.sleep(0.5)

WU = Watering.WateringClass(AP, MACAddress, 1)

SoilMoisture = WU.DetectWater()

if SoilMoisture < 0.1:
    WU.EnableFlow("ON")
    time.sleep(0.5)
    WU.EnableFlow("OFF")

