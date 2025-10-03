import qrcode

def make_qr(data, filename="qrcode.png"):
    img = qrcode.make(data)
    img.save(filename)
    print(f"QR Code saved as {filename}")

if __name__ == "__main__":
    text = input("Enter text/URL to generate QR code: ")
    make_qr(text)
