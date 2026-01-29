# python -m pip install qrcode[pil]
# pip install qrcode[pil]

# This code is for basic QR code generation using the qrcode library in Python.

import qrcode
data = """MY name is Albert Einstein.""" 

qr = qrcode.make(data)

qr.save("qr.png")

print("QR code generated and saved as qr.png")