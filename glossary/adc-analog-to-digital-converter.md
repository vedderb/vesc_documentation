---
title: ADC (Analog-to-Digital Converter)
aliases: ADC, Analog-to-Digital Converter
---

ADC is a hardware component that converts a continuously varying analogue voltage into a digital value that can be processed by a microcontroller or processor.

Within the VESC ecosystem, ADC inputs are commonly used to connect devices such as throttles, potentiometers, joysticks, brake levers, sensors, and other analogue control inputs. The ADC continuously measures the input voltage and converts it into a numerical value that can be used to control motor speed, current, duty cycle, or other functions.

ADC inputs can also be used to connect simple buttons and switches. The ADC inputs on VESC Labs motor controllers are normally pulled to ground, so the switch goes between the ADC input and the 3.3V or 5V supply of the controller. Check the datasheet for the voltage that the input can take. The VESC device can then detect different voltage levels and perform specific actions when the switch is activated. This allows features such as drive mode selection, cruise control, reverse, traction control adjustment, or other user-configurable functions to be implemented using only two wires.

**Example**

A hall-effect throttle connected to an ADC input outputs **0.8V at zero throttle** and **3.6V at full throttle**. The motor controller reads this voltage through its ADC input and maps it to the desired motor output.

As another example, a momentary push button can be connected to an ADC input, and a LispBM script can use it to cycle between **Eco**, **Sport**, and **Race** drive modes each time the button is pressed.

**In simple terms:** ADC inputs allow the motor controller to understand analogue signals from devices such as throttles, sensors, buttons, and switches, converting them into digital control commands.
