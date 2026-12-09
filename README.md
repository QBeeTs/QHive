# QHive

## Introduction

The <strong>QHive</strong> is the python framework to connect with QBeeT devices and it is design to simplify the deployment of complex infrastructure of devices in a physics laboratory in a fundamentally wireless manner. This is critical in quantum experiments where noise induced by ground loops play a central role or in experiments where a decentralized infrastructure is required.

The goal of this project is to provide the key classes for deploying complex experimental sequences and the widget elements necessary to build panel interfaces based around those.  

There are two classes of devices composing the hardware of a QHive: the <strong>QBeeTs</strong> and the <strong>QComBs</strong>.
1) The <strong>QBeeT</strong> is the fundamental brick of the QHive. It is commonly a M5Stack ESP32 microcontroller (ususally an M5Core or an M5Stick) connected to some peripherals (e.g.: a Digital-Analog-Converter) to operate as an actuator or a detector in a physics experiment. For additional information about the supported modes and devices look at its repository.

2) The <strong>QComB</strong> is the communication layer between the QBeeTs and the QHive. The communication is happening in different ways. On the one hand the connection from the QComb and the QHive is granted by an USB serial link to the PC. On the other hand the connection from the a QComb and its QBeeTs is granted via an ESP-NOW wireless link. A QComB can host <em>up to 6 QBeeT devices</em> (from which the inspiration of the name). The hardware embedding a QComB are usually an M5AtomS3 microcontroller (for the moment the only supported device). For additional information about the supported modes and devices look at its repository.

## Repository structure

The repository is split into three folders. In Devices most of the code controlling the QBeeTs is stored. for every new code you need to define the structure of the QHive. Many examples on how to do so are stored in Examples. In the folder widgets a class representing a widget per application is stored. Also the interactions are coded. To deploy an interface use the Panel/Bokeh framework.

## Getting started

From an empty python environment, to install all the necessary library type

> pip install panel pyserial

## Project status

The entire QComB communication protocol has been implemented and it solidly support communication between QBeeTs and QHive. Right now many different configuration for QBeeTs. Here below a table summarizing the possible configurations. For additional information check in the respective repositories. 

| Device Type | Description | HW Implementation | Widget Implementation | Link to Docs |
|-------------|-------------|-------------------|-----------------------|--------------|
| Test Device (0) | A configuration to test the communication protocol | &#x2705; | &#x274c; | Link |
| DAC2 (1) | A fast, stable and decentralized low current voltage source for scientific intrumentation | &#x2705; | &#x2705; | [Link](./docs/DAC2.md) | 
| VoltMeter (2) | A fast acquisition system for voltage signal in the lab | &#x2705; | &#x2705; | [Link](./docs/VoltMeter.md) | 
| PID/DAQ (3) | A reconfigurable Voltage I/O device with stabilization functions | &#x2705; | &#x2705; | [Link](./docs/PID.md) |
| Generic UART Bus (4) | A serial interface for remote UART connections | &#x274c; | &#x274c; | [Link](./docs/GenUART.md) |
| Programmable Power Supply (5) | A Programmable Power Supply for the lab | &#x2705; | &#x274c; | [Link](./docs/PPS.md) | 
| Dual Motor Control (7) | A dual motor control for optics positioning | &#x2705; | &#x2705; | [Link](./docs/DualMotor.md) | 
| ENV Sensor (8) |  A Logging system for temperature | &#x2705; | &#x2705; | [Link](./docs/ENV.md) |
| Watering Unit (9) | A watering unit for smart gardening | &#x2705; | &#x274c; | [Link](./docs/WaterUnit.md) |


## How to use the examples
The examples could be found in the example folder. Any of the example should be copied outside the folder and the repository to run. It could be necessary to redirect properly the repository to access the library in the header. 