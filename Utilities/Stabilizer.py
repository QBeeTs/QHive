# -*- coding: utf-8 -*-
"""
Created on Wed Apr  5 23:31:09 2023

@author: Dario Fioretto
"""

class Stabilizer():
    def __init__(self, Actuator_function, Detector_Function):
        self.Actuator_function = Actuator_function
        self.Detector_Function = Detector_Function
        self.Integral = 0.0
    
    def GetError(self, Setpoint, Parameters, Det_args):
        self.Actuator_function(**Parameters)
        Detection = self.Detector_Function(**Det_args)
        return (Detection - Setpoint)
    
    def Stabilize(self, Param_Range, P, I, Offset, Setpoint, Additional_Act_arg = {}, Additional_Det_arg = {}):
        Integral = 0
        Act_args = Additional_Act_arg.copy()
        Param_name = list(Param_Range.keys())[0]
        self.Error_list = []
        Initial_value = {Param_name: Offset}
        Act_args.update(Initial_value)
        while(1):
            try:
                Error = self.GetError(Setpoint, Act_args, Additional_Det_arg)
                self.Error_list.append(Error)
                Integral = Integral + Error
                Feedback = P*(Error+I*Integral)+Offset
                Value = {Param_name: Feedback}
                Act_args.update(Value)
                if (Feedback > max(Param_Range[Param_name])) or (Feedback < min(Param_Range[Param_name])):
                    print("Device out of lock")
                    Final_value = {Param_name: min(Param_Range[Param_name])}
                    Act_args.update(Final_value)
                    self.Actuator_function(**Act_args)
                    break
            except KeyboardInterrupt:
                Final_value = {Param_name: min(Param_Range[Param_name])}
                Act_args.update(Final_value)
                self.Actuator_function(**Act_args)
                break

