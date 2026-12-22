import QHive.Devices.QHive as QH
import QHive.Devices.MotorClass as MC
import time

MACAddress = "MACADDRESS"
AP = QH.QHive("COM6")
time.sleep(0.1)

AP.RegQBT(1, MACAddress)
time.sleep(0.5)

MotorCntr = MC.MotorClass(AP, MACAddress, 1)
MotorCntr.SetOutput("Motor0", 0.0)
MotorCntr.SetOutput("Motor1", 0.0)

MotorCntr.SetMode("Motor0", 2.0)
MotorCntr.SetMode("Motor1", 2.0)
MotorCntr.SetOutput("Motor0", 1.0)
MotorCntr.SetOutput("Motor1", 1.0)
while(True):
    #print(MotorCntr.GetPositions())
    MotorCntr.MoveTo("Motor0", 0.0)
    MotorCntr.MoveTo("Motor0", 10000.0)

    MotorCntr.MoveTo("Motor1", 0.0)
    MotorCntr.MoveTo("Motor1", 10000.0)
