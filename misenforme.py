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
Gadestryll	-69,7
Antman	-44,8
Mattimeo	191,4
Cat_Woman	12,8
AntiDot	-60,4
cytaf	-53,5
Louispretends	-28,2
Freazy	45
Alexis	4,5
Meony	2
checksum	-0,9
"""


if __name__ == '__main__':

    out,m = mef(txt,unit = '')
    # print(m)
    print(out)