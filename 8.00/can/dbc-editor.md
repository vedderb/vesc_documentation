---
title: DBC editor and CAN analyzer
keywords: dbc editor, can analyzer, can tools, can sniffer, make a dbc file, create dbc, new dbc file, edit dbc, open dbc, decode can, reverse engineer can, unknown can device, other brand, signal, message, frame layout, bits, start bit, endian, byte order, motorola, intel, factor, offset, float, signed, multiplexed, mux, plot can, candump, can log, new changes, reset, clear, send can frame, send can message, repeat, standard id, extended id, sid, eid, 11 bit, 29 bit, beginner, tutorial
sources: vesc_tool widgets/dbceditor.cpp on_sigAddButton_clicked on_sigTable_cellDoubleClicked on_sigTable_itemChanged on_repeatButton_toggled, vesc_tool pages/pagecananalyzer.cpp on_changesButton_toggled on_openLogButton_clicked on_dbcButton_clicked, vesc_tool dbcfile.cpp valueText toLisp, vesc_express main/comm_can.c comm_can_fwd_frames
---

# DBC editor and CAN analyzer

The page **VESC Dev Tools > CAN Tools** shows what is sent on a CAN-bus as values with a name and a unit, such as 52.4 V. Use it to read VESC-based devices, to find out what a device of another brand sends, and to send values. It needs no programming.

| Word | What it means |
|---|---|
| Frame | What a device sends at a time: a CAN ID and up to 8 bytes |
| CAN ID | The number that tells what is in the frame, such as 0x123. The `0x` says that it is hexadecimal. |
| Signal | One value in the frame, such as a voltage. It has some of the bits of the frame. |
| Message | The description of all frames with one CAN ID: a name and the signals |
| DBC file | A list of messages. Many programs for the CAN-bus can read it. |

This frame of a battery has two signals, the voltage in two bytes and the state of charge in one:

![A frame with the ID 0x123, with a voltage in bytes 0 and 1 and the state of charge in byte 2](img/lispbm-frame.svg)

## Open the page

![The window of VESC Tool with the search and the list of pages on the left, the tabs at the top, and the buttons to connect and for the settings on the right](img/ui-window.svg)

| | Where | What it is for |
|---|---|---|
| 1 | **Search** | Finds pages, settings and buttons by their name |
| 2 | **CAN Tools** | The page, in the list below **VESC Dev Tools** |
| 3 | **Analyzer** and **DBC Editor** | The two tabs of the page that are described here |
| 4 | The plug | Connects to the device that was used last. The page **Connection** has all ways to connect. |
| 5 | The arrows | Up reads the settings from the device, and down writes them. M is for **Motor Settings** and A for **App Settings**. |

## Connect to the bus

VESC Tool needs a device on the bus that passes the frames on to it:

| Device | What to do |
|---|---|
| VESC Express | Connect VESC Tool to it directly, and not over CAN. There is nothing to set. It needs newer firmware than 7.00. |
| Motor controller | Set **App Settings > General > CAN Mode** to **Comm Bridge** and write the settings. The VESC protocol is off in this mode, so set it back to **VESC** afterwards. |

