# Main window

##
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('c:/Users/colin/Desktop/queryzzz')
from queryzzz import timestamp, playerlist as default_player_list, aggregate_data, format_answers, main, now
from queryzzz_gui_utils import load_setup, clear_log, log_error, re2date, setupfile, logfile

##
def maintab(window,tabControl,etable,lastrun):

    tab = ttk.Frame(tabControl)
    lblstart = tk.Label(tab, text="Début : JJ/MM/AAAA-HH")
    lblstart.pack()

    txt_start = tk.Entry(tab, width=14)
    txt_start.pack()

    lblstop = tk.Label(tab, text="Fin : JJ/MM/AAAA-HH")
    lblstop.pack()
    try : txt_start.insert('1',lastrun.fmt)
    except : pass

    #
    txt_stop = tk.Entry(tab, width=14)
    txt_stop.pack()
    txt_stop.insert('1',now().fmt)

    #
    lbletable = tk.Label(tab, text="Etable a puceron")
    lbletable.pack()
    txt_etable = tk.Entry(tab, width=14)
    txt_etable.pack()

    txt_etable.insert('1',etable)

    # Button to print input
    btn = tk.Button(tab, text="Go !")
    btn.pack()


    # Label to display input
    out = tk.Text(tab)
    out.pack()



    return tab,out,txt_start,txt_stop,txt_etable,btn

##

