import QHive.Devices.QHive as QH
import QHive.Devices.PPSClass as PPSClass
import time

MACAddress = "MACADDRESS"
AP = QH.QHive("COM6")
time.sleep(0.1)

AP.RegQBT(1, MACAddress)
time.sleep(0.5)


PPS = PPSClass(AP, MACAddress, 1)

PPS.SetEnable("OFF")
PPS.SetVLimit(13.0)
PPS.SetCurrLimit(5.0)

PPS.SetVoltage(12.0)
time.sleep(0.5)
PPS.SetCurrent(4.0)
time.sleep(0.5)
PPS.SetEnable("ON")
print(PPS.GetVoltage())
time.sleep(0.5)
print(PPS.GetCurrent())
time.sleep(0.5)
PPS.SetEnable("OFF")