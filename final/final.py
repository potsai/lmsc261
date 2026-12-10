
import customtkinter as ctk
from CTkVisualizer import AudioVisualizer
import pygame
import random

# create the main application window
root = ctk.CTk()
root.title("Audio Visualizer")
root.geometry('400x400')

# initialize the audio visualizer
visualizer = AudioVisualizer(root, "/Users/bryanwu/Documents/GitHub/lmsc261/final/epd-321 final 3.mp3")
visualizer.pack(expand=True, fill="both")

# functions 

def random_color():
    return random.choice(["PaleVioletRed1", "SteelBlue2", "purple", "azure", "GhostWhite", "light sky blue", "LightCoral", "gold", "teal", "navy"])

def pauseunpausecommand():
    if not visualizer.is_playing():
        visualizer.resume()
    else:
        visualizer.pause()


def changecolorcommand():
    color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    visualizer.change_color(color)

    visualizer.canvas.configure(bg=random_color())

# background colour configuration
visualizer.canvas.configure(bg=random_color())
    

playpausebutton = ctk.CTkButton(root, text="play / pause", height=40, command=pauseunpausecommand)
playpausebutton.pack(fill="x")

colorbutton = ctk.CTkButton(root, text="change color", height=40, command=changecolorcommand)
colorbutton.pack(fill="x")

root.mainloop()