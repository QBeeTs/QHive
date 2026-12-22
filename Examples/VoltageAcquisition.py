import QHive.Devices.QHive as QH
import QHive.Devices.VoltMeterClass as VoltMeterClass
import time

MACAddress = "MACADDRESS"
AP = QH.QHive("COM6")
time.sleep(0.1)

AP.RegQBT(1, MACAddress, Value = 1.0)
time.sleep(0.1)

VM = VoltMeterClass(AP, MACAddress, 1)

while(True):
    VM.ReadVoltage()