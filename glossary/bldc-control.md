---
title: BLDC Control
---

BLDC Control is a motor control method that operates a brushless motor using six-step commutation. The controller energizes the motor phases in a sequence based on the rotor position to produce a rotating magnetic field.

Unlike **FOC (Field-Oriented Control)**, which generates smooth sinusoidal currents, BLDC Control switches between phase states in discrete steps. This makes the control algorithm simpler and requires less computational processing.

Historically, BLDC Control was widely used because it could be implemented on lower-cost hardware with limited processing power. Many traditional motor controllers still use BLDC Control today.

Compared to FOC, BLDC Control typically offers:

- Simpler control algorithms
- Lower processor requirements
- Faster startup on some motors
- Reduced tuning requirements

However, it may also result in:

- Increased motor noise
- Less smooth operation
- Reduced efficiency
- Reduced low-speed performance
- Less precise torque control
- Increased motor heating in some applications

As modern microcontrollers have become more powerful, **FOC has become the preferred control method for most applications**. FOC provides smoother operation, improved efficiency, quieter running, and significantly better torque control across the entire speed range.

One of the key advantages of the VESC platform compared to many traditional BLDC controllers is its advanced FOC implementation. While many conventional controllers continue to rely on six-step BLDC Control, VESC controllers are designed around high-performance FOC operation, allowing more precise motor control and improved overall system performance.

⚠️ BLDC Control is a control method, not a motor type. A BLDC motor can be operated using either BLDC Control or FOC.

**Example**

A VESC controller configured in BLDC mode uses six-step commutation to control the motor by switching current between the motor phases according to the rotor position.

**In simple terms:** BLDC Control is a traditional six-step motor control method that has largely been superseded by FOC in modern high-performance motor control systems.
