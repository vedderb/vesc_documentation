---
title: DroneCAN (UAVCAN)
keywords: dronecan, uavcan, drone, ardupilot, px4, pixhawk, flight controller, autopilot, node id, esc index, raw command, rawcommand, rpmcommand, esc status, rtdata, dronecan gui, getset, parameters, firmware update over can, beginfirmwareupdate, packfirmware
sources: bldc libcanard/canard_driver.c, bldc comm/comm_can.c cancom_process_thread, bldc hwconf/hw.c hw_id_from_uuid, vesc_tool main.cpp packFirmware
---

# DroneCAN (UAVCAN)

Motor controllers can be used as ESCs on a DroneCAN bus, for example with a flight controller. DroneCAN is the newer name of UAVCAN v0, and the settings in VESC Tool still use the old one. Cyphal, which was called UAVCAN v1, is a different protocol and is not supported.

## Setup

These are in VESC Tool under **App Settings > General**.

| Setting | Default | What to set |
|---|---|---|
| CAN Mode | VESC | **UAVCAN**, or the experimental **UAVCAN and VESC** |
| CAN Baud Rate | 500 kbit/s | The same as the other devices. DroneCAN normally uses **1 Mbit/s**. |
| VESC ID | Different for each controller | This is the node ID, which has to be from **1 to 127** for DroneCAN. Every device needs its own. |
| UAVCAN ESC Index | 0 | Which value in the throttle commands is for this controller. The first one is 0. |
| UAVCAN Raw Throttle Mode | Current Control | What the raw throttle does, see [below](#throttle) |
| UAVCAN Raw RPM Max | 50000 | The **ERPM** at full throttle in the mode RPM Control |
| UAVCAN Status Current Mode | Motor Current | Whether the motor current or the input current is sent in the status |
| Can Status Rate 1 | 50 Hz | How often the status is sent |

- The controller does not get a node ID from the bus (dynamic node ID allocation), so set it here.
- Restart the controller after changing the VESC ID. Until then it keeps the old one on the DroneCAN bus.
- Controllers with two motors are one node. The second motor uses the next ESC index, so with index 2 the motors are 2 and 3.

### The two modes

With **UAVCAN** the VESC protocol is off. VESC Tool does not reach other controllers over the CAN-bus, and LispBM scripts do not receive CAN frames. Connect to each controller over USB to change its settings.

With **UAVCAN and VESC** the frames that are not DroneCAN are handled as [VESC commands](motor-control.md). The controller does not send VESC [status messages](status-messages.md) by itself, and scanning for other devices from it does not work.

## Throttle

| Message | ID | What it does |
|---|---|---|
| `uavcan.equipment.esc.RawCommand` | 1030 | Throttle from -8192 to 8191, which is -1.0 to 1.0. The mode decides what it means. |
| `uavcan.equipment.esc.RPMCommand` | 1031 | Speed control |

| UAVCAN Raw Throttle Mode | Above 0 | Below 0 |
|---|---|---|
| Current Control | Part of the maximum motor current | The same backwards. Brakes first, and then runs the motor in reverse. |
| Current No Reverse Brake | Part of the maximum motor current | Brakes, and never runs the motor in reverse |
| Duty Cycle Control | Duty cycle | Duty cycle in reverse |
| RPM Control | Part of **UAVCAN Raw RPM Max** | The same in reverse |

- **The speed in `RPMCommand` is the RPM of the motor**, as in the status message, and not ERPM. **Motor Poles** in the motor settings has to be right for it. Before firmware 8.00 it was [ERPM](motor-control.md#erpm-is-not-rpm), so a system that was made for older firmware and sends ERPM runs the motor too fast.
- **UAVCAN Raw RPM Max** is ERPM.
- Speed control needs speed PID gains that fit the motor.
- Keep sending the command, as the motor is switched off after the [timeout](motor-control.md#keep-sending-the-timeout).
- The raw command turns off the output of apps such as PPM and ADC for 100 ms each time. `RPMCommand` does not do that, so turn off other apps that control the motor.

The firmware does not use the arming messages of DroneCAN. It follows every throttle command that it receives.

LispBM scripts can read the last command of both kinds with `uavcan-last-rawcmd` and `uavcan-last-rpmcmd`.

## What the controller sends

| Message | ID | How often |
|---|---|---|
| `uavcan.protocol.NodeStatus` | 341 | Once per second |
| `uavcan.equipment.esc.Status` | 1034 | At **Can Status Rate 1**, also when no messages are selected for it |
| `vesc.RTData` | 20601 | At rate 1 or 2, when **Status 1** is selected in **Can Messages Rate 1** or **2** |

With two motors `esc.Status` is sent for each of them. Its fields are:

| Field | Content |
|---|---|
| `error_count` | The [fault code](../faults/README.md) that is active now, and not a count. 0 is no fault. |
| `voltage` | Input voltage, V |
| `current` | Motor or input current, A, see **UAVCAN Status Current Mode** |
| `temperature` | The higher one of the MOSFETs and the motor, K |
| `rpm` | Speed of the motor. **Motor Poles** in the motor settings has to be right for it. |
| `power_rating_pct` | Motor current in percent of the maximum motor current |
| `esc_index` | ESC index |

`vesc.RTData` is a message of its own with more values, such as all temperatures, the duty cycle and the energy. Other programs need its definition, [20601.RTData.uavcan](https://github.com/vedderb/bldc/blob/master/libcanard/dsdl/definitions/vesc/20601.RTData.uavcan), in a folder with the name `vesc`. It is long, so choose a low rate.

## Requests

| Request | ID | What it does |
|---|---|---|
| `uavcan.protocol.GetNodeInfo` | 1 | Name, firmware version and unique ID. The name is `org.vesc.` and the name of the hardware. |
| `uavcan.protocol.RestartNode` | 5 | Restarts the controller |
| `uavcan.protocol.param.GetSet` | 11 | Reads and writes the parameters below |
| `uavcan.protocol.file.BeginFirmwareUpdate` | 40 | Starts a [firmware update](#firmware-update) |

### Parameters

Only these can be changed over DroneCAN. Use VESC Tool for the other settings.

| Name | Setting |
|---|---|
| `can_baud_rate` | CAN Baud Rate: 0 is 125, 1 is 250, 2 is 500 and 3 is 1000 kbit/s |
| `can_status_rate_1`, `can_status_rate_2` | Can Status Rate 1 and 2, Hz |
| `can_status_msgs_r1`, `can_status_msgs_r2` | Can Messages Rate 1 and 2, one bit for each message. 1 is Status 1. |
| `can_esc_index` | UAVCAN ESC Index |
| `controller_id` | VESC ID |
| `ctl_dir` | Invert Motor Direction, 0 or 1 |

- They are integers, and are stored as soon as they are written. There is no command for saving them.
- **Only write them when the motor stands still**, as it is released while they are stored.
- Values outside the limits that the controller reports are ignored. The answer always has the value that is used, so compare it with the one that was sent.

## Firmware update

> **Warning: updating the firmware over DroneCAN has not been tested with a DroneCAN tool in this version.** Only parts of it have been tested on a computer. Have another way to update the controller, such as USB, and do not rely on it for controllers that are hard to reach.

This is how it works in the firmware:

1. The file has to be packed for the bootloader. VESC Tool does that on the command line:

   ```bash
   vesc_tool --packFirmware firmware.bin:firmware_packed.bin
   ```

   Files that are not packed and compressed are refused.
2. The DroneCAN tool sends `BeginFirmwareUpdate` and then works as the file server. The controller stops the motor and the LispBM script, erases the space for the new firmware and reads the file in pieces.
3. When the size and the checksum are right, the controller starts the bootloader after half a second. The bootloader installs the firmware. It has to be on the controller already, see the bootloader tab of the firmware page in VESC Tool.

- **The controller does not check that the firmware is for its hardware.** Firmware for other hardware can damage it. Compare the name from `GetNodeInfo` with the firmware first.
- Never start an update when the motor is in use, as the motor is released.
- Another `BeginFirmwareUpdate` during the update is answered with `ERROR_IN_PROGRESS`, and the update goes on.

## When it does not work

- **The node is not found:** check the baud rate and that the VESC ID is from 1 to 127, and restart the controller after changing it. See also [CAN troubleshooting](troubleshooting.md).
- **The motor does not react:** the command must have a value for the ESC index of the controller. With index 3 it needs at least four values.
- **More information:** the terminal command `uavcan_debug 4` in VESC Tool prints what is received, and `uavcan_debug 0` turns that off.
