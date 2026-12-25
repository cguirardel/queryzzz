import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('c:/Users/colin/Desktop/queryzzz')
# from queryzzz import timestamp, playerlist as default_player_list, aggregate_data, format_answers, main, now
from queryzzz import timestamp, playerlist as default_player_list,main
from queryzzz_gui_utils import load_setup, clear_log, log_error, setupfile, logfile, fmt_list, re2date
from queryzzz_gui_qzzz import maintab
from queryzzz_gui_plist import plisttab

##

class my_gui():
    def __init__(self):
    # Read log
        clear_log(logfile)
        try :
            params = load_setup(setupfile)
            try :
                lastrun = timestamp(params['LASTRUN'])
            except Exception as E:
                lastrun = ''
                log_error(E,logfile)
            try :

                etable = params['ETABLE']
            except Exception as E:
                etable = '0'
                log_error(E,logfile)
            try :
                player_list = params['PLAYERLIST'].replace(' ','',).split(',')
            except Exception as E:
                player_list = default_player_list
                log_error(E,logfile)
        except Exception as E:
            log_error(E,logfile)
            lastrun = ''
            etable = '0'
            player_list = default_player_list

        # create window
        try :
            self.window = tk.Tk()
            self.window.title("Queryzzz")
            tabControl = ttk.Notebook(self.window)

            tab_main,self.out,self.txt_start,self.txt_stop,self.txt_etable,go_btn = maintab(self.window,tabControl,etable, lastrun)
            go_btn.bind("<Button-1>", self.query)  # "<Button-1>"  = left click

            tab_plist,self.plist = plisttab(tabControl, player_list)
            tabControl.add(tab_main, text ='Queryzzz')
            tabControl.add(tab_plist, text ='Liste joueurs')
            tabControl.pack(expand = 1, fill ="both")

            self.window.mainloop()

        except Exception as E:
            log_error(E,logfile)


    def query(self,dumpinfo):
        self.out.delete("1.0", tk.END)
        self.out.insert('1.0','Requete en cours...\n\n')
        self.window.update()
        self.window.update_idletasks()
        try :
            start = self.txt_start.get()
            startdate = timestamp(re2date(start))

            stop = self.txt_stop.get()
            stopdate = timestamp(re2date(stop))

            etable = int(self.txt_etable.get())

            player_list = self.getlist()

            print(startdate)
            print(stopdate)
            print(etable)
            print(player_list)
            answer = main(startdate,stopdate,player_list,etable)
            with open(setupfile,'w') as f:
                f.write(f'#LASTRUN {stopdate}\n')
                f.write(f'#ETABLE {etable}\n')
                f.write(f'#PLAYERLIST {fmt_list(player_list)}\n')

        except Exception as E :
            answer = 'Une erreur est survenue : \n'+str(E)+'\nMerci de contacter Gadestryll\n\n'
        self.out.delete("1.0", tk.END)
        self.out.insert('1.0',answer)
        with open(logfile,'w') as f:
            f.write(answer)
        self.window.update()
        self.window.update_idletasks()


    def getlist(self):
        ptext = self.plist.get('1.0', 'end-1c')
        player_list = ptext.split('\n')
        while '' in player_list:
            player_list.remove('')
        return [p.strip() for p in player_list]

##
try :
    window = my_gui()
except Exception as E:

    with open(logfile,'a') as f:
        f.write(str(E))

        f.write('\n')
        raise E