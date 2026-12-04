from playsound3 import playsound
import customtkinter as tk

def play_audio():
    playsound('sound.aif')

root = tk.CTk()
root.geometry('400x400')

button = tk.CTkButton(root, text='play me!', command=play_audio)
button.pack()

root.mainloop()