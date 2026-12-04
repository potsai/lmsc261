# from playsound3 import playsound
# import customtkinter as tk

# def play_audio():
#     playsound('sound.aif')
#     playsound('among_boom.mp3')

# root = tk.CTk()
# root.geometry('400x400')

# button = tk.CTkButton(root, text='play me!', command=play_audio)
# button.pack()

# root.mainloop()


import customtkinter as ctk
from CTkVisualizer import AudioVisualizer
import pygame

# create the main application window
root = ctk.CTk()
root.title("Audio Visualizer")
root.geometry('400x400')

# initialize the audio visualizer
visualizer = AudioVisualizer(root, "/Users/bryanwu/Documents/GitHub/lmsc261/final/ep321 final 3.mp3")
visualizer.pack(expand=True, fill="both")

# root.playpausebutton = ctk.CTkButton(root, text="play / pause", height = 40, command=root.pauseunpausecommand)
# root.playpausebutton.grid(row=1, column=0, sticky="ew")


def changecolorcommand(root):
        color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        root.visualizer.change_color(color)

# def pauseunpausecommand(root):
#     if not root.visualizer.is_playing():
#         root.visualizer.resume()
#     else:
#         root.visualizer.pause()


# run application
root.mainloop()