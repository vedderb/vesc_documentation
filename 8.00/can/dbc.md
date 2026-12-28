---
title: DBC files for the CAN messages
keywords: dbc file, gnss, gps, inject gps, send position, external gps, dbc download, can database, cantools, savvycan, canalyzer, busmaster, pcan, decode can log, import can messages, signals, vcu, data logger
sources: bldc comm/comm_can.c decode_msg comm_can_send_status1, bldc bms.c bms_send_status_can, vesc_tool dbcfile.cpp
---

# DBC files for the CAN messages

A DBC file tells CAN analyzers, loggers and other programs what the bytes of each message mean. These have the messages of the VESC protocol that fit in one frame. They are on GitHub, with buttons to download and to copy them:

| File | Messages |
|---|---|
| [vesc-can-esc.dbc](https://github.com/vedderb/vesc_documentation/blob/main/8.00/can/vesc-can-esc.dbc) | Motor controllers: motor commands, status messages, settings and detection |
| [vesc-can-bms.dbc](https://github.com/vedderb/vesc_documentation/blob/main/8.00/can/vesc-can-bms.dbc) | BMS |
| [vesc-can-gnss.dbc](https://github.com/vedderb/vesc_documentation/blob/main/8.00/can/vesc-can-gnss.dbc) | GNSS, such as GPS: position, height, speed and time |
| [vesc-can.dbc](https://github.com/vedderb/vesc_documentation/blob/main/8.00/can/vesc-can.dbc) | All of them: the ones above, IO boards and power switches |

The messages have the names from the [list of all commands](README.md#all-commands) without `CAN_PACKET_`, such as `STATUS_5` and `SET_CURRENT`. The values are in the units of these pages, so nothing has to be scaled.

## Set the device ID

The ID of the device is a part of the [CAN ID](setup.md#frame-format), and a DBC file has the whole CAN ID of each message. The files are for **device ID 23**. When the ID is another one, programs do not recognize the messages.

Make a copy for each device on the bus, such as one of `vesc-can-esc.dbc` for each motor and one of `vesc-can-bms.dbc` for the BMS. This Python program makes a copy for ID 57:

```python
import re

FILE = "vesc-can-esc.dbc"
DEVICE_ID = 57

text = open(FILE).read()
text = re.sub(r"\b2147\d{6}\b", lambda m: str(int(m[0]) & ~0xFF | DEVICE_ID), text)
open(FILE.replace(".dbc", "-%d.dbc" % DEVICE_ID), "w").write(text)
```

The numbers in the files are `2147483648 + CAN ID`, as DBC files mark extended IDs with the highest bit. `STATUS` from ID 23 has the CAN ID `0x917`, so it is 2147485975.

## Read and send positions

A VESC Express with a GNSS receiver sends its position, when **Status Message Rate** in its settings is above 0. Read it with a copy of `vesc-can-gnss.dbc` that has the ID of the VESC Express.

The same messages can come from another program or device. A VESC Express without a receiver then has a position for its log and its scripts, and scripts on motor controllers can use it too. The device ID does not matter, as long as no other device has it. A VESC Express with a receiver of its own does not use them.

- Send all four messages for each position, in the order that they have in the file.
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
