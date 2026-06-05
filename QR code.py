import pyqrcode
import webbrowser
import os

print("******** QR code message ***********")

message = input("Enter your message : ")

# Create QR code
qr = pyqrcode.create(message)

# Save as SVG
qr.svg("work.svg", scale=8)

# Open SVG file in browser
path = os.path.abspath("work.svg")
webbrowser.open("file://" + path)
