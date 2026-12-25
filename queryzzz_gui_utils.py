# Utilities
import re
import sys
sys.path.append('c:/Users/colin/Desktop/queryzzz')

##
setupfile = 'queryzzz_setup.txt'
logfile   = 'queryzzz_log.txt'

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

##

def clear_log(logfile):
    open(logfile,'w') # clear log


def log_error(E,logfile):
    with open(logfile,'a') as f:
        f.write(str(E))
        f.write('\n')
        print(E)
        # raise E
##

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

##
def fmt_list(player_list):
    out = ''
    for p in player_list:
        out = f'{out}{p}, '
    out = out[:-2]
    return out
