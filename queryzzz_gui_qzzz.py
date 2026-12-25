# Main window

##
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('c:/Users/colin/Desktop/queryzzz')
from queryzzz import timestamp, playerlist as default_player_list, aggregate_data, format_answers, main, now
from queryzzz_gui_utils import load_setup, clear_log, log_error, re2date, setupfile, logfile

##
def maintab(window,tabControl):

    def query():
        out.delete("1.0", tk.END)
        out.insert('1.0','Requete en cours...\n\n')
        window.update()
        window.update_idletasks()
        try :
            start = txt_start.get()
            startdate = timestamp(re2date(start))

            stop = txt_stop.get()
            stopdate = timestamp(re2date(stop))

            etable = int(txt_etable.get())

            answer = main(startdate,stopdate,default_player_list,etable)
            with open(setupfile,'w') as f:
                f.write(f'#LASTRUN {stopdate}\n')
                f.write(f'#ETABLE {etable}\n')
        except Exception as E :
            answer = 'Une erreur est survenue : \n'+str(E)+'\nMerci de contacter Gadestryll\n\n'
        out.delete("1.0", tk.END)
        out.insert('1.0',answer)
        with open(logfile,'w') as f:
            f.write(answer)
        window.update()
        window.update_idletasks()

    tab = ttk.Frame(tabControl)
    lblstart = tk.Label(tab, text="Début : JJ/MM/AAAA-HH")
    lblstart.pack()

    txt_start = tk.Entry(tab, width=14)
    txt_start.pack()

    lblstop = tk.Label(tab, text="Fin : JJ/MM/AAAA-HH")
    lblstop.pack()
    try :
        txt_start.insert('1',lastrun.fmt)
    except :
        pass

    #
    txt_stop = tk.Entry(tab, width=14)
    txt_stop.pack()
    txt_stop.insert('1',now().fmt)

    #
    lbletable = tk.Label(tab, text="Etable a puceron")
    lbletable.pack()
    txt_etable = tk.Entry(tab, width=14)
    txt_etable.pack()

    try :
        txt_etable.insert('1',etable)
    except Exception as E:
        with open(logfile,'a') as f:
            f.write(str(E))

    # Button to print input
    btn = tk.Button(tab, command=query, text="Go !")
    btn.pack()


    # Label to display input
    out = tk.Text(tab)
    out.pack()



    return tab

##

