# Dual Motor controller

## General Description
The dual motor controller aims at providing easy access at dual motor (RollerCAN) configuration for controlling mobile components in your experiment. It is composed by an M5Stack Core/stick and two RollerCAN units connected via a GroveHub. For further technical hardware information look into the documentation in the QBeeT repository. 

## Python Functions

```
GetPosition(Device)
```

This function gets the position of a specific motor. Device could be chosen between Motor0 or Motor1

```    
SetOutput(Device, State):
```     

This function activates or deactivates a specific motor. Device could be chosen between Motor0 or Motor1

```
SetCurrent(Device, Current):
```

This function sets the current of a specific motor. Device could be chosen between Motor0 or Motor1

```
GetPositions():
```

This function gets the position of both motors.

```
MoveTo(Device, Position):
```

This function moves the position of a specific motor. Device could be chosen between Motor0 or Motor1 and the position is encoded in the magnetic encoder.

```
MoveRelatively(Device, Angle):
```

This function moves relatively the position of a specific motor. Device could be chosen between Motor0 or Motor1 and the Angle is encoded in the magnetic encoder respectively to the current one.


```
SetMode(Device, Mode):
```            

This function sets the control mode of a specific motor. Device could be chosen between Motor0 or Motor1, the Mode could be 1.0 (Speed mode), 2.0 (Position mode), 3.0 (Current Mode) or 4.0 (Encoder mode)



## Example

In this example a dual motor system is initialized and the motors are moving back and forth one at the time

```
import Devices.QHive as QH
import Devices.MotorClass as MC
import time

MACAddress = "24:58:7C:E9:39:B4"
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

```