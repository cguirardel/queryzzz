import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('c:/Users/colin/Desktop/queryzzz')
# from queryzzz import timestamp, playerlist as default_player_list, aggregate_data, format_answers, main, now
from queryzzz_gui_utils import load_setup, clear_log, log_error, setupfile, logfile
from queryzzz_gui_qzzz import maintab
from queryzzz_gui_plist import plisttab

## Read log



clear_log(logfile)

try :
    params = load_setup(setupfile)
    try :
        lastrun = timestamp(params['LASTRUN'])
    except Exception as E:
        log_error(E,logfile)
    try :
        etable = params['ETABLE']
    except Exception as E:
        log_error(E,logfile)
    try :
        player_list = params['PLAYERLIST'].replace(' ','',).split(',')
    except Exception as E:
        log_error(E,logfile)
except Exception as E:
    log_error(E,logfile)



## create window
try :
    window = tk.Tk()
    window.title("Queryzzz")
    tabControl = ttk.Notebook(window)

    tab_main = maintab(window,tabControl)
    tab_plist = plisttab(tabControl)
    tabControl.add(tab_main, text ='Queryzzz')
    tabControl.add(tab_plist, text ='Liste joueurs')
    tabControl.pack(expand = 1, fill ="both")

    window.mainloop()

except Exception as E:
    log_error(E,logfile)









    # Start the event loop

##
except Exception as E:
    with open(logfile,'a') as f:
        f.write(str(E))

        f.write('\n')
        raise E