import tkinter as tk
from queryzzz import timestamp, playerlist as default_player_list, aggregate_data, format_answers, main
import re
import sys
sys.path.append('c:/Users/colin/Desktop/queryzzz')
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


txt_stop = tk.Entry(window, width=14)
txt_stop.pack()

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

        answer = main(startdate,stopdate,default_player_list)
    except Exception as E :
        answer = 'Une erreur est survenue\n'+str(E)+'\nMerci de contacter Gadestryll\n\n'
    out.delete("1.0", tk.END)
    out.insert('1.0',answer)
    window.update()
    window.update_idletasks()


# Button to print input
btn = tk.Button(window, text="Go !", command=query)
btn.pack()

# Label to display input
out = tk.Text(window)
out.pack()

# Start the event loop
window.mainloop()