import qrcode
from tkinter import Tk, Label, Button, Entry, StringVar, filedialog, messagebox
from PIL import Image, ImageTk

def generate_qr():
    data = qr_data.get()
    if not data.strip():
        messagebox.showwarning("⚠️ Warning", "Please enter data for QR code.")
        return
    
    try:
        # Generate QR Code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(data)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        
        # Save as PNG
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Files", "*.png")],
            title="Save QR Code As"
        )
        if file_path:
            img.save(file_path)
            messagebox.showinfo("✅ Success", f"QR Code saved at:\n{file_path}")

            # Show QR in GUI
            preview_img = Image.open(file_path).resize((200, 200))
            preview_img = ImageTk.PhotoImage(preview_img)
            qr_label.config(image=preview_img)
            qr_label.image = preview_img

    except Exception as e:
        messagebox.showerror("❌ Error", f"Failed to generate QR Code.\nError: {e}")

# ----------------- GUI -----------------
root = Tk()
root.title("🔲 QR Code Generator")
root.geometry("500x400")
root.resizable(False, False)

qr_data = StringVar()

Label(root, text="Enter Data for QR Code:", font=("Arial", 12)).pack(pady=10)

Entry(root, textvariable=qr_data, width=40, font=("Arial", 11)).pack(pady=5)

Button(root, text="🚀 Generate QR Code", command=generate_qr,
       font=("Arial", 11), bg="#4CAF50", fg="white", width=20).pack(pady=15)

qr_label = Label(root)
qr_label.pack(pady=20)

Button(root, text="❌ Exit", command=root.quit,
       font=("Arial", 11), bg="#f44336", fg="white", width=20).pack(pady=10)

root.mainloop()
