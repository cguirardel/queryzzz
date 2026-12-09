
import requests         # for querying the API
import pandas as pd     # the popular data management library
# import numpy as np
import functools        # tools for writing classes
# import re               # regular expressions
import time             # time handling functions

url = r'https://s5.fourmizzz.fr' # adress of the API
keys = ['id', 'alliance', 'pseudo', 'field', 'grade', 'masterPlayerId'] # other are available but I do not use them

##

@functools.total_ordering
class timestamp():
    def __init__(self,stamp = None):
        if isinstance(stamp,timestamp): # handles the case when another timestamp object is given as input
            stamp = stamp.fullstamp

        elif int(stamp) < 2e10 :
            stamp = int(stamp) * 100

        shortstamp = int(int(stamp)/100)
        roundstamp = shortstamp*100

        # basic properties
        self.fullstamp = int(stamp)
        self.shortstamp = shortstamp
        self.roundstamp = roundstamp

        # useful properties
        self.year = int(str(stamp)[0:4])
        self.month = int(str(stamp)[4:6])
        self.day = int(str(stamp)[6:8])
        self.hour = int(str(stamp)[8:10])
        self.minute = int(str(stamp)[10:12])

        self.fmt = self.__fmt__()

    def __eq__(self, other):
        return self.shortstamp == other.shortstamp


    def __lt__(self, other):
        return self.shortstamp < other.shortstamp

    def __str__(self):
        return str(self.fullstamp)

    def __fmt__(self):
        return f'{self.day}/{self.month}/{self.year}-{self.hour}h'
def now():
    return timestamp(time.strftime('%Y%m%d%H%M'))


StartOfTime = timestamp(202610061600)
EndOfTime = now()
##

## low level
def queryzzz(qry):
    # qry = r'/api/exports/'  # liste des versions
    ans = requests.get(f'{url}{qry}')
    if ans.status_code  == 200 : #200 = OK
        return ans.json()
    else : raise ValueError(f'api return status code {ans.status_code}')

def querylast():
    versions = queryzzz(r'/api/exports/')
    last = versions['players'][0]
    ans = queryversion(last)
    return ans
# a = queryzzz()
def queryversion(version):
    stamp = timestamp(version)
    if stamp < StartOfTime: raise ValueError(f'requested version is {version} API was not started at this date : /')
    qry = f'/api/exports/players/?version={version}'
    ans = queryzzz(qry)
    return ans

## filters

def filterdate(startdate,stopdate):
    """
    Return a list with all version between [start and stop[
    """
    start = timestamp(startdate)
    stop = timestamp(stopdate)
    versions = queryzzz(r'/api/exports/')['players']
    ans = []
    for v in versions:
        stamp = timestamp(v)
        if stamp >= start and stamp < stop:
            ans.append(stamp.fullstamp)
        elif stamp < start : break # accelerate the process, date are read from most recent to oldest
    return ans

def filter(players, playerlist = None, ally = None, rank_re = None):
    """
    given a list of players, will filter out any players that does not match the given filters
        player sould be in playerlist
        player's ally ahould be ally
        players rank should match with rank_re
    """
    ans = []
    for p in players:

        pflag = playerlist is None or (p['pseudo'] in playerlist)
        aflag = ally is None or (p['alliance'] == ally)

        if rank_re is not None : raise NotImplementedError('Work in progress...')
        else : reflag = True

        if pflag and aflag and reflag :
            ans.append(p)
    return ans

##

def aggregate_data(startdate = StartOfTime, stopdate=EndOfTime, playerlist = None, ally = None, rank_re = None, etable = 7):

    # get corresponding versions names
    versions = filterdate(startdate,stopdate)

    playerinfo = []
    for v in versions :
        players = queryversion(v)  # get all players info
        players = filter(players,playerlist, ally, rank_re) # keep interesting players only
        for p in players :
            pv = p.copy()
            pv['version'] = v
            playerinfo.append(pv)
    playerinfo = pd.DataFrame(playerinfo)
    playerinfo.set_index(['version', 'id'], inplace = True)

    playerinfo['prod'] = 2*playerinfo['field']
    # return playerinfo, 0
    MasterMask = ~(pd.isna(playerinfo['masterPlayerId']))
    for version, Id in playerinfo.index: # todo : faire en vectoriel, sans boucle : /
        if MasterMask[version, Id]:
            MasterId = playerinfo.loc[version, Id]['masterPlayerId']
            loot = playerinfo.loc[version, Id]['prod'] * (20+etable)/100  # pour le moment. en vrai faudrait chopper la valeur d'eatble a puceron
            loot = int(loot)
            # print(loot)
            playerinfo['prod'].loc[version, Id] = playerinfo['prod'].loc[version, Id] - loot
            playerinfo['prod'].loc[version, MasterId] = playerinfo['prod'].loc[version, MasterId] + loot

    aggregated_field = playerinfo.groupby(level = [1])['prod'].sum()    # pour chaque joueur : somme de la production sur la periode
    aggregated_names = playerinfo.groupby(level = [1])['pseudo'].max()  # nom du joueur selon l'ID

    aggregated_mean = playerinfo.groupby(level = [0])['prod'].mean()    # pour chaque heure : prod totale de l'ally
    diff = playerinfo['prod'] - aggregated_mean                         # difference entre la prod du joueuer et la prod de l'ally cette heure là
    diff.rename('diff',inplace=True)
    aggregated_diff = diff.groupby(level = [1]).sum()                   # pour chaque joueur : somme des differences sur la periode de calcul


    aggregated = pd.concat([aggregated_field,aggregated_diff,aggregated_names],axis=1)

    return playerinfo, aggregated,

##

udic = {''  : 1,
        'k' : 1e3,
        'M' : 1e6,
        'G' : 1e9,
        'T' : 1e12,}


def format_answers(aggregated, unit, ndigits = 1):
    outstr = ''
    for id in aggregated.index :
        pseudo = aggregated.loc[id]['pseudo']
        prod   = aggregated.loc[id]['prod']
        # prod   = round(prod/udic[unit],ndigits)
        prod = format(prod/udic[unit],f'.{ndigits}f')
        diff   = aggregated.loc[id]['diff']
        # diff   = round(diff/udic[unit],ndigits)
        if diff > 0 : color = 'c5130f'
        else : color = '09750c'
        diff = format(diff/udic[unit],f'+.{ndigits}f')

        outstr = outstr + f'\n - {pseudo} : {prod}{unit} ([color=#{color}]{diff}{unit}[/color])'.replace('.',',')
    return outstr

##

playerlist = ['Mattimeo', 'Gadestryll','antman','Cat_Woman','AntiDot','cytaf','louispretends','Freazy','RNLataupe','Meony', 'Alexis52']

tstart = timestamp(2026120810)
tstop = now()
def main(tstart, tstop, playerlist, etable):
    datestr = f'Production du [b]{tstart.fmt}[/b] au [b]{tstop.fmt}[/b]\n'

    playerinfo, aggregated, = aggregate_data(tstart,tstop,playerlist=playerlist, etable = etable)
    outstr = format_answers(aggregated, 'M')

    outstr = datestr+outstr
    return outstr


if __name__ == '__main__':
    outstr = main(tstart, tstop, playerlist, 7)
    print(outstr)