The device needs the same [baud rate](setup.md#baud-rate) as the bus. If the **Analyzer** stays empty, see [CAN troubleshooting](troubleshooting.md#i-do-not-receive-anything).

DBC files can be opened and edited without a connection too.

## Read a device that has a DBC file

![The tab Analyzer with the received frames, their signals and buttons, the plot below them, and Send Frame at the bottom](img/ui-analyzer.svg)

| | In **Analyzer** | What it is for |
|---|---|---|
| 1 | **Received Frames** | A row for each CAN ID, with its signals below it. Bytes that change have a color. |
| 2 | Boxes | Plot a signal |
| 3 | **Clear**, **Open** and **Save** | Remove the frames, or keep them in a file |
| 4 | **New Changes** | Only shows the frames that [react to something](#find-out-what-a-device-sends) |
| 5 | **Open in DBC Editor** | Shows the selected frame in the other tab |
| 6 | Plot | The signals with a checked box. It is hidden when there are none. |
| 7 | **Send Frame** | Sends bytes, see [Send a message](#send-a-message) |

To see the values:

1. Get the file. For VESC-based devices, choose it by [the ID of the device](dbc.md#choose-the-files).
2. Press **Open** in **DBC Editor**, or drop the file on the window.
3. Go to **Analyzer**. Each CAN ID has a row. Those in the file have a name, and their signals and values are below them.
4. Check the box of a signal to plot it.

Rows without a name are not in the file. When that is all of them, the file is often for another device ID. The editor has one file open at a time.

## Make a DBC file

![The tab DBC Editor with the messages, the frame layout and the comment at the top, and the signals at the bottom](img/ui-dbc-editor.svg)

| | In **DBC Editor** | What it is for |
|---|---|---|
| 1 | **Table**, **Text** and **LispBM** | The messages in tables as here, the file as text, or [code for scripts](#logs-scripts-and-documents) |
| 2 | **Filter messages** | Type a part of an ID, name, sender, comment or signal to only show those messages |
| 3 | File buttons | **New**, **Open**, **Recent**, **Save**, **Save As** and **PDF** |
| 4 | **Messages** | All messages in the file. The other parts show the one that is selected. |
| 5 | **Frame Layout** | The bits of the message, with its signals in color |
| 6 | Comment and **Values** | Texts about the message or signal, and names for its numbers |
| 7 | **Signals** | The signals of the message and their values |
| 8 | **Repeat** and **Send** | [Send the message](#send-a-message) |

This example is for the battery above. It sends the ID 0x123 with the bytes `02 0C 57`, and its manual says: bytes 0 and 1 are the voltage in steps of 0.1 V with the highest byte first, and byte 2 is the state of charge in %. If there is no manual, see [how to find out](#find-out-what-a-device-sends).

### Add the message

1. If another file is open in **DBC Editor**, save it when it has changes, and press **New**.
2. Select the row of the frame in **Analyzer** and press **Open in DBC Editor**. That adds a message with the name `Msg_123`.
3. Double click on the name and type a better one, such as `Battery`.

If the device is not connected, press **Add** below **Messages** and type the ID. Double click on **Type** to choose which kind of ID it is:

| Type | Highest ID | Shown as |
|---|---|---|
| Standard | 0x7FF (11 bits) | 0x123 |
| Extended | 0x1FFFFFFF (29 bits) | 0x00000123 |

The same number in both is two different messages. If you choose the wrong one, no values show up. The VESC protocol only has extended IDs.

### Add the signals

**Frame Layout** shows the bits of the message. Each row is a byte, with bit 7 on the left and bit 0 on the right. Bits that were seen to change have a tint.

1. Drag from bit 0 to bit 15. The two bytes of the voltage now have an outline. This only marks them.
2. Right click on them and choose **Add Signal**, or press **Add** below **Signals**.
3. Do the same with bits 16 to 23 for the state of charge.

### Describe the signals

Double click on the cells of the table **Signals** to change them. **Endian** and **Sign** go to the next choice with each double click. Change the voltage to **Big**, as its highest byte comes first. Its **Start** then changes from 0 to 7 by itself.

| Name | Start | Bits | Endian | Sign | Factor | Unit | Value |
|---|---|---|---|---|---|---|---|
| Voltage | 7 | 16 | Big | Unsigned | 0.1 | V | 52.4 V |
| SOC | 16 | 8 | Little | Unsigned | 1 | % | 87 % |

**Value** has the value from the frame that came last, so you see right away if it is correct. Compare it with something that you know, such as a multimeter or the display of the device. Then press **Save**.

### Endian and Start

A value of two or more bytes is sent in one of two orders, with the lowest byte first (Little) or the highest byte first (Big). Double click on **Endian** to change it. The signal keeps its bytes.

**Start** is the number of a bit in **Frame Layout**. Which one depends on the order, so it changes too. You only need this table to type it yourself:

| Endian | First byte in the frame | Start | Bytes 0 and 1 | Bytes 2 and 3 |
|---|---|---|---|---|
| Little | The lowest | The lowest bit, 8 × byte | 0 | 16 |
| Big | The highest | The highest bit, 8 × byte + 7 | 7 | 23 |

![The bits of the voltage are 0 to 15. It starts at bit 7 with Big and at bit 0 with Little.](img/dbc-bits.svg)

A new signal is Little. The VESC protocol is Big, and many other devices are Little. For a signal within one byte the order makes no difference.

## When a value is wrong

The value is the number in the bits × **Factor** + **Offset**.

| What you see | Try |
|---|---|
| It jumps a lot when the real value changes a little | The other [**Endian**](#endian-and-start) |
| It is 10, 100 or 1000 times too large | **Factor** 0.1, 0.01 or 0.001 |
| A number such as 65535 instead of a small negative one | **Sign** on Signed |
| About 1 000 000 000 instead of a small value, with 32 bits | **Sign** on Float |
| It is always wrong by the same amount | **Offset**, which is often -40 for temperatures |

Float is a number with decimals that some devices send, such as the voltage and current in the [BMS messages](bms.md). It needs 32 or 64 bits.

## Find out what a device sends

1. Let the device run for a while, without touching it.
2. Press **New Changes** in **Analyzer**. All frames disappear. From now on, only those are shown where a bit changes that never changed before.
3. Do one thing with the device, such as pressing a button or turning the throttle. The frames that react show up, with the new changes in color.
4. Select one and press **Open in DBC Editor**. In **Frame Layout**, the bits that changed have a tint. Mark those that belong together and add a signal.

### Start over

VESC Tool remembers every bit that has changed since the last **Clear**, also while **New Changes** is off. Those bits do not bring a frame back.

| What you want | What to do |
|---|---|
| Try the next thing | Turn **New Changes** off and on. The frames disappear again. |
| Try the same thing again | Turn **New Changes** off, press **Clear**, let the device run for a while, and turn it on. Otherwise nothing shows up, as its bits are known already. |

If you press **Clear** while **New Changes** is on, all frames show up again, as each of them counts as new.

## Send a message

**A motor command makes the motor run.** Lift the wheel off the ground first, and start with a low value.

1. Select the message in **DBC Editor** and type a value in the column **Value**. That does not send it, and does not change the file.
2. Press **Send** to send it once. **Repeat** sends it again and again, every **Cycle ms** or every 100 ms when that is empty. It stops when you press it again, choose another message or leave the page.

Signals without a typed value are sent as they were in the last frame, or as 0. A motor stops when its command does not come [again and again](motor-control.md#keep-sending-the-timeout), so use **Repeat** for those.

Messages go to the other devices on the bus, and not to the one that VESC Tool is connected to.

**Send Frame** in **Analyzer** sends bytes without a DBC file. The data ends before the first byte that is -1. The analyzer only lists received frames, and not the ones that VESC Tool sends.

## The other fields

| Field | What it is for |
|---|---|
| **DLC** | The number of bytes of the message |
| **Cycle ms** | The time between two frames, which **Repeat** uses |
| **Min** and **Max** | The range of the value, as information for the reader |
| **Sender** and **Receivers** | The devices that send and use it, also as information |
| **Values** | Names for numbers, with one on each line, such as `0 Off` and `1 On`. The value then shows as `On (1)`. |
| **Comment** | A text about the signal that is selected, or about the message when none is |
| **Mux** | For messages that have other signals in the same bits from time to time. The signal that tells which ones has `M`, and the others have its value, such as `m0` and `m1`. |

## Logs, scripts and documents

| Button | What it does |
|---|---|
| **Save** and **Open** in **Analyzer** | Store the received frames in a file and show them again later, also without a device. The format is that of `candump`. |
| **Text** | Shows the DBC file as text, which can be edited |
| **LispBM** | Shows code for [LispBM scripts](lispbm.md) that send and read the messages in the table. Float signals with 64 bits are left out. |
| **PDF** | Makes a document with the messages in the table |
