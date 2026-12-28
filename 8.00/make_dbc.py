#!/usr/bin/env python3
"""Makes the DBC files in can/dbc from can/vesc-can.dbc, which has all messages for the device ID 23.

Usage: make_dbc.py [--check]

There is a folder for each device ID, as a DBC file has the whole CAN ID of each message, with a file for each kind of
device and one with all of them. Change only vesc-can.dbc and run this after it. With --check nothing is written.
"""
import os, re, shutil, sys

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "can")
# The defaults of the VESC Express, the BMS and RMCore, and those that the page recommends for motor controllers
IDS = [2, 3, 4, *range(20, 31)]
ESC = r"(?!BMS_|IO_BOARD_|PSW_|GNSS_)"
OLD_FIRMWARE = "Do not send SET_CURRENT from this file to firmware 6.00 to 7.00, which then runs the motor with up to the maximum current. "
KINDS = {
    # Name: (what the comment of the file says, the names of its messages)
    "vesc-can": ("", ""),
    "vesc-can-esc": ("Motor controller only. ", ESC),
    "vesc-can-esc-off-delay": ("Motor controller only, with an off delay. " + OLD_FIRMWARE, ESC),
    "vesc-can-bms": ("BMS only. ", r"BMS_"),
    "vesc-can-gnss": ("GNSS only. ", r"GNSS_"),
}

def part(text, about, names):
    """The messages with these names, and the comments, texts and types of their signals"""
    keep = {raw for raw, name in re.findall(r"^BO_ (\d+) (\w+):", text, re.M) if re.match(names, name)}
    res, use = [], True
    for line in text.splitlines(keepends=True):
        raw = re.match(r"(?:BO_|CM_ (?:BO_|SG_)|VAL_|SIG_VALTYPE_) (\d+) ", line)
        if raw:
            use = raw.group(1) in keep
        elif line.startswith("CM_"):
            use, line = True, line.replace('CM_ "', 'CM_ "' + about)
        if use:
            res.append(line)
    return "".join(res)

def with_off_delay(text):
    """SET_CURRENT and SET_CURRENT_REL with 6 bytes. A DBC file can only have one length for each message."""
    text, n = re.subn(r"^(BO_ \d+ SET_CURRENT(?:_REL)?: )4( .*\n SG_ .*\n)", r"""\g<1>6\2 SG_ OffDelay : 39|16@0- (0.001,0) [0|5] "s" Vector__XXX\n""", text, flags=re.M)
    text, m = re.subn(r" With an off delay it has 6 bytes, .*(?=\";)", lambda _: " " + OLD_FIRMWARE.strip(), text)
    assert (n, m) == (2, 1)
    return text

def files():
    text = open(os.path.join(HERE, "vesc-can.dbc")).read()
    res = {}
    for name, how in KINDS.items():
        own = part(text, *how)
        if name.endswith("off-delay"):
            own = with_off_delay(own)
        for i in IDS:
            res["dbc/id-%d/%s-%d.dbc" % (i, name, i)] = re.sub(r"\b2147\d{6}\b", lambda m: str(int(m[0]) & ~0xFF | i), own)
    return res

def on_disk():
    return {os.path.relpath(os.path.join(d, f), HERE): open(os.path.join(d, f)).read()
            for d, _, names in os.walk(os.path.join(HERE, "dbc")) for f in names}

if __name__ == "__main__":
    if "--check" not in sys.argv:
        shutil.rmtree(os.path.join(HERE, "dbc"), ignore_errors=True)
        for name, text in files().items():
            os.makedirs(os.path.dirname(os.path.join(HERE, name)), exist_ok=True)
            open(os.path.join(HERE, name), "w").write(text)
    want, now = files(), on_disk()
    bad = sorted(n for n in want.keys() | now.keys() if want.get(n) != now.get(n))
    print("%d files, %d are not what make_dbc.py makes" % (len(want), len(bad)), *bad, sep="\n")
    sys.exit(len(bad) != 0)
