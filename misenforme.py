import re
import numpy as np

def mef(txt, unit = ''):

    # exp = f'\\w([\\+-]\\d+\\w?{unit})'

    exp = f'([+-]\\d+,?\\d+?{unit})'
    # print(exp)
    matchs = re.findall(exp, txt)
    for m in np.unique(matchs):
        if m[0] == '-':
            color = '#09750c'
        else :
            color = '#c5130f'
        txt = txt.replace(m,f'[color={color}]{m}[/color]')
    return txt,matchs


txt = """
Soit en comptant les convois :
- Gadestryll : +4,5
- antman : -53,5
- Mattimeo : +172
- Cat_Woman : -6,5
- AntiDot : -49
- cytaf : -24
- louispretends : -24
- Freazy : -21
"""


if __name__ == '__main__':

    out,m = mef(txt,unit = '')
    # print(m)
    print(out)