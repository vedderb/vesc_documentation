---
title: Dual Motor Controller
aliases: Dual controller, Twin controller
---

A Dual Motor Controller is a motor controller that can independently control two electric motors from a single device.

Controllers such as the **VESC Duet** and **VESC Duet XS** contain two motor control channels within a single unit. By sharing common components between both channels, a dual motor controller can reduce overall cost, wiring complexity, installation space, and system weight compared to using two separate controllers.

The two motors can operate independently or in a coordinated manner, depending on the application. This allows a dual motor controller to support everything from simple dual-drive vehicles to advanced systems requiring separate control of each motor.

Benefits of a dual motor controller include:

- Reduced wiring complexity
- More compact system design
- Lower overall cost compared to using two separate controllers
- Coordinated or independent control of two motors
- Simplified installation and maintenance

Typical applications include:

- Dual-motor electric skateboards
- Electric scooters
- Electric bikes with front and rear motors
- Tracked vehicles
- Robotics and automation systems
- Any application requiring synchronized control of two motors

⚠️ A dual motor controller is not simply equivalent to two separate controllers. Although it can control two motors independently, both motor channels share the same battery input, power supply, and processing resources. This means the total available battery current must be shared between both motors, and the controller's microcontroller (MCU) must divide its computational resources between both motor control channels and any additional functions. As a result, a dual motor controller may have different performance limits compared to using two completely independent controllers.

**Example**

A VESC Duet can control the left and right motors of a dual-motor electric skateboard from a single controller, reducing wiring and simplifying the overall system compared to using two individual motor controllers.

**In simple terms:** a dual motor controller allows two motors to be controlled from one device while sharing common power and processing resources.
