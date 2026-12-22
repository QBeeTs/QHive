import QHive.Devices.QHive as QH
import QHive.Devices.PPSClass as PPSClass
import QHive.Devices.ENVSensor as ENVClass
import QHive.Utilities.Stabilizer as Stabilizer

import time
import numpy as np
import pandas as pd
AP = QH.QHive("COM6")


MACAddrENV = "MACADDRESS0"
MACAddrPPS = "MACADDRESS1"

Value = 0.0

AP.RegQBT(0, MACAddrENV)
AP.RegQBT(1, MACAddrPPS)

#AP.RegisterWBT(1, MACAddress2, Value = 1.0)
time.sleep(0.1)

ENV = ENVClass.ENVClass(AP, MACAddrENV, 0)
PPS = PPSClass.PPSClass(AP, MACAddrPPS, 1)
print(PPS.SetEnable("OFF"))

def GetTempDelay():
    Temperature = ENV.GetAverageTemperature(50)
    Current = PPS.GetCurrent()["VF"]
    time.sleep(1)
    Voltage = PPS.GetVoltage()["VF"]
    time.sleep(1)
    DataDict = {"Temperature": [Temperature], "Current": [Current], "Voltage": [Voltage]}
    DataDF = pd.DataFrame.from_dict(DataDict)
    print(Temperature)
    time.sleep(5)
    DataDF.to_csv('PIDLog.csv', mode='a', header=False)    
    return Temperature

Iter = 0.0
Start = time.time()
#while (time.time()-Start < 60):

P = -1.0
I = 0.025
Integral = 0

#PID = Stabilizer.Stabilizer(PPS.SetVoltage, ENV.GetTemperature)
PID = Stabilizer.Stabilizer(PPS.SetVoltage, GetTempDelay)
print(PPS.SetEnable("OFF"))
PPS.SetVLimit(12.0)
PPS.SetCurrLimit(1.3)


print(PPS.SetEnable("ON"))
print(PPS.SetVoltage(0.0))
print(PPS.SetCurrent(1.2))



Temperature = ENV.GetAverageTemperature(50)
print(Temperature)
Current = PPS.GetCurrent()["VF"]
Voltage = PPS.GetVoltage()["VF"]
DataDict = {"Temperature": [Temperature], "Current": [Current], "Voltage": [Voltage]}
DataDF = pd.DataFrame.from_dict(DataDict)
DataDF.to_csv('PIDLog.csv')    

PID.Stabilize({"Value": [0, 12]}, P, I, 0.0, 23.0)

