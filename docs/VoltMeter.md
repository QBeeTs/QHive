# VoltMeter

## General Description
Voltmeter aims at providing easy access at precise voltage acquisitions for laboratory application. It is composed by an M5Stack Core/ M5Stick plus2 and a VMeter unit. For further technical hardware information look into the documentation in the QBeeT repository. 

## Python Functions
```
ReadVoltage()
```
This function enables to readout the voltage applied to the VMeter Unit. The safe voltages to probe are from 0.0 to the maximum of 36V.

```
SetRate(Sampling)
```
This function set the internal sampling rate of the VMeter unit. The accepted rate are 8, 16, 32, 64, 128, 250, 475, 860 Hz (to be axpressed as a float number). This with individual usage of the unit will not change drastically the acquisition speed of the device but when used coupled to other devices could lead to significant performance improvements (for example in the PID class).

## Example

In this example we acquire constantly the voltage from a VMeter unit.

```
import Devices.QHive as QH
import Devices.VoltMeterClass as VoltMeterClass
import time

MACAddress = "24:58:7C:E9:39:B4"
AP = QH.QHive("COM6")
time.sleep(0.1)

AP.RegQBT(1, MACAddress)
time.sleep(0.1)

VM = VoltMeterClass(AP, MACAddress, 1)

Value = 0.0
#time.sleep(1)
Test = 0

while(True):
    VM.ReadVoltage()
```