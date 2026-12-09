# Watering Unit

## General Description
Watering unit aims at providing easy access at the core functionalities of M5stack Watering unit (measuring soil moisture and irrigation via a pump). It is composed by an M5Stack Core/stick and a Watering unit unit. For further technical hardware information look into the documentation in the QBeeT repository. 

## Python Functions
```
DetectWater()
```

This function detects the moisture level in the soil. It spans from 0.0 to 1.0

```
EnableFlow(State)
```

This function enables the pump for irrigation. Stato could be "ON" or "OFF"

## Example

In this example the soil moisture is detected and if it is below 10% then the irrigation is activated for half second

```
import Devices.QHive as QH
import Devices.WateringClass as Watering
import time

MACAddress = "24:58:7C:E9:39:B4"
AP = QH.QHive("COM6")
time.sleep(0.1)

AP.RegQBT(1, MACAddress)
time.sleep(0.5)

WU = Watering.WateringClass(AP, MACAddress, 1)

SoilMoisture = WU.DetectWater()

if SoilMoisture < 0.1:
    WU.EnableFlow("ON")
    time.sleep(0.5)
    WU.EnableFlow("OFF")


```