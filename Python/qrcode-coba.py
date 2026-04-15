import qrcode

# Data yang mau dimasukkan ke QR Code
data = "https://www.hammad.biz.id/resume-saudi"

# Buat QR Code
qr = qrcode.make(data)

# Simpan QR Code sebagai gambar
qr.save("qrcode-resume.png")

print("QR Code berhasil dibuat!")
