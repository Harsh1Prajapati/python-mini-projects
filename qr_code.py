import qrcode

link = input("Link or text for the QR code: ").strip()
if link:
    qrcode.make(link).save("qr-code.png")
    print("Saved as qr-code.png")
else:
    print("Nothing was entered.")