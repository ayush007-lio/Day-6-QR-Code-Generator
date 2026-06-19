import qrcode
import os

os.makedirs("output", exist_ok=True)

print("===== QR CODE GENERATOR =====")

data = input("Enter text or URL: ")

file_name = input(
    "Enter file name (without extension): "
)

qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=5
)

qr.add_data(data)
qr.make(fit=True)

img = qr.make_image(
    fill_color="black",
    back_color="white"
)

save_path = f"output/{file_name}.png"

img.save(save_path)

print(
    f"\nQR Code saved successfully at:\n{save_path}"
)