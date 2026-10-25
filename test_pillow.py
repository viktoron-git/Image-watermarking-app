from tkinter import *
from tkinter import ttk, filedialog, messagebox
from PIL import ImageTk, Image, ImageDraw, ImageFont

from PIL.Image import alpha_composite

window = Tk()
window.title("Image Watermarking App")

original = None
watermarked_img = None
preview_img = None
preview_base = None

def browse_images():
    # configure the files types
    global original,preview_base
    filetype = [("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")]
    selected_filepath = filedialog.askopenfilename(
        title='Select Image to Edit',
        filetypes=filetype
    )
    if not selected_filepath:
       return
    original = Image.open(selected_filepath).convert('RGBA')
    preview_base = original.copy()
    preview_base.thumbnail((600, 400))
    apply_watermark()

def show_preview(img):
   global preview_img
   thumb = img.copy()
   thumb.thumbnail((600, 400))
   preview_img = ImageTk.PhotoImage(thumb)
   img_label.config(image=preview_img)

def apply_watermark(*args):
    global watermarked_img
    if preview_base is None:
        return

    watermarked_img = make_watermarked(preview_base,text_entry.get(),int(opacity_scale.get()))
    show_preview(watermarked_img)

def make_watermarked(base, text, opacity):
    overlay = Image.new('RGBA', base.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)

    size = max(base.width // 15, 20)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", size)
    except OSError:
        font = ImageFont.load_default(size)

    left, top, right, bottom = draw.textbbox((0, 0), text, font=font)
    x = base.width - right - 20
    y = base.height - bottom - 20
    draw.text((x, y), text, font=font, fill=(255, 255, 255, opacity))
    return alpha_composite(base, overlay)

def save_image():
    if original is None:
        messagebox.showwarning("Nothing to save", "Apply a watermark first.")
        return
    path = filedialog.asksaveasfilename(
        defaultextension=".png", filetypes=[("PNG", "*.png")]
    )
    if path:
        full = make_watermarked(original, text_entry.get(), int(opacity_scale.get()))
        full.save(path)


upload_btn = Button(window, text='Upload Image ⬆', command=browse_images)
upload_btn.grid(row=0, column=0)

text_entry = Entry(window, width=30)
text_entry.insert(0, 'viktor.dev')
text_entry.grid(row=0, column=1)

img_label = Label(window, text="No Image loaded yet", bg="grey")
img_label.grid(row=1, columnspan=4, column=0)

apply_btn = Button(window, text='Apply Watermark', command=apply_watermark )
apply_btn.grid(row=0, column=2)

quit_btn = Button(window, text='quit app', padx=10, command=window.quit)
quit_btn.grid(row=3,column=1)

Button(window, text='Save Image', command=save_image).grid(row=3, column=2, padx=(10, 0))

opacity_scale = Scale(window, from_=0, to=255, orient='horizontal', label="Opacity", command=apply_watermark)
opacity_scale.set(140)
opacity_scale.grid(row=3, column=0, sticky='ew')

window.mainloop()