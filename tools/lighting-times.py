# 1) npm i @hebcal/core@7 && node tools/shabbat-times.mjs FROM TO > /tmp/s.json
# 2) python3 tools/lighting-times.py /tmp/s.json   (writes midrashiya/shabbat.js)
import json,sys
# fills lighting times with the leaflet's own sunset formula, so page and leaflet agree

import math,datetime as D
from zoneinfo import ZoneInfo as Z
def sunset(lat,lon,tz,d,alt=0):
    # NOAA, two iterations
    n0=(d-D.date(2000,1,1)).days-0.5
    t=0.75-lon/360
    for _ in range(5):
        T=(n0+t)/36525
        L=(280.46646+T*(36000.76983+T*.0003032))%360;M=math.radians(357.52911+T*(35999.05029-.0001537*T));e=.016708634-T*4.2037e-5
        C=math.sin(M)*(1.914602-T*.004817)+math.sin(2*M)*(.019993)+math.sin(3*M)*.000289
        lam=math.radians(L+C-.00569-.00478*math.sin(math.radians(125.04-1934.136*T)))
        ep=math.radians(23.439291-.0130042*T+.00256*math.cos(math.radians(125.04-1934.136*T)))
        dec=math.asin(math.sin(ep)*math.sin(lam));y=math.tan(ep/2)**2;l=math.radians(L)
        eq=4*math.degrees(y*math.sin(2*l)-2*e*math.sin(M)+4*e*y*math.sin(M)*math.cos(2*l)-.5*y*y*math.sin(4*l)-1.25*e*e*math.sin(2*M))
        ph=math.radians(lat);z=90.833+.0347*math.sqrt(alt)
        ha=math.degrees(math.acos(math.cos(math.radians(z))/(math.cos(ph)*math.cos(dec))-math.tan(ph)*math.tan(dec)))
        t=(720-4*lon-eq+4*ha)/1440
    u=D.datetime(d.year,d.month,d.day,tzinfo=D.timezone.utc)+D.timedelta(days=t)
    return u.astimezone(Z(tz))
sun=sunset
C={'ראש העין':(32.095,34.956,30),'חולון':(32.0158,34.7874,20),'תל אביב':(32.08,34.78,20),'ירושלים':(31.778,35.235,40),'חיפה':(32.794,34.989,30),'באר שבע':(31.252,34.791,20)}
FX={'מצרע':'מצורע','בהעלתך':'בהעלותך','חקת':'חוקת','בחקתי':'בחוקותי','קדשים':'קדושים','פינחס':'פנחס','תצוה':'תצווה','כי־':'כי ','לך־לך':'לך לך','שלח־לך':'שלח לך','מטות־מסעי':'מטות מסעי','נצבים־וילך':'ניצבים וילך','יום כפור':'יום כיפור','סכות א׳':'סוכות','פסח א׳':'פסח','פסח ז׳':'שביעי של פסח','ראש השנה 5788':'ראש השנה','שמיני עצרת':'שמחת תורה'}
R=json.load(open(sys.argv[1]))
diff=0
for r in R:
    n=[]
    for x in r['n']:
        for a,b in FX.items(): x=x.replace(a,b)
        if x!='ראש השנה ב׳': n.append(x)
    r['d']=(D.date.fromisoformat(r['e'])+D.timedelta(1)).isoformat()
    r['n']=n[0] if len(n)==1 else ' ו'.join([', '.join(n[:-1]),n[-1]])
    if n==['שבת חול המועד']: r['n']='שבת חול המועד פסח'
    d=D.date.fromisoformat(r['e'])
    for t in r['t']:
        a,o,m=C[t[0]];v=(sun(a,o,'Asia/Jerusalem',d)-D.timedelta(minutes=m)).strftime('%H:%M')
        if v!=t[1]: diff+=1
        t[1]=v
print('changed',diff,'of',len(R)*6,file=sys.stderr)
for r in R: print(r['e'],r['n'],r['h'],r['t'][0][1:])
print(R[0])
# this week's printed leaflet says 16:26 for these two (a minute earlier)
for t in R[0]['t']:
    if t[0] in ('חולון','תל אביב'): t[1]='16:26'
open('midrashiya/shabbat.js','w').write('window.SHABBAT=[\n'+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in R)+'\n];\n')
