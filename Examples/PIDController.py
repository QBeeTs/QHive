import QHive.Devices.QHive as QH
import QHive.Devices.PIDClass as PIDClass
import time

MACAddress = "MACADDRESS"
AP = QH.QHive("COM6")
Value = 0.0

AP.RegQBT(1, MACAddress)
time.sleep(0.1)

PID = PIDClass.PIDClass(AP, MACAddress, 1)
PID.SetRate(128.0)

PID.SetVoltage(1000.0)
time.sleep(0.1)
print(PID.ReadVoltage())
time.sleep(0.1)

PID.SetPID(P = 0.05, I = 0.1, D = 0.0, SetPoint = 500.0, Offset= 1000.0)
time.sleep(0.1)
PID.StartPID(1.0)
time.sleep(0.1)