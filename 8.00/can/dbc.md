---
title: DBC files for the CAN messages
keywords: dbc file, gnss, gps, inject gps, send position, external gps, dbc download, can database, cantools, savvycan, canalyzer, busmaster, pcan, decode can log, import can messages, signals, vcu, data logger
sources: bldc comm/comm_can.c decode_msg comm_can_send_status1, bldc bms.c bms_send_status_can, vesc_tool dbcfile.cpp
---

# DBC files for the CAN messages

A DBC file tells CAN analyzers, loggers and other programs what the bytes of each message mean. These have the messages of the VESC protocol that fit in one frame.

## Choose the files

The ID of the device is a part of the [CAN ID](setup.md#frame-format), and a DBC file has the whole CAN ID of each message. So there is a folder for each device ID on GitHub, where each file has buttons to download and to copy it:

| Device ID | For |
|---|---|
| [20](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-20) [21](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-21) [22](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-22) [23](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-23) [24](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-24) [25](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-25) [26](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-26) [27](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-27) [28](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-28) [29](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-29) [30](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-30) | Motor controllers and other devices that you give one of these IDs |
| [2](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-2) | VESC Express |
| [3](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-3) | The BMS of VESC Labs |
| [4](https://github.com/vedderb/vesc_documentation/tree/main/8.00/can/dbc/id-4) | VESC RMCore and WCore |

The files in the folder for ID 20, for example:

| File | Messages |
|---|---|
| vesc-can-esc-20.dbc | [Motor controller](#motor-controller) |
| vesc-can-esc-off-delay-20.dbc | The same with an [off delay](#off-delay). Not for firmware 6.00 to 7.00. |
| vesc-can-bms-20.dbc | [BMS](#bms) |
| vesc-can-gnss-20.dbc | [GNSS](#gnss), such as GPS |
| vesc-can-20.dbc | All of them, also [IO boards and power switches](#io-boards-and-power-switches) |

Use one file for each device on the bus. With two motor controllers and a BMS, those are `vesc-can-esc-20.dbc`, `vesc-can-esc-21.dbc` and `vesc-can-bms-3.dbc`. With the wrong ID, programs do not recognize the messages.

### Set the ID of motor controllers

A motor controller gets an ID from 0 to 127 that is calculated from its serial number, so a new one could have any of them. Give all motor controllers on the bus a fixed ID when they are part of a larger system: set **VESC ID** in **App Settings > General** to 20 for the first one, 21 for the next one and so on. IDs from 20 avoid the low ones that other devices have by default, such as 2 for a VESC Express and 3 for a BMS.

A controller with [two motors](setup.md#two-motors-on-one-controller) also uses the next ID, for the second motor. So 20 takes both 20 and 21.

### Other IDs

This Python program makes a file for another ID, here for a motor controller with ID 57:

```python
import re

NAME = "vesc-can-esc"
DEVICE_ID = 57

text = open(NAME + "-20.dbc").read()
text = re.sub(r"\b2147\d{6}\b", lambda m: str(int(m[0]) & ~0xFF | DEVICE_ID), text)
open("%s-%d.dbc" % (NAME, DEVICE_ID), "w").write(text)
```

The numbers in the files are `2147483648 + CAN ID`, as DBC files mark extended IDs with the highest bit.

## The messages

The last two digits of the CAN ID are the device ID in hexadecimal, shown as `xx` here. `STATUS` from device 20 is `0x0914`, as 20 is `14` in hexadecimal. The names are those in the [list of all commands](README.md#all-commands) without `CAN_PACKET_`. The words in the texts such as `Speed` are the names of the values in the files. Programs show them in the units given here, so nothing has to be scaled.

### Motor controller

Commands **to** a motor controller, with its ID. The motor stops when no `SET` command has arrived for a while, so [keep sending them](motor-control.md#keep-sending-the-timeout). Values above the limits in the motor settings are reduced to the limit.

| CAN ID and message | What it does |
|---|---|
| 0x00xx SET_DUTY | Runs the motor with a fixed duty cycle. `Duty` is the part of the battery voltage that the motor gets, from -1 to 1. Negative is reverse. The speed follows it, and changes little with the load. |
| 0x01xx SET_CURRENT | Runs the motor with `Current` in A, which is its torque. This is the usual one for a throttle. Negative pulls backwards: it brakes, and then runs the motor in reverse. |
| 0x02xx SET_CURRENT_BRAKE | Brakes with `BrakeCurrent` in A. It always works against the rotation, and never starts the motor in reverse. |
| 0x03xx SET_RPM | Keeps the motor at `Speed` in ERPM, which is the RPM times the pole pairs. Negative is reverse. The speed PID controller in the motor settings does this. |
| 0x04xx SET_POS | Turns the motor to `Position`, from 0 to 360 degrees, and holds it there. The position PID controller does this, and has to be tuned first. |
| 0x0Axx SET_CURRENT_REL | As `SET_CURRENT`, but `CurrentRel` is a part of the current limits in the settings, from -1 to 1. With 0.5 the motor gets half of its maximum current. The sender does not have to know the limits. |
| 0x0Bxx SET_CURRENT_BRAKE_REL | As `SET_CURRENT_BRAKE`, but `BrakeCurrentRel` is a part of the maximum braking current, from 0 to 1. |
| 0x0Cxx SET_CURRENT_HANDBRAKE | Holds a motor that stands still with `HandbrakeCurrent` in A. It is not for slowing down. |
| 0x0Dxx SET_CURRENT_HANDBRAKE_REL | As `SET_CURRENT_HANDBRAKE`, but `HandbrakeCurrentRel` is a part of the maximum braking current, from 0 to 1. |
| 0x11xx PING | Asks if a device is there. Every VESC-based device answers with `PONG`. `SenderId` is the ID that the answer goes to. |
| 0x13xx DETECT_APPLY_ALL_FOC | Measures the motor, looks for its position sensor and stores the settings that fit. **The motor turns.** `MaxPowerLoss` is how much power in W may turn into heat in the motor, which decides the current limits. With `ActivateStatus` 1, status messages 1 to 4 are turned on too. The result goes to `SenderId`. |
| 0x15xx CONF_CURRENT_LIMITS | Sets the highest motor current in A: `MotorCurrentMax` for driving and `MotorCurrentMaxBrake`, which is negative, for braking. |
| 0x16xx CONF_STORE_CURRENT_LIMITS | As `CONF_CURRENT_LIMITS`, but kept after a restart. |
| 0x17xx CONF_CURRENT_LIMITS_IN | Sets the highest battery current in A: `BatteryCurrentMax` out of the battery and `BatteryCurrentMaxRegen`, which is negative, back into it while braking. |
| 0x18xx CONF_STORE_CURRENT_LIMITS_IN | As `CONF_CURRENT_LIMITS_IN`, but kept after a restart. |
| 0x19xx CONF_FOC_ERPMS | Sets when the controller changes how it follows the motor. Without sensors it starts in open loop below `OpenloopErpm`. With sensors it stops using them above `SensorlessErpm`. |
| 0x1Axx CONF_STORE_FOC_ERPMS | As `CONF_FOC_ERPMS`, but kept after a restart. |
| 0x1Dxx CONF_BATTERY_CUT | Sets the voltages in V that keep the battery from being discharged too far. Below `CutoffStart` the controller takes less current, and below `CutoffEnd` nothing. |
| 0x1Exx CONF_STORE_BATTERY_CUT | As `CONF_BATTERY_CUT`, but kept after a restart. |
| 0x1Fxx SHUTDOWN | Turns the controller off, if its hardware can turn itself off. It has no data. |
| 0x37xx UPDATE_PID_POS_OFFSET | Sets the zero point for `SET_POS` without turning the motor: `AngleNow` is the angle in degrees that the motor should have where it stands. With `Store` 1 it is kept after a restart. |
| 0x38xx POLL_ROTOR_POS | Asks for the angle of the encoder. Send it without data. The controller answers with the same message, where `EncoderAngle` is the angle in degrees. |
| 0x3Fxx UPDATE_BAUD | Changes the baud rate of **every device on the bus** to `BaudRate` in kbit/s, and stores it. CAN is off for `Delay` in ms before the change. A device that misses this message cannot be reached until its baud rate is changed in another way. |

The messages with `STORE` in the name write to the flash memory, which wears out. Do not send them again and again. What the other `CONF` messages set lasts until the controller restarts.

Messages **from** a motor controller, with its ID. It sends the status messages by itself when they are [selected in the settings](status-messages.md).

| CAN ID and message | What it has |
|---|---|
| 0x09xx STATUS | `Speed` in ERPM, `MotorCurrent` in A and `Duty` from -1 to 1. Speed and duty cycle are negative in reverse, and the current is negative while the motor brakes. |
| 0x0Exx STATUS_2 | `ChargeUsed` is what the motor has taken from the battery in Ah since the controller started, and `ChargeRegenerated` what braking has put back. |
| 0x0Fxx STATUS_3 | The same in Wh: `EnergyUsed` and `EnergyRegenerated`. |
| 0x10xx STATUS_4 | `TempMosfet` and `TempMotor` in degrees C. `InputCurrent` is the battery current in A, negative while braking charges the battery. `PidPosition` is the position for `SET_POS` in degrees. |
| 0x1Bxx STATUS_5 | `InputVoltage` is the battery voltage in V. `Tachometer` counts 6 steps for each electrical revolution, to [calculate the distance](status-messages.md#speed-and-distance). It counts down in reverse. `Reserved` is always 0. |
| 0x3Axx STATUS_6 | The inputs for throttles and remotes: `Adc1`, `Adc2` and `Adc3` in V, and `Ppm` from -1 to 1. |
| 0x12xx PONG | The answer to `PING`. `DeviceId` is the ID of the device that answers. `DeviceType` is 0 for a motor controller, 1 for a BMS and 2 for others, such as a VESC Express. |
| 0x14xx DETECT_APPLY_ALL_FOC_RES | The result of `DETECT_APPLY_ALL_FOC`. `Result` is negative when it failed. |

`PONG` and `DETECT_APPLY_ALL_FOC_RES` have the ID of the device that asked, and not that of the motor controller.

### Off delay

`SET_CURRENT` and `SET_CURRENT_REL` can have two more bytes with an [off delay](motor-control.md#off-delay), which avoids small jerks when the current often passes zero. A DBC file can only have one length for each message, so they are in a file of their own. Use `vesc-can-esc-off-delay-20.dbc` instead of `vesc-can-esc-20.dbc` when you need it. The other messages are the same.

`OffDelay` is the time in s, at most 5. With 0 the commands do the same as without it.

> **Warning: do not send `SET_CURRENT` from the off delay files to firmware 6.00 to 7.00.** These versions read the current and the delay in the wrong order. The motor can then run with the **maximum motor current**, also when `OffDelay` is 0. `SET_CURRENT_REL` works in all versions, and `SET_CURRENT` from the other files does too.

### BMS

The BMS sends [these messages](bms.md) by itself, with its ID.

| CAN ID and message | What it has |
|---|---|
| 0x26xx BMS_V_TOT | `TotalVoltage` of the battery and `ChargeVoltage` at the charge input, in V. The second one shows if a charger is connected. |
| 0x27xx BMS_I | `Current` in A, negative while charging. `CurrentIc` is the same current, measured by the BMS chip. |
| 0x28xx BMS_AH_WH | Counters of what has been taken from the battery since they were reset: `AmpHours` in Ah and `WattHours` in Wh. They count down while charging. |
| 0x29xx BMS_V_CELL | The voltage of each cell in V, as `Cell0`, `Cell1` and so on. A frame has up to three cells, so 16 cells take 6 frames. `FirstCell` is the first cell in the frame, and `CellNum` how many cells the battery has. |
| 0x2Axx BMS_BAL | Which cells are balancing. `Balancing` has one bit for each cell, where the lowest bit is cell 0. `CellNum` is how many cells the battery has. |
| 0x2Bxx BMS_TEMPS | The temperature sensors in degrees C, as `Temp0`, `Temp1` and so on, with up to three in a frame. `FirstSensor` is the first one in the frame, and `SensorNum` how many there are. The [BMS page](bms.md) says where they are. |
| 0x2Cxx BMS_HUM | `Humidity` in %, `Pressure` in Pa, and the temperatures of the humidity sensor and the balancing chip in degrees C, which are `TempHumSensor` and `TempIc`. |
| 0x2Dxx BMS_SOC_SOH_TEMP_STAT | The most important one, as motor controllers reduce their current with it. `StateOfCharge` and `StateOfHealth` are from 0 to 1, `CellMin` and `CellMax` the lowest and highest cell voltage in V, and `TempCellMax` the highest cell temperature in degrees C. `Charging`, `Balancing` and `ChargeAllowed` are 1 for yes. `DataVersion` says how the sensors in `BMS_TEMPS` are ordered. |
| 0x35xx BMS_AH_WH_CHG_TOTAL | Everything that has been charged into the battery: `AmpHours` in Ah and `WattHours` in Wh. |
| 0x36xx BMS_AH_WH_DIS_TOTAL | Everything that has been taken from the battery: `AmpHours` in Ah and `WattHours` in Wh. |

### GNSS

A VESC Express with a GNSS receiver sends [these messages](other-messages.md#gnss), with its ID.

| CAN ID and message | What it has |
|---|---|
| 0x3Bxx GNSS_TIME | The date as `Year`, `Month` and `Day`, and `TimeOfDay` in ms since midnight. Both are in UTC. |
| 0x3Cxx GNSS_LAT | `Latitude` in degrees. South is negative. |
| 0x3Dxx GNSS_LON | `Longitude` in degrees. West is negative. |
| 0x3Exx GNSS_ALT_SPEED_HDOP | `Height` in m, `Speed` in m/s and `Hdop`, which says how accurate the position is. Lower is better. |

### IO boards and power switches

These are separate devices with an ID of their own. An IO board has more inputs and outputs, and a power switch connects the battery. Their messages are only in the files with all messages.

| CAN ID and message | What it does or has |
|---|---|
| 0x20xx IO_BOARD_ADC_1_TO_4 | From the board: the voltages at its analog inputs, `Adc1`, `Adc2`, `Adc3` and `Adc4` in V. |
| 0x21xx IO_BOARD_ADC_5_TO_8 | From the board: the next inputs, `Adc5`, `Adc6`, `Adc7` and `Adc8` in V. |
| 0x24xx IO_BOARD_SET_OUTPUT_DIGITAL | To the board: turns the output `Channel` on when `On` is 1, and off when it is 0. `AlwaysOne` has to be 1. |
| 0x25xx IO_BOARD_SET_OUTPUT_PWM | To the board: sets the output `Channel` to the duty cycle `Duty`, from 0 to 1. |
| 0x2Exx PSW_STAT | From the switch: `InputVoltage` on the battery side and `OutputVoltage` in V, and `Temperature` in degrees C. `OutputOn`, `PrechargeOn` and `DischargeOn` are 1 when that part is on. |
| 0x2Fxx PSW_SWITCH | To the switch: turns it on when `On` is 1, and off when it is 0. With `Plot` 1, VESC Tool plots the voltages while it switches. |

## Read and send positions

A VESC Express with a GNSS receiver sends its position, when **Status Message Rate** in its settings is above 0. Read it with the GNSS file for the ID of the VESC Express, such as `vesc-can-gnss-2.dbc`.

The same messages can come from another program or device, with any of the GNSS files. A VESC Express without a receiver then has a position for its log and its scripts, and scripts on motor controllers can use it too. Use the file for an ID that no other device has. A VESC Express with a receiver of its own does not use them.

- Send all four messages for each position, in the order of the table above.
- `TimeOfDay` is in UTC, and `Speed` in m/s.
- Send the right date and time. A log with positions does not start before `GNSS_TIME` has arrived, and the date is a part of its file name.
- Set `Hdop`, for example to 1, also when it is not known. VESC Tool leaves out the positions in a log where it is 0.

## Use it in VESC Tool

Open a file in **CAN Tools > DBC Editor**, or drop it on the window. **Analyzer** then shows the received frames with their names and values, and the editor shows the bits of each message and can send it. The frames come from a connected VESC Express, or from a motor controller with the [CAN mode Comm Bridge](setup.md#settings).

The DBC editor does not decode float32 yet. It shows large numbers for them, which are the voltage, current and counters of the BMS and the height from GNSS.

## What is not in the files

- [Long packets](long-packets.md), as they are split into several frames. Reading all values at once or the fault code needs a program.
- Messages that are only text or raw bytes: `NOTIFY_BOOT`, `BMS_STATUS_1` to `5`, `POLL_TS5700N8501_STATUS` and `IO_BOARD_DIGITAL_IN`.

## Good to know

- The motor stops after the [timeout](motor-control.md#keep-sending-the-timeout), so a program that sends a motor command has to repeat it.
- `BMS_V_CELL` and `BMS_TEMPS` are multiplexed: the first byte says which cells or sensors a frame has. The last frame can be shorter than 8 bytes. For that, cantools needs `allow_truncated=True`.
