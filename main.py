from customtkinter import *
from PIL import Image, ImageFilter, ImageEnhance
from matplotlib.textpath import text_to_path

w=CTk()
w.geometry("400x400")
w.title("Ізраїльський редактор фотографій євреїв")
set_default_color_theme("blue")

img = Image.open("dfg.jpeg")
img_ctk = CTkImage(light_image=img, size=(400, 400))

label_img = CTkLabel(w, text="", image=img_ctk)
label_img.pack(pady=100)

set_frame = CTkFrame(w)
set_frame.pack(side="bottom", pady=20)

angle_img = 0
def rotate_image():
    global angle_img, rotate_image
    if angle_img <= 360:
        angle_img += 90
        image_ctk.configure(light_image=image.rotate(angle_img))
    else:
        angle_img = 0
    label_ing,configure(image=image_ctk)
def block_white():
    global img
    image = image.convert("L")
    image_ctk.configure(light_image=image)
    label_img.configure(image=image_ctk)

def blur_img():
    global image
    image = image.filter(ImageFilter.BLUR)
    image_ctk.configure(light_image=image)
    label_img.configure(image=image_ctk)

def enhance_contrast(value):
    global image
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(value/50)
    label_img.configure(image=image_ctk)

btn_rotate = CTkButton(set_frame, text="Повернути на 90 градусів", command=rotate_image)
btn_rotate.grid(row=0, column=0, padx=10)

btn_1= CTkButton(set_frame, text="ЧБ", command=block_white)
btn_1.grid(row=0, column=1, padx=10)

btn_blur = CTkButton(set_frame, text="Розмиття", command=blur_img)
btn_blur.grid(row=0, column=2, padx=10)

label = CTkLabel(set_frame, text="Контраст")
label.grid(row=1, column=0)

slide_enchance = CTkSlider(set_frame, from_=0, to=180, command=enhance_contrast)
slide_enchance.grid(row=1, column=1, pady=5)

w.mainloop()
