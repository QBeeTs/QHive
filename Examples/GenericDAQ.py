import QHive.Devices.QHive as QH
import QHive.Devices.PIDClass as PIDClass
import time

MACAddress = "MACADDRESS"
AP = QH.QHive("COM6")
Value = 0.0

AP.RegQBT(1, MACAddress)
time.sleep(0.1)

PID = PIDClass.PIDClass(AP, MACAddress, 1)

while(True):
    PID.SetVoltage(52.0)
    print(PID.ReadVoltage())

