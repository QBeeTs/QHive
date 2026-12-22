import QHive.Devices.QHive as QH
import QHive.Devices.PIDClass as PIDClass
import QHive.Devices.IMUClass as IMUClass
import QHive.Devices.ENVSensor as ENVClass

import time
AP = QH.QHive("COM6")

MACAddress1 = "MACADDRESS1"
MACAddress0 = "MACADDRESS0"

Value = 0.0

AP.RegQBT(0, MACAddress0)
#AP.RegisterWBT(1, MACAddress2, Value = 1.0)
time.sleep(1.0)

AP.RegQBT(1, MACAddress1)
time.sleep(0.1)

ENV = ENVClass.ENVClass(AP, MACAddress0, 0)
print("ENV Connected")
PID = PIDClass.PIDClass(AP, MACAddress1, 1)
print("PID Connected")
Iter = 0.0
Start = time.time()
#while (time.time()-Start < 60):
while (True):

    #print(AP.SendCommand("Identify", "LC", 1, "1"))

    print("Iteraction " + str(Iter))
    print("SetP: " + str(PID.SetP(1.0)))
    time.sleep(0.1)
    print("SetI: " + str(PID.SetI(0.0)))
    time.sleep(0.1)
    print("Temperature: " + str(ENV.GetTemperature()))
