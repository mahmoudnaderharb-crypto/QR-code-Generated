
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import qrcode
import re
import os
import webbrowser


# COLORS
BG = "#0F172A"
CARD = "#1E293B"
BLUE = "#2563EB"
WHITE = "#F8FAFC"
MUTED = "#94A3B8"
GREEN = "#10B981"


class QRCodeGenerator:

    def __init__(self, root):
        self.root = root

        self.root.title("QR Code Generator | Mahmoud Nader Harb")
        self.root.geometry("620x720")
        self.root.configure(bg=BG)
        self.root.resizable(False, False)

        self.qr_image = None
        self.preview_image = None

        self.create_interface()

    def create_interface(self):

        # HEADER
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", pady=(35, 15))

        tk.Label(
            header,
            text="QR CODE GENERATOR",
            font=("Segoe UI", 25, "bold"),
            fg=WHITE,
            bg=BG
        ).pack()

        tk.Label(
            header,
            text="Create beautiful QR codes instantly",
            font=("Segoe UI", 11),
            fg=MUTED,
            bg=BG
        ).pack(pady=8)

        # MAIN CARD
        card = tk.Frame(
            self.root,
            bg=CARD,
            padx=30,
            pady=25
        )
        card.pack(fill="x", padx=35, pady=15)

        tk.Label(
            card,
            text="Enter your link",
            font=("Segoe UI", 12, "bold"),
            fg=WHITE,
            bg=CARD
        ).pack(anchor="w")

        self.url_entry = tk.Entry(
            card,
            font=("Segoe UI", 12),
            bg="#334155",
            fg=WHITE,
            insertbackground=WHITE,
            relief="flat",
            bd=0
        )
        self.url_entry.pack(fill="x", ipady=13, pady=12)

        self.url_entry.bind(
            "<Return>",
            lambda event: self.generate_qr()
        )

        # GENERATE BUTTON
        self.generate_btn = tk.Button(
            card,
            text="Generate QR Code",
            command=self.generate_qr,
            font=("Segoe UI", 12, "bold"),
            bg=BLUE,
            fg=WHITE,
            activebackground="#1D4ED8",
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            pady=12
        )
        self.generate_btn.pack(fill="x", pady=8)

        # PREVIEW AREA
        preview_card = tk.Frame(
            self.root,
            bg=CARD,
            padx=20,
            pady=15
        )
        preview_card.pack(fill="both", expand=True, padx=35, pady=10)

        tk.Label(
            preview_card,
            text="QR CODE PREVIEW",
            font=("Segoe UI", 11, "bold"),
            fg=WHITE,
            bg=CARD
        ).pack(pady=8)

        self.preview = tk.Label(
            preview_card,
            text="Your QR Code will appear here",
            font=("Segoe UI", 11),
            fg=MUTED,
            bg=CARD
        )
        self.preview.pack(expand=True)

        # SAVE BUTTON
        self.save_btn = tk.Button(
            preview_card,
            text="Save QR Code",
            command=self.save_qr,
            font=("Segoe UI", 11, "bold"),
            bg=GREEN,
            fg=WHITE,
            activebackground="#059669",
            activeforeground=WHITE,
            relief="flat",
            cursor="hand2",
            pady=10
        )
        self.save_btn.pack(fill="x", pady=(10, 5))

        # STATUS
        self.status = tk.Label(
            self.root,
            text="Ready to generate your QR Code",
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=BG
        )
        self.status.pack(pady=8)

        # FOOTER / DEVELOPER NAME
        footer = tk.Frame(self.root, bg=BG)
        footer.pack(fill="x", pady=(5, 18))

        tk.Label(
            footer,
            text="Developed by",
            font=("Segoe UI", 9),
            fg=MUTED,
            bg=BG
        ).pack()

        tk.Label(
            footer,
            text="ENG / Mahmoud Nader Harb",
            font=("Segoe UI", 11, "bold"),
            fg="#60A5FA",
            bg=BG
        ).pack(pady=3)

        self.linkedin_btn = tk.Button(
    footer,
    text="Connect with me on LinkedIn",
    command=lambda: webbrowser.open(
        "https://www.linkedin.com/in/mahmoud-nader-xx-347b1a3ab"
    ),
    font=("Segoe UI", 9, "bold"),
    fg="#60A5FA",
    bg=BG,
    activebackground=BG,
    activeforeground="#93C5FD",
    relief="flat",
    cursor="hand2"
)

        self.linkedin_btn.pack(pady=5)


    def generate_qr(self):

        url = self.url_entry.get().strip()

        if not url:
            messagebox.showwarning(
                "Warning",
                "Please enter a link first!"
            )
            return

        if not re.match(r"^https?://\S+$", url, re.IGNORECASE):
            messagebox.showwarning(
                "Invalid URL",
                "Enter a valid link starting with http:// or https://"
            )
            return

        try:
            qr = qrcode.QRCode(
                version=None,
                box_size=10,
                border=4
            )

            qr.add_data(url)
            qr.make(fit=True)

            self.qr_image = qr.make_image(
                fill_color="black",
                back_color="white"
            ).convert("RGB")

            preview = self.qr_image.copy()
            preview.thumbnail((220, 220))

            self.preview_image = ImageTk.PhotoImage(preview)

            self.preview.config(
                image=self.preview_image,
                text=""
            )

            self.status.config(
                text="QR Code generated successfully!",
                fg=GREEN
            )

        except Exception as error:
            messagebox.showerror("Error", str(error))

    def save_qr(self):

        if self.qr_image is None:
            messagebox.showwarning(
                "Warning",
                "Generate a QR Code first!"
            )
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            initialfile="my_qr_code.png",
            filetypes=[("PNG Image", "*.png")]
        )

        if path:
            self.qr_image.save(path)

            self.status.config(
                text="QR Code saved successfully!",
                fg=GREEN
            )

            messagebox.showinfo(
                "Success",
                "Your QR Code has been saved!"
            )


if __name__ == "__main__":

    root = tk.Tk()

    app = QRCodeGenerator(root)

    root.mainloop()
