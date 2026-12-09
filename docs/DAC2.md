# DAC2

## General Description
DAC2 aims at providing easy access at a stable, reprogrammable, two-channel, voltage source for Laboratory application. It is composed by an M5Stack Core/stick and a DAC2 unit. For further technical hardware information look into the documentation in the QBeeT repository. 

## Python Functions

```
SetVoltage(Channel, Value)
```

This function enables to set the voltage of a channel (namely 0 or 1) of the DAC2 Unit. The acceptable voltages are from 0.0 to the maximum set range (5V or 10V)

```
SetVoltages(Values)
```
This function enables to set the voltage of every channel of the DAC2 Unit. The acceptable voltages are from 0.0 to the maximum set range (5V or 10V). The values need to be provided as a list.

```
SetVoltageRange(Value)
```

This function enables to set the range of the DAC2 Unit. The acceptable ranges are two: "5V" or "10V"

## Example

In this example it is shown how to use the DAC individual channels. We swtch the voltages from 1 V to 0.5.

```
import Devices.QHive as QH
import Devices.DACClass as DACClass
import time

MACAddress = "24:58:7C:E9:39:B4"
AP = QH.QHive("COM3")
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

```