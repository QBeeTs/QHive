from bokeh.models import Slider, Div
from bokeh.layouts import layout


class DAC2Widget():
    def __init__(self, Device, Title):
        ### Import of the device within the class       
        self.Device = Device

        ### Widget composition and interaction connection         
        self.WidgetComposer(Title)
        self.Slider_V0.on_change('value', self.Slider1Callback)
        self.Slider_V1.on_change('value', self.Slider2Callback)
            
        ### Option menu composition
        self.OptionController(Title)

    def WidgetComposer(self, Title):
        self.Title = Div(text='<h2 style="text-align: center">' + Title + '</h2>')
        self.Slider_V0 = Slider(start=0, end=5.0, value=0, step=.001, title="Voltage 0")
        self.Slider_V1 = Slider(start=0, end=5.0, value=0, step=.001, title="Voltage 1")
        self.Sliders = [self.Slider_V0, self.Slider_V1]
        self.Layout = layout([self.Title], [self.Slider_V0], [self.Slider_V1])

    def Slider1Callback(self, attr, old, new):
        self.Device.SetVoltage(self.Slider_V0.value, 0)

    def Slider2Callback(self, attr, old, new):
        self.Device.SetVoltage(self.Slider_V1.value, 1)
