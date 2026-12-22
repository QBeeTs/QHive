import QHive.Devices.QHive as QH
import QHive.Devices.ENVSensor as ENV
import time

MACAddress = "MACADDRESS"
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
