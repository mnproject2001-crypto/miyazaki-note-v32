"""第32稿。python -B check32.py（展開先で実行）。書き換えなし。"""
from pathlib import Path
import csv,sys,math,itertools,json
import numpy as np
from scipy.stats import norm,shapiro,t as tdist
root=Path(__file__).resolve().parent
def read(f):
 with (root/f).open(encoding='utf-8-sig',newline='')as file:return list(csv.DictReader(file))
towns=read('data/towns.csv'); other={r['name']:r for r in read('data/early.csv')}
def v(key):return np.array([float((r|other[r['name']])[key]) for r in towns])
votes=read('data/forecasts.csv')
A=np.array([[float(z['H']),float(z['K'])] for z in votes])
a,b=A.mean(0);g=A[:,0]-A[:,1]
H,K,h,k,N,n,T,t,V,z=map(v,'H26 K26 H22 K22 N26 N22 cast26 cast22 valid26 valid22'.split())
S=(H+K).sum();d=(H-K).sum();d0=a-b;s0=a+b
q=H/(H+K);u=h/(h+k);qA=a/s0
first=S*d0/s0;second=s0*d/S
out={'得票':[S,d,s0,d0,d-d0],'合計先':[first,first-d0,d-first],'配分先':[second,second-d0,d-second],'交互作用':d-first-second+d0,
'距離W_4体_3体_符号付E':[np.mean([abs(x-y) for x,y in itertools.combinations(l,2)]) for l in (g,g[:3])]+[g.mean()-d],
'合計置換_最大名簿上限':[list(S*g/A.sum(1)),np.max(N.sum()*g/A.sum(1))],
'投票率の誤差2種':[abs(np.mean([61.5,58.5,62.5,58])-60.52),np.abs(np.array([61.5,58.5,62.5,58])-60.52).mean()],
'正規例_パーセント':list(100*norm.sf((d-g)*norm.ppf([.80,.87,.65,.58])/g))}
e=np.array([-50,-42,-33,-25,-24,-18,-17,-13,-8,-4,-1,1,5,8,12,15,24,38,52,80])
out['正規性']=[list(shapiro(arr)) for arr in (e,np.r_[e[:-1],120],e+50)]
out['地図_今回先行_前回先行_伸び_比']=[int(sum(H>K)),int(sum(h>k)),int(sum(H/V>h/z)),H.sum()*k.sum()/K.sum()/h.sum()]
out['評価内支持_10万人_乗替_必要票']=[(27*.41+43*.64)/70,(1+(d-d0)/1e5)/2,(137667-93824)//2+1,math.ceil(592723/4)-137667,math.ceil((592723-137667*4)/3)]
lat,lon=np.radians(v('lat')),np.radians(v('lon'));s=100*((H-K)/V-(h-k)/z)
xyz=np.c_[np.cos(lat)*np.cos(lon),np.cos(lat)*np.sin(lon),np.sin(lat)]
dist=6371*np.arccos(np.clip(xyz@xyz.T,-1,1))
out['半分散']=[]
for j in range(0,140,20):
 ii,jj=np.where(np.triu((dist>=j)&(dist<j+20),1));out['半分散'].append([j,len(ii),np.mean((s[ii]-s[jj])**2)/2])
x6=v('E26_6')/N-v('E22_6')/n;x15=v('E26_15')/N-v('E22_15')/n
X=np.c_[np.ones(26),u,x6]
P=np.linalg.pinv(X);r=(q-u)-X@(P@(q-u));se=np.linalg.norm(P[-1])*np.linalg.norm(r)/np.sqrt(23)
h3=np.linalg.norm(P[-1]*r/(1-(X@P).diagonal()))
c=float(P[-1]@(q-u))
out['係数と2種類の区間']=[c]+[[v0,c-tdist.ppf(.975,23)*v0,c+tdist.ppf(.975,23)*v0,2*tdist.sf(abs(c/v0),23)]for v0 in(se,h3)]
splits=read('results/splits.csv')
auto={t['分割ID']:t for t in read('results/all_splits.csv') if t['目的']=='Q' and t['モデル']=='selectQ'}
allrows=[]
for r in splits:
 if r['範囲']!='全域':continue
 I=r['分割ID'];weights=np.zeros(len(T));av=np.zeros(len(T));qhat=np.zeros((3,26))
 for group in r['各組'].split('|'):
    hold=np.array([row['name'] in group.split() for row in towns])
    tr=~hold
    weights[hold]=((t/n+np.mean((T/N-t/n)[tr]))*N*(h+k)/t)[hold]
    av[hold]=np.mean((q-u)[tr])
    for i,B in enumerate([X[:,:2],np.c_[X[:,:2],x15],X]):
        qhat[i,hold]=u[hold]+B[hold]@np.linalg.pinv(B[tr])@(q-u)[tr]
 avg=np.average(u,weights=weights)
 conditions=np.vstack([0*u+qA,u,qA+u-avg,u+av,qhat])
 assert conditions.min()>=0 and conditions.max()<=1
 values=weights*(2*conditions-1)
 totals=values.sum(1);mae=np.abs(values-(H-K)).mean(1)
 auto0=auto[I]
 allrows.append([*mae,float(auto0['町平均絶対誤差']),*abs(totals-d),abs(float(auto0['合算推計'])-d)])
 if I=='0_南北4':
    out['南北4組_票差_絶対差_町MAE']=[list(row) for row in zip(totals,abs(totals-d),mae)]
    out['①②の間_基準変更_平均変化加算_純差']=[totals[1]-totals[0],totals[3]-totals[1],totals[3]-totals[0]]
    for left,right in [(3,5),(4,5),(5,6)]:
        ch=abs(values[right]-H+K)-abs(values[left]-H+K)
        out[f'町の改善{left}対{right}']=[int(sum(ch<0)),sum(ch[ch<0]),sum(ch[ch>0]),sum(ch)]
    out['15日から6日へ']=[[row['name'],float(y)]for row,y in zip(towns,ch)]
    local=abs(values-(H-K))
    out['検証編⑦と⑧']=[[row['name'],*(float(local[a,j])for a in [3,4,5,6])] for j,row in enumerate(towns)]
    assert [int(sum(local[l]>local[r])) for l,r in ((3,5),(4,5),(5,6))]==[17,11,17]
assert len(allrows)==87
m=np.array(allrows);out['中央値_町_県絶対誤差']=np.median(m,axis=0).tolist()
for j in (5,6,7):
 more=m[:,8+j]<m[:,12];town=m[:,j]<m[:,4]
 out[['15日','6日','選択'][j-5]+'_双方_県のみ_町のみ_他']=[int(sum(xx&yy))for xx,yy in [(more,town),(more,~town),(~more,town),(~more,~town)]]

expect=json.loads((root/'結果.json').read_bytes())
def compare(x,y):
 if isinstance(y,list):
    assert len(x)==len(y)
    for u,v in zip(x,y):compare(u,v)
 elif isinstance(y,str):assert x==y
 else:assert math.isclose(x,y,abs_tol=1e-6,rel_tol=1e-9),(x,y)
assert set(expect)==set(out)
for k in expect:compare(out[k],expect[k])
def table(t):
 with (root/t).open(encoding='utf-8-sig',newline='') as f:return list(csv.reader(f))[1:]
cases=table('26市町村の誤差.csv')
assert len(cases)==26
for row,(name,u,q,y,z)in zip(cases,out['検証編⑦と⑧']):
 assert row[0]==name
 compare(list(map(float,row[1:])),[u,q,y,z,y-u,y-q,z-y,int(y<u),int(y<q),int(z<y)])
compare([list(map(float,t[1:]))for t in table('県と町の七条件.csv')],out['南北4組_票差_絶対差_町MAE'])
print('共通から15日、前回調整から15日、15日から6日', [sum(int(row[j]) for row in cases) for j in [8,9,10]])
print('全26市町村・七条件・87分割の集計と照合しました。')
