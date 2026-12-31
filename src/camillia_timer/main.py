import time

# import tkinter as tk
from pynput import keyboard

from camillia_timer.classes.timer import Timer

timer = Timer()
# window = tk.Tk()

def on_press(key: keyboard.Key | keyboard.KeyCode | None):
    if key == keyboard.Key.media_play_pause:
        timer.toggle_playstate()

def main():
    timer.pre_pause_seconds = 60 * float(input("Enter minutes studied already: "))
    # window.title("Timer")
    # window.geometry("150x50")
    # window.overrideredirect(True)

    listener = keyboard.Listener(on_press = on_press)
    listener.start()

    # window.mainloop()

    while True:
        print(timer.get_timer_text())

        time.sleep(1)
