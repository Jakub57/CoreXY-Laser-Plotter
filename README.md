# CoreXY 2D CNC Laser Plotter

A custom-built 2D CNC laser plotter featuring a large 80x40 cm working area, driven by a scratch-built CoreXY kinematic system.

## Overview
This project consists of custom hardware mechanics, an Arduino-based microcontroller handling the CoreXY coordinate transformation, and a Python application that processes images and streams commands in real-time. 

## Features
* **Custom Mechanics:** Designed and assembled from scratch to support a large 80x40 cm engraving area.
* **CoreXY Kinematics:** Custom C++ implementation mapping standard Cartesian (X, Y) coordinates to complex A and B stepper motor movements.
* **Image Processing:** Python script utilizing `Pillow` to dynamically scale, center, and rasterize images into the machine's workspace.
* **Real-time Streaming:** Custom serial communication protocol using `PySerial` to stream laser states and coordinates to the microcontroller.

## Tech Stack
* **Hardware:** Arduino Leonardo, Stepper Motors, Laser Module, Custom frame.
* **Software:** C++, Python 3, PySerial, Pillow (PIL).

## Hardware Showcase
![CoreXY Plotter](plotter_photo.jpg)
