"""Show a real popup: python -m pingpost "Title" "Body" """

import argparse

from pingpost import Message, register, send
from pingpost.windows import WindowsPopup

args = argparse.ArgumentParser(prog="pingpost", description="Show a test popup.")
args.add_argument("title", nargs="?", default="Hello from pingpost")
args.add_argument("body", nargs="?", default="")
chosen = args.parse_args()

popup = WindowsPopup("pingpost")
register("windows", popup)
send(Message(channel="windows", title=chosen.title, body=chosen.body))

print("Handed to Windows.")
if popup.is_muted():
    print("Do Not Disturb is on, so look in the notification centre (Win+N).")
