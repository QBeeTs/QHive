# -*- coding: utf-8 -*-
"""
Created on Tue Aug  6 11:11:50 2024

@author: dario.fioretto
"""

import serial
import time
import json
import ast

class QHive():
    def __init__(self, SerialPort):
        self.Serial = serial.Serial(SerialPort)
        self.Serial.baudrate = 115400#38400#115200
        self.Serial.timeout = 1.0
        self.Serial.flush()
        self.Timeout = self.SetTimeout(5.0)
        self.MACAdress = self.HiveHandshaking()
    
    def SetTimeout(self, Timeout):
        self.Timeout = Timeout
        return Timeout

    def ReceiveMsg(self):
        TransmON = True
        MsgDet = False
        Message = ""
        StartTime = time.time()
        while(TransmON):
            Ch = self.Serial.read().decode('ASCII')
            #print(Message)
            if (Ch == '{'):
                MsgDet = True
                Message = Message + Ch
            elif (MsgDet == True):
                Message = Message + Ch
                if (Ch == '}'):
                    TransmON = False
                    MsgDet = False
                elif (time.time()-StartTime > self.Timeout):
                    print("Problem!")
                    raise TimeoutError("Timed out waiting for terminating character.")
            elif (time.time()-StartTime > self.Timeout):
                print("Problem!")
                raise TimeoutError("Timed out waiting for starting character.")

        res = ast.literal_eval(Message)
        return res

    def SendCommand(self, Command, Dev, ValFloat, ValStr, Stable = True):
        try:
            CMDString = "<CM: " + str(Command) + ">"
            DevString = "<DV: " + str(Dev) + ">"
            ValFlString = "<VF: " + str(ValFloat) + ">"
            ValStrString = "<VS: " + str(ValStr) + ">"

            CMD_Bytes = str.encode(CMDString)
            Dev_Bytes = str.encode(DevString)
            ValFl_Bytes = str.encode(ValFlString)
            ValStr_Bytes = str.encode(ValStrString)

            self.Serial.reset_output_buffer()
            self.Serial.reset_input_buffer()
            self.Serial.write(CMD_Bytes)
            self.Serial.write(Dev_Bytes)
            self.Serial.write(ValFl_Bytes)
            self.Serial.write(ValStr_Bytes)

            TxDict = {}

            for i in range(3):
                TxDict.update(self.ReceiveMsg())
            return TxDict
        
        except:
            if Stable != True:
                return
            
            print("Transmission failed!")
            self.ResetBuff()
            time.sleep(0.5)
            CMDString = "<CM: " + str(Command) + ">"
            DevString = "<DV: " + str(Dev) + ">"
            ValFlString = "<VF: " + str(ValFloat) + ">"
            ValStrString = "<VS: " + str(ValStr) + ">"

            CMD_Bytes = str.encode(CMDString)
            Dev_Bytes = str.encode(DevString)
            ValFl_Bytes = str.encode(ValFlString)
            ValStr_Bytes = str.encode(ValStrString)

            self.Serial.reset_output_buffer()
            self.Serial.reset_input_buffer()
            self.Serial.write(CMD_Bytes)
            self.Serial.write(Dev_Bytes)
            self.Serial.write(ValFl_Bytes)
            self.Serial.write(ValStr_Bytes)

            TxDict = {}

            for i in range(3):
                TxDict.update(self.ReceiveMsg())
            return TxDict
        
    def ReadBuffer():
        return

    def HiveHandshaking(self):
        Reply = self.SendCommand("Identify", "LC", 1, "1")
        print("Welcome to the QHive")
        print("--------------------")
        print("Connected via QComb")
        print("MAC Address: " + Reply["VS"])
        #time.sleep(0.1)
        return Reply["VS"]

    def Connect(self):
        self.Serial.open()

    def Disconnect(self):
        self.Serial.close()
    
    def RegQBT(self, QBT, MACAddress):
        Reply = self.SendCommand("RegQBT", "LC", QBT, MACAddress)
        return Reply

    def ResetBuff(self):
        self.Serial.reset_input_buffer()
        self.Serial.reset_output_buffer()
