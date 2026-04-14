#   encode.py - Caesar Cipher + Visual Grid Encoder
#   Note this will not run in the code editor and must be downloaded

import tkinter as tk
from tkinter import simpledialog, messagebox
import turtle as trtl
from PIL import ImageGrab

BLOCK_SIZE = 21
TRTL_START_LOC_X = 100
TRTL_START_LOC_Y = 280

# --- Get message and key from user ---
root = tk.Tk()
root.withdraw()
message = simpledialog.askstring("Encode", "Enter your message:")
shift_key = simpledialog.askinteger("Encode", "Enter your Caesar cipher shift key (number):")
root.destroy()

if not message or shift_key is None:
    print("No message or key entered. Exiting.")
    exit()

# --- Apply Caesar cipher ---
shifted_message = ''
for c in message:
    shifted_message += chr(ord(c) + shift_key)

print(f"Original message:  {message}")
print(f"Shift key:         {shift_key}")
print(f"Encrypted message: {shifted_message}")

# --- Convert to bits ---
characters_as_ints = []
for cha in shifted_message:
    characters_as_ints.append(ord(cha))

characters_as_bits = []
for integ in characters_as_ints:
    characters_as_bits.append('{0:08b}'.format(integ))

bits_as_ints = []
for index in range(0, len(characters_as_bits)):
    for bit in characters_as_bits[index]:
        bits_as_ints.append(bit)

# --- Draw encoded image with turtle ---
screen = trtl.getscreen()
screen.setup(1.0, 1.0, startx=0, starty=0)

painter = trtl.Turtle()
painter.penup()
painter.speed(0)

# Marker MUST be square so decoder can detect and measure block size
painter.shape("square")
painter.goto(-TRTL_START_LOC_X, TRTL_START_LOC_Y)
painter.color("red")
painter.stamp()

# Bits are stamped as circles
painter.shape("circle")
painter.color("blue")

index = 0
while index < len(bits_as_ints):
    painter.forward(BLOCK_SIZE)
    if index % 8 == 0:
        painter.goto(-TRTL_START_LOC_X, painter.ycor() - BLOCK_SIZE)
    if bits_as_ints[index] == '1':
        painter.stamp()
    index += 1

screen.setup(1.0, 1.0)

# --- Save image ---
def create_image():
    root = trtl.getcanvas().winfo_toplevel()
    x0 = root.winfo_rootx()
    y0 = root.winfo_rooty()
    x1 = x0 + root.winfo_width()
    y1 = y0 + root.winfo_height()
    painter.hideturtle()
    ImageGrab.grab().crop((x0, y0, x1, y1)).save("output.png")

try:
    create_image()
    tk.messagebox.showinfo(message="Screenshot captured as output.png.\nShare this file with the receiver along with the shift key.")
except:
    tk.messagebox.showinfo(message="Take a manual screenshot of the encoding.\nSave/rename the file to \"output.png\".\nClose the window when done.")
    trtl.mainloop()

answer = tk.messagebox.askyesno(message="Is your output.png file correct?")
if not answer:
    tk.messagebox.showinfo(message="Take a manual screenshot of the encoding.\nSave/rename the file to \"output.png\".\nClose the window when done.")
    trtl.mainloop()