# playerlist
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('c:/Users/colin/Desktop/queryzzz')
from queryzzz_gui_utils import load_setup,setupfile, logfile, log_error
from queryzzz import timestamp

def plisttab(tabControl,player_list):



    tab = ttk.Frame(tabControl)
    lblstart = tk.Label(tab, text="Liste des joueurs :")
    lblstart.pack()

    plist = tk.Text(tab)
    ptext = ''
    for p in player_list:
        ptext = ptext + p + '\n'
    plist.insert('1.0',ptext)
    plist.pack()

    # btn_load = tk.Button(tab, command=load, text="Charger liste")
    # btn_load.pack()

    # btn_save = tk.Button(tab, command=savelist, text="Sauver liste")
    # btn_save.pack()



    return tab, plist