import QHive.Devices.QHive as QH
import time

AP = QH.QHive("COM6")
iter = 0
while (True):
    print("Iteraction: " + str(iter))
    print(AP.SendCommand("Identify", "LC", 1, "1"))
    iter = iter + 1
    AP.ResetBuff()
