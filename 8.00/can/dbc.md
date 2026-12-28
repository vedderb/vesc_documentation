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

The last two digits of the CAN ID are the device ID in hexadecimal, shown as `xx` here. `STATUS` from device 20 is `0x0914`, as 20 is `14` in hexadecimal. The names are those in the [list of all commands](README.md#all-commands) without `CAN_PACKET_`. The values are in the units of these pages, so nothing has to be scaled.

### Motor controller

Commands **to** a motor controller, with its ID. The pages about [motor control](motor-control.md) and [other messages](other-messages.md) have the details.

| CAN ID | Message | What it does |
|---|---|---|
| 0x00xx | SET_DUTY | Runs the motor with a duty cycle from -1 to 1 |
| 0x01xx | SET_CURRENT | Runs the motor with a current in A. Negative is reverse. |
| 0x02xx | SET_CURRENT_BRAKE | Brakes with a current in A |
| 0x03xx | SET_RPM | Runs the motor at a speed in ERPM |
| 0x04xx | SET_POS | Turns the motor to a position in degrees |
| 0x0Axx | SET_CURRENT_REL | As `SET_CURRENT`, from -1 to 1 of the current limit |
| 0x0Bxx | SET_CURRENT_BRAKE_REL | As `SET_CURRENT_BRAKE`, from 0 to 1 of the limit |
| 0x0Cxx | SET_CURRENT_HANDBRAKE | Holds a motor that stands still with a current in A |
| 0x0Dxx | SET_CURRENT_HANDBRAKE_REL | As `SET_CURRENT_HANDBRAKE`, from 0 to 1 of the limit |
| 0x11xx | PING | Asks if the device is there. All VESC-based devices answer with `PONG`. |
| 0x13xx | DETECT_APPLY_ALL_FOC | Measures the motor and applies the settings. **The motor turns.** |
| 0x15xx | CONF_CURRENT_LIMITS | Sets the motor current limits |
| 0x16xx | CONF_STORE_CURRENT_LIMITS | The same, and stores them |
| 0x17xx | CONF_CURRENT_LIMITS_IN | Sets the battery current limits |
| 0x18xx | CONF_STORE_CURRENT_LIMITS_IN | The same, and stores them |
| 0x19xx | CONF_FOC_ERPMS | Sets the openloop and sensorless ERPM |
| 0x1Axx | CONF_STORE_FOC_ERPMS | The same, and stores them |
| 0x1Dxx | CONF_BATTERY_CUT | Sets the battery voltage cutoff |
| 0x1Exx | CONF_STORE_BATTERY_CUT | The same, and stores it |
| 0x1Fxx | SHUTDOWN | Turns the controller off, if its hardware can do that |
| 0x37xx | UPDATE_PID_POS_OFFSET | Tells it which angle the motor has now |
| 0x38xx | POLL_ROTOR_POS | Asks for the angle of the encoder. The answer is the same message with the angle. |
| 0x3Fxx | UPDATE_BAUD | Changes the baud rate of **every device on the bus** |

Messages **from** a motor controller, with its ID. It sends the [status messages](status-messages.md) by itself when they are selected in **App Settings > General**.

| CAN ID | Message | What it has |
|---|---|---|
| 0x09xx | STATUS | Speed, motor current and duty cycle |
| 0x0Exx | STATUS_2 | Ah used and regenerated |
| 0x0Fxx | STATUS_3 | Wh used and regenerated |
| 0x10xx | STATUS_4 | Temperatures of the MOSFETs and the motor, input current and position |
| 0x1Bxx | STATUS_5 | Tachometer and input voltage |
| 0x3Axx | STATUS_6 | Voltages of the ADC inputs, and the PPM input |
| 0x12xx | PONG | Answer to a ping, with the type of the device |
| 0x14xx | DETECT_APPLY_ALL_FOC_RES | Result of the motor detection |

`PONG` and `DETECT_APPLY_ALL_FOC_RES` have the ID of the device that asked, and not that of the motor controller.

### BMS

The BMS sends [these messages](bms.md) by itself, with its ID.

| CAN ID | Message | What it has |
|---|---|---|
| 0x26xx | BMS_V_TOT | Total voltage and the voltage of the charge input |
| 0x27xx | BMS_I | Current, also as measured by the BMS chip |
| 0x28xx | BMS_AH_WH | Ah and Wh counters |
| 0x29xx | BMS_V_CELL | Cell voltages, up to three in each frame |
| 0x2Axx | BMS_BAL | Number of cells, and which of them are balancing |
| 0x2Bxx | BMS_TEMPS | Temperatures, up to three in each frame |
| 0x2Cxx | BMS_HUM | Humidity, pressure and two more temperatures |
| 0x2Dxx | BMS_SOC_SOH_TEMP_STAT | State of charge and health, lowest and highest cell voltage, highest cell temperature, and if it is charging or balancing. Motor controllers use this one for their limits. |
| 0x35xx | BMS_AH_WH_CHG_TOTAL | Ah and Wh charged in total |
| 0x36xx | BMS_AH_WH_DIS_TOTAL | Ah and Wh discharged in total |

### GNSS

A VESC Express with a GNSS receiver sends [these messages](other-messages.md#gnss), with its ID.

| CAN ID | Message | What it has |
|---|---|---|
| 0x3Bxx | GNSS_TIME | Date and time of day in UTC |
| 0x3Cxx | GNSS_LAT | Latitude |
| 0x3Dxx | GNSS_LON | Longitude |
| 0x3Exx | GNSS_ALT_SPEED_HDOP | Height, speed and accuracy |

### IO boards and power switches

These are separate devices with an ID of their own. An IO board has more inputs and outputs, and a power switch connects the battery. Their messages are only in the files with all messages.

| CAN ID | Message | What it does or has |
|---|---|---|
| 0x20xx | IO_BOARD_ADC_1_TO_4 | Voltages of the analog inputs 1 to 4, from the board |
| 0x21xx | IO_BOARD_ADC_5_TO_8 | Voltages of the analog inputs 5 to 8, from the board |
| 0x24xx | IO_BOARD_SET_OUTPUT_DIGITAL | Turns an output of the board on or off |
| 0x25xx | IO_BOARD_SET_OUTPUT_PWM | Sets the duty cycle of an output of the board |
| 0x2Exx | PSW_STAT | Voltages, temperature and state, from the power switch |
| 0x2Fxx | PSW_SWITCH | Turns the power switch on or off |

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
- `SET_CURRENT` and `SET_CURRENT_REL` with an [off delay](motor-control.md#off-delay).

## Good to know

- The motor stops after the [timeout](motor-control.md#keep-sending-the-timeout), so a program that sends a motor command has to repeat it.
- `BMS_V_CELL` and `BMS_TEMPS` are multiplexed: the first byte says which cells or sensors a frame has. The last frame can be shorter than 8 bytes. For that, cantools needs `allow_truncated=True`.
