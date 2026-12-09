# Environment sensors (M5Stack ENV)

## General Description
ENV aims at giving connectivity to the ENV environment sensors from M5Stack. Through those sensor, precise measurements of temeprature humidity and atmospheric pressure are possible. It is composed by an M5Stack Core/stick and an ENV unit (tested ENV III and ENV IV). For further technical hardware information look into the documentation in the QBeeT repository.

## Python Functions

```
GetTemperature()
```

This function enables to get the temperature value from the sensor. The value is already calibrated to be in degrees

```
GetAverageTemperature(Samples)
```

This function enables to get the average temperature value over a certain amount of consecutive measurement from the sensor. The value is already calibrated to be in degrees

```
GetPressure()
```

This function enables to get the atmospheric pressure value from the sensor.

```
GetAveragePressure(Samples)
```

This function enables to get the average pressure value over a certain amount of consecutive measurement from the sensor. 

```
GetHumidity()
```

This function enables to get the environmental humidity value from the sensor.

```
GetAverageHumidity(Samples)
```

This function enables to get the average humidity value over a certain amount of consecutive measurement from the sensor. 

## Example

In this example, we initialize the devices and we continously detect the temperature, humidty and pressure. 

```
import Devices.QHive as QH
import Devices.ENVSensor as ENV
import time

MACAddress = "0C:8B:95:B8:6C:84"
AP = QH.QHive("COM6")
time.sleep(0.1)

AP.RegQBT(0, MACAddress)
time.sleep(0.5)


ENV = ENV.ENVClass(AP, MACAddress, 0)
Iteraction = 0
TimeStart = time.time()

while (True):
    print("Iteraction " + str(Iteraction))
    print(time.time() - TimeStart)
    print("Temperature: " + str(ENV.GetTemperature()))
    print("Pressure: " + str(ENV.GetPressure()))
    print("Humidity: " + str(ENV.GetHumidity()))
    time.sleep(0.5)
    Iteraction = Iteraction + 1

```