import tkinter as tk
import re
import sys
sys.path.append('c:/Users/colin/Desktop/queryzzz')
from queryzzz import timestamp, playerlist as default_player_list, aggregate_data, format_answers, main, now

##

try :

    ##
    def load_setup(path):
        ans_dic = {}
        with open(path) as f:
            for l in f.readlines():
                if l[0]=='#':
                    # try :
                        exp = '#(\w+)\s+(.*)'
                        m = re.match(exp,l)
                        # print(exp)
                        # print(l)
                        name = m[1]
                        val = m[2]
                        ans_dic[name] = val
                    # except : pass
        return ans_dic
    setupfile = 'queryzzz_setup.txt'
    logfile   = 'queryzzz_log.txt'
    open(logfile,'w') # clear log
    # with open(setupfile,'w') as f:
    #     f.write(f'#LASTRUN {now()}')

    try :
        params = load_setup(setupfile)
        lastrun = timestamp(params['LASTRUN'])
    except Exception as E:
        with open(logfile,'a') as f:
            f.write(str(E))

            f.write('\n')
    try :
        etable = params['ETABLE']
    except Exception as E:
        with open(logfile,'a') as f:
            f.write(str(E))
            f.write('\n')
    ##

    # f = open('queryzzz_setup.txt','w')

    ##

    # Create the app's main window
    window = tk.Tk()

    window.title("Queryzzz")

    lblstart = tk.Label(window, text="Début : JJ/MM/AAAA-HH")
    lblstart.pack()

    txt_start = tk.Entry(window, width=14)
    txt_start.pack()

    lblstop = tk.Label(window, text="Fin : JJ/MM/AAAA-HH")
    lblstop.pack()

    try :
        txt_start.insert('1',lastrun.fmt)
    except :
        pass

    txt_stop = tk.Entry(window, width=14)
    txt_stop.pack()
    txt_stop.insert('1',now().fmt)


    lbletable = tk.Label(window, text="Etable a puceron")
    lbletable.pack()
    txt_etable = tk.Entry(window, width=14)
    txt_etable.pack()
    try :
        txt_etable.insert('1',etable)
    except Exception as E:
        with open(logfile,'a') as f:
            f.write(str(E))
        # raise E

    def re2date(date):
        exp = r'(\d?\d)[^\d](\d?\d)[^\d](\d?\d?\d\d)[^\d](\d?\d).*'
        # print(exp,date)
        match = re.match(exp, date)
        jour = int(match[1])
        mois = int(match[2])
        an = int(match[3])
        if an < 100 : an = 2000+an
        heure = int(match[4])
        date = heure+jour*10**2+mois*10**4+an*10**6
        # print(jour, mois, an, heure)
        return date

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
            # print(startdate, stopdate)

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


    # Button to print input
    btn = tk.Button(window, command=query, text="Go !")
    btn.pack()


    # Label to display input
    out = tk.Text(window)
    out.pack()

    # Start the event loop
    window.mainloop()
##
except Exception as E:
    with open(logfile,'a') as f:
        f.write(str(E))

        f.write('\n')
        raise E