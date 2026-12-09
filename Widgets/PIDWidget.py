from bokeh.plotting import figure
from bokeh.models import Div, Spinner, Button, Slider
from bokeh.layouts import layout, column, row

import panel as pn
import numpy as np

class PIDWidget():
    def __init__(self, Device, Title):
        self.Device = Device
        
        self.WidgetComposer(Title)
        self.VMeterCallback = pn.state.add_periodic_callback(self.Update_Plot, 50)
        self.StopButton.on_click(self.StopButtonCallback)

        self.Slider_V0.on_change('value', self.Slider1Callback)
        self.Slider_V1.on_change('value', self.Slider2Callback)
        
    def WidgetComposer(self, Title):
        self.DAQTitle = Div(text='<h2 style="text-align: center">' + Title + '</h2>')

        self.Slider_V0 = Slider(start=0, end=5000, value=0, step=1, title="Voltage 0 (mv)")
        self.Slider_V1 = Slider(start=0, end=5000, value=0, step=1, title="Voltage 1 (mv)")

        self.plot = figure()
        self.plot.yaxis.axis_label = "Voltage (mV)"
        self.plot.xaxis.axis_label = "Time (s)"
        self.x = np.linspace(1, 100, 100)
        self.y = [0]*99
        self.lines = []
        self.y_ref = [0]*100
        self.RefLine = self.plot.line(self.x, self.y_ref, color = "purple" , line_width=2, legend_label= "Reference")
        self.y.append([0]*100)
        self.lines.append(self.plot.line(self.x, self.y, color = "red", line_width=2, legend_label= "Voltage"))

            
        self.String_Volt = '<h2 style="text-align: center">Voltage: ' + '</h2>'
        self.VoltTextBox = Div(text = self.String_Volt)
        self.plot.legend.click_policy="hide"
        self.plot.legend.location = "top_left"
        self.Reference = Spinner(title="Reference Bar:", low=0, high=10000, step=1, value=0)
        self.StopButton = Button(label="Stop", button_type="danger")

        self.PIDTitle = Div(text='<h2 style="text-align: center">PID Settings</h2>')
        self.PSpinner = Spinner(title="P:", low=0, high=10000, step=0.01, value=0)
        self.ISpinner = Spinner(title="I:", low=0, high=10000, step=0.01, value=0)
        self.SPSpinner = Spinner(title="SetPoint (mV):", low=0, high=5000, step=1, value=0)
        self.OSSpinner = Spinner(title="Offset (mV):", low=0, high=5000, step=1, value=0)
        self.StartPIDButton = Button(label="Stop", button_type="danger")

        self.LayoutPID = layout(column(self.PIDTitle, self.PSpinner, self.ISpinner, self.SPSpinner, self.OSSpinner, self.StartPIDButton))
        self.LayoutDAC = layout(column(self.DAQTitle, self.Slider_V0, self.Slider_V1))
        self.LayoutVolt = layout(column(self.plot, self.VoltTextBox, self.Reference, self.StopButton))
        self.Layout = layout(row(column(self.LayoutDAC, self.LayoutPID), column(self.LayoutVolt)))

    def Update_Plot(self):
        Voltage = self.Device.ReadVoltage()
        self.String_Volt = '<h2 style="text-align: center">Voltage: ' + str(Voltage) + '</h2>'
        self.VoltTextBox.text = self.String_Volt
        self.y_ref = [self.Reference.value]*100
        self.RefLine.data_source.data["y"] = self.y_ref

        self.y.pop(0)
        self.y.append(Voltage)
        self.lines[0].data_source.data["y"] = self.y

    def RefBar_Callback(self):
        self.y_ref = [self.Reference.value]*100
        self.RefLine.data_source.data["y"] = self.y_ref
        
    def Save2File(self):
        Dict = {self.plot.xaxis.axis_label: self.x}
        Dict["Voltage"] = self.y
        pass
    
    def StopButtonCallback(self):
        if self.StopButton.button_type == "danger":
            self.VMeterCallback.stop()
            self.StopButton.button_type = "success"
            self.StopButton.label = "Start"
        elif self.StopButton.button_type == "success":
            self.VMeterCallback.start()
            self.StopButton.button_type = "danger"
            self.StopButton.label = "Stop"
            
    def Slider1Callback(self, attr, old, new):
        self.Device.SetVoltage(self.Slider_V0.value)

    def Slider2Callback(self, attr, old, new):
        self.Device.SetVoltage(self.Slider_V1.value)