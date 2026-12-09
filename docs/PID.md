# PID/DAQ Controllers 

## General Description
PID/DAQ controller aims at providing easy access simulataniously at precise voltage acquisitions and to provide arbitrary voltages for laboratory applications such as PID loop, electronic data acquisition... It is composed by an M5Stack Core/M5Stick plus2, a VMeter unit and a DAC2. For further technical hardware information look into the documentation in the QBeeT repository.

## Python Functions

```
ReadVoltage()
```

This function read the voltage from the VMeter unit.

```
SetVoltage(Value)
```

This function sets the voltage of the DAC2 unit. By default is set to work on channel 0.

```
SetVoltageRange(Range)
```

This function sets the voltage range of the DAC2 unit

```
SetRate(Sampling)            
```

This function sets the sampling rate of the VMeter unit

```
SetP(Value)
```

This function sets the internal P (proportional) value of the PID controller

```
SetI(Value)
```

This function sets the internal I (integral) value of the PID controller

```
SetD(Value)
```

This function sets the internal D (derivative) value of the PID controller

```
SetSetPoint(Value)
```

This function sets the internal setpoint value of the PID controller

```
SetOffset(Value)
```

This function sets the internal offset value of the PID controller

```
SetHighLimit(Value)
```

This function sets the high limit value of the PID controller over which the feedback loop fall out of lock.

```
SetLowLimit(Value)
```

This function sets the low limit value of the PID controller below which the feedback loop fall out of lock.

```
SetPID(P, I, D, SetPoint, Offset)
```

This function sets all the PID loop parameters.


```
StartPID()
```

This function starts the PID loop.

## Example

In this example, a PID controller is set and the feedback loop started.

```
import Devices.QHive as QH
import Devices.PIDClass as PIDClass
import time

MACAddress = "24:58:7C:E9:38:34"
AP = QH.QHive("COM3")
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
```