#!/usr/bin/env python3
"""Makes the DBC files for the ESC, the BMS and GNSS from can/vesc-can.dbc, which has all messages.

Usage: split_dbc.py [--check]

Change only vesc-can.dbc and run this after it. With --check the files are compared and not written.
"""
import os, re, sys

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "can")
FILES = {
    # Name: (what the comment of the file says, the names of its messages)
    "vesc-can-esc.dbc": ("Motor controller only", r"(?!BMS_|IO_BOARD_|PSW_|GNSS_)"),
    "vesc-can-bms.dbc": ("BMS only", r"BMS_"),
    "vesc-can-gnss.dbc": ("GNSS only", r"GNSS_"),
}

def split(text, about, names):
    """The messages with these names, and the comments, texts and types of their signals"""
    keep = {raw for raw, name in re.findall(r"^BO_ (\d+) (\w+):", text, re.M) if re.match(names, name)}
    res = []
    for part in re.split(r"(?<=\n\n)(?=BO_ )", text):
        if part.startswith("BO_ "):
            message, rest = part.split("\n\n", 1)
            res.append(message + "\n\n" if message.split()[1] in keep else "")
            part = rest
        for line in part.splitlines(keepends=True):
            raw = re.match(r"(?:CM_ (?:BO_|SG_)|VAL_|SIG_VALTYPE_) (\d+) ", line)
            if not raw or raw.group(1) in keep:
                res.append(re.sub(r'^CM_ "', 'CM_ "%s. ' % about, line))
    return "".join(res)

def files():
    text = open(os.path.join(HERE, "vesc-can.dbc")).read()
    return {name: split(text, *how) for name, how in FILES.items()}

if __name__ == "__main__":
    bad = 0
    for name, text in files().items():
        path = os.path.join(HERE, name)
        if "--check" not in sys.argv:
            open(path, "w").write(text)
        elif not os.path.exists(path) or open(path).read() != text:
            bad += 1
            print("BAD", name, "is not what split_dbc.py makes")
    print("%d files, %d bad" % (len(FILES), bad))
    sys.exit(bad != 0)
