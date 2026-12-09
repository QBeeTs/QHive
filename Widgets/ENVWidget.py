from bokeh.plotting import figure
from bokeh.models import Div, Spinner, Button
from bokeh.layouts import layout

import panel as pn
import numpy as np

class ENVWidget():
    def __init__(self, Device, Title):
        self.Device = Device
        
        self.WidgetComposer(Title)
        self.ENVCallback = pn.state.add_periodic_callback(self.Update_Plot, 50)
        self.StopButton.on_click(self.StopButtonCallback)
        
    def WidgetComposer(self, Title):
        self.ENVtitle = Div(text='<h2 style="text-align: center">' + Title + '</h2>')
        self.plot = figure()
        self.plot.yaxis.axis_label = "Temperature (C)"
        self.plot.xaxis.axis_label = "Time (s)"
        self.x = np.linspace(1, 100, 100)
        self.y = []
        self.lines = []
        self.y.append([0]*100)
        self.lines.append(self.plot.line(self.x, self.y, color = "red", line_width=2, legend_label= "ENV Temperature"))

        self.StringT = '<h2 style="text-align: center">Temperature: ' + '</h2>'
        self.TTextBox = Div(text = self.String_Volt)
        self.plot.legend.click_policy="hide"
        self.plot.legend.location = "top_left"
        self.StopButton = Button(label="Stop", button_type="danger")

        self.Layout = layout([self.Volt_title], [self.plot], [self.TTextBox], [self.StopButton])

    def Update_Plot(self):
        Temperature = self.Device.GetTemperature()
        self.StringT = '<h2 style="text-align: center">Voltage: ' + str(Temperature) + '</h2>'
        self.TTextBox.text = self.StringT

        self.y.pop(0)
        self.y.append(Temperature)
        self.lines.data_source.data["y"] = self.y
        
    def Save2File(self):
        Dict = {self.plot.xaxis.axis_label: self.x}
        Dict["Temperature"] = self.y
        pass
    
    def StopButtonCallback(self):
        if self.StopButton.button_type == "danger":
            self.ENVCallback.stop()
            self.StopButton.button_type = "success"
        elif self.StopButton.button_type == "success":
            self.ENVCallback.start()
            self.StopButton.button_type = "danger"