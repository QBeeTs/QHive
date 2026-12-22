import QHive.Devices.QHive as QH
import QHive.Devices.PIDClass as PIDClass
import QHive.Widgets.DAQWidget as DAQWid
import time

from bokeh.layouts import column, row

import panel as pn
    

MACAddress = "MACADDRESS"
AP = QH.QHive("COM6")
Value = 0.0

AP.RegQBT(1, MACAddress)
time.sleep(0.1)

DAQ = PIDClass.PIDClass(AP, MACAddress, 1)

DAQInterface = DAQWid.DAQWidget(DAQ, "Digital Acquisition")

Main_App = pn.pane.Bokeh(row(DAQInterface.Layout))
template = pn.template.BootstrapTemplate(title='Setup Interface')
template.main.append(Main_App)
template.servable()

