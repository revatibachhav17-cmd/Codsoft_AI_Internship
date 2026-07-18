import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from transformers import pipeline


# Load caption model
caption_model = pipeline(
    "image-text-to-text",
    model="Salesforce/blip-image-captioning-base"
)


def select_image():

    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Images", "*.jpg *.png *.jpeg")
        ]
    )

    if file_path:

        img = Image.open(file_path)

        img.thumbnail((400,300))

        photo = ImageTk.PhotoImage(img)

        image_label.config(image=photo)
        image_label.image = photo


        result = caption_model(
            img,
            text="Describe this image"
        )

        caption = result[0]["generated_text"]

        caption_label.config(
            text="Caption: " + caption
        )


# GUI
window = tk.Tk()
window.title("Image Captioning AI")
window.geometry("600x600")


title = tk.Label(
    window,
    text="IMAGE CAPTIONING AI",
    font=("Arial",20)
)
title.pack(pady=20)


btn = tk.Button(
    window,
    text="Upload Image",
    command=select_image,
    font=("Arial",14)
)
btn.pack(pady=10)


image_label = tk.Label(window)
image_label.pack()


caption_label = tk.Label(
    window,
    text="Caption appears here",
    font=("Arial",14),
    wraplength=500
)
caption_label.pack(pady=20)


window.mainloop()