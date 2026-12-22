import QHive.Devices.QHive as QH
import QHive.Devices.DACClass as DACClass
import time

MACAddress = "MACADDRESS"
AP = QH.QHive("COM6")
time.sleep(0.1)

AP.RegQBT(1, MACAddress)
time.sleep(0.5)

DAC = DACClass.DACClass(AP, MACAddress, 1)

Value = 0.0
Test = 0

while(True):
    time.sleep(0.5)
    if Value == 0.0:
        Value = 1.0
        DAC.SetVoltage(0, 1000)
        DAC.SetVoltage(1, 1000)
        continue
    elif Value == 1.0:
        Value = 0.0
        DAC.SetVoltage(0, 500)
        DAC.SetVoltage(1, 500)
    Test = Test+1
    print(Test)

