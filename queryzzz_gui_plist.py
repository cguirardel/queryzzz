# playerlist
import tkinter as tk
from tkinter import ttk

def plisttab(tabControl):
    tab = ttk.Frame(tabControl)
    lblstart = tk.Label(tab, text="work in progress")
    lblstart.pack()
    return tab