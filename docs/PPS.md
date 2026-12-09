# Programmable Power Supply (PPS)

## General Description
PPS aims at providing easy access at a stable, reprogrammable, single-channel, voltage and current source and multimeter for lab application. It is composed by an M5Stack Core and a PPS Module. For further technical hardware information look into the documentation in the QBeeT repository. 

## Python Functions

```
SetEnable()
```

This function enables the Voltage/Current of the PPS unit.

```
GetEnable()
```

This function gets if the PPS voltage/current is enabled.


```
GetVoltage()
```

This function gets the voltage supplied by the PPS unit.


```
GetCurrent()
```

This function gets the current supplied by the PPS unit.

```
SetVoltage(Value)
```

This function sets the voltage supplied by the PPS unit.


```
SetCurrent(Value)
```

This function sets the current supplied by the PPS unit.

```
SetVLimit(Value)
```

This function sets the voltage limit in case the PPS is current driven.

```
SetCurrLimit(Value)
```

This function sets the current limit in case the PPS is voltage driven.


## Example

In this example, the PPS controller is set for 12 V and the parameter of the system are retrieved.


```
import Devices.QHive as QH
import Devices.PPSClass as PPSClass
import time

MACAddress = "30:ED:A0:0A:F9:84"
AP = QH.QHive("COM16")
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
```