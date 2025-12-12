import qrcode


qr_code_name= "test"
website_link = f"https://{qr_code_name}.com/"  

qr = qrcode.QRCode(
    version=1,
    box_size=10,
    border=4
)

qr.add_data(website_link)
qr.make(fit=True)


img = qr.make_image(fill_color="black", back_color="white")


output_filename = f"{qr_code_name}.png"
img.save(output_filename)

print("QR Code generated successfully!")
print("Saved as:", output_filename)
print("QR contains this link:", website_link)
