import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image, ImageFont, ImageDraw, ImageTk
import requests
from io import BytesIO
import random

# ================= Setup =================
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("dark-blue")

current_image = None

# ================= Meme Functions =================
def get_random_meme():
    try:
        response = requests.get("https://api.imgflip.com/get_memes").json()
        memes = response['data']['memes']
        meme = random.choice(memes)
        img_url = meme['url']
        img_response = requests.get(img_url)
        img = Image.open(BytesIO(img_response.content))
        return img
    except:
        messagebox.showerror("Error", "Failed to fetch meme template")
        return None

def add_text_to_meme(img, top_text, bottom_text):
    draw = ImageDraw.Draw(img)
    font_size = max(20, img.width // 12)
    try:
        font = ImageFont.truetype("arial.ttf", font_size)
    except:
        font = ImageFont.load_default()

    w, h = draw.textsize(top_text, font=font)
    draw.text(((img.width - w)/2, 10), top_text, font=font, fill="white", stroke_width=2, stroke_fill="black")

    w, h = draw.textsize(bottom_text, font=font)
    draw.text(((img.width - w)/2, img.height - h - 10), bottom_text, font=font, fill="white", stroke_width=2, stroke_fill="black")

    return img

def show_image(img):
    img_resized = img.copy()
    img_resized.thumbnail((450, 450))
    tk_img = ImageTk.PhotoImage(img_resized)
    image_label.configure(image=tk_img)
    image_label.image = tk_img

def update_preview(event=None):
    if current_image:
        top_text = top_entry.get()
        bottom_text = bottom_entry.get()
        preview_img = add_text_to_meme(current_image.copy(), top_text, bottom_text)
        show_image(preview_img)

def upload_image():
    global current_image
    path = filedialog.askopenfilename(filetypes=[("Image Files","*.png *.jpg *.jpeg")])
    if path:
        current_image = Image.open(path)
        show_image(current_image)
        update_preview()

def random_image():
    global current_image
    current_image = get_random_meme()
    if current_image:
        show_image(current_image)
        update_preview()

def save_meme():
    if not current_image:
        messagebox.showwarning("Warning", "Please select or generate a meme first")
        return
    top_text = top_entry.get()
    bottom_text = bottom_entry.get()
    meme = add_text_to_meme(current_image.copy(), top_text, bottom_text)
    path = filedialog.asksaveasfilename(defaultextension=".png",
                                        filetypes=[("PNG Image","*.png"),("JPEG Image","*.jpg")])
    if path:
        meme.save(path)
        messagebox.showinfo("Saved", f"Meme saved successfully at:\n{path}")

# ================= Hover Effects =================
def on_enter(btn):
    btn.configure(fg_color="white", text_color="#1c1c2e", font=ctk.CTkFont(size=12, weight="bold"))

def on_leave(btn, color):
    btn.configure(fg_color=color, text_color="white", font=ctk.CTkFont(size=11, weight="normal"))

# ================= GUI Layout =================
root = ctk.CTk()
root.title("Hash&ke Meme Generator ")
root.geometry("600x820")
root.minsize(520,720)

title = ctk.CTkLabel(root, text="🎨 Hash&ke Meme Generator ", font=ctk.CTkFont(size=28, weight="bold"))
title.pack(pady=15)

image_frame = ctk.CTkFrame(root, corner_radius=20)
image_frame.pack(pady=10)
image_label = ctk.CTkLabel(image_frame, text="")
image_label.pack(padx=10, pady=10)

top_entry = ctk.CTkEntry(root, placeholder_text="Top Text", width=400)
top_entry.pack(pady=5)
top_entry.bind("<KeyRelease>", update_preview)

bottom_entry = ctk.CTkEntry(root, placeholder_text="Bottom Text", width=400)
bottom_entry.pack(pady=5)
bottom_entry.bind("<KeyRelease>", update_preview)

button_frame = ctk.CTkFrame(root, corner_radius=20)
button_frame.pack(pady=20, padx=10)

# Upload Button
upload_btn = ctk.CTkButton(button_frame, text="Upload Image", command=upload_image, width=150, fg_color="#2980b9")
upload_btn.grid(row=0, column=0, padx=10, pady=5)
upload_btn.bind("<Enter>", lambda e: on_enter(upload_btn))
upload_btn.bind("<Leave>", lambda e: on_leave(upload_btn, "#2980b9"))

# Random Button
random_btn = ctk.CTkButton(button_frame, text="Random Meme", command=random_image, width=150, fg_color="#27ae60")
random_btn.grid(row=0, column=1, padx=10, pady=5)
random_btn.bind("<Enter>", lambda e: on_enter(random_btn))
random_btn.bind("<Leave>", lambda e: on_leave(random_btn, "#27ae60"))

# Preview & Save
generate_btn = ctk.CTkButton(root, text="Preview Meme", command=update_preview, width=400, fg_color="#e67e22")
generate_btn.pack(pady=10)
generate_btn.bind("<Enter>", lambda e: on_enter(generate_btn))
generate_btn.bind("<Leave>", lambda e: on_leave(generate_btn, "#e67e22"))

save_btn = ctk.CTkButton(root, text="Save Meme", command=save_meme, width=400, fg_color="#9b59b6")
save_btn.pack(pady=10)
save_btn.bind("<Enter>", lambda e: on_enter(save_btn))
save_btn.bind("<Leave>", lambda e: on_leave(save_btn, "#9b59b6"))

footer = ctk.CTkLabel(root, text="💡 Real-time preview | Hash&ke | Offline Meme Generator", font=ctk.CTkFont(size=12))
footer.pack(side="bottom", pady=10)

root.mainloop()
