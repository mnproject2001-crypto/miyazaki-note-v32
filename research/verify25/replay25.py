"""第25稿 追算10Bの検算。Python 3.10以上。事前登録や実際の候補者予測は行わない。"""
import csv,math,statistics,sys
from pathlib import Path
from math import log,exp,sqrt
from statistics import NormalDist as N,mean
home=Path(__file__).resolve().parent
def read(name):
    with (home/name).open(encoding='utf-8-sig')as f:return list(csv.DictReader(f))
def rms(x):return sqrt(mean(q*q for q in x))
def combine(m,p,y=None,r=None):
    gain=0 if y is None else p/(p+r)
    x=m if y is None else m+gain*(y-m)
    sd=sqrt((1-gain)*p)
    dz=N().inv_cdf(.90)*sd
    return [gain,exp(x),exp(x-dz),exp(x+dz),100*N().cdf(x/sd)]
def test():
    f=read('fukuoka.csv')
    a,b,c,v=f[7],f[5],f[1],f[-1]
    wards=list(a)[1:-1]
    assert len(wards)==7 and all(sum(int(x[k])for k in wards)==int(x['市計'])for x in (a,b,c,v))
    A,B,C=[int(x['市計'])for x in (a,b,c)]
    assert (A,B,C)==(137667,93824,93206)
    m=log(A/B)
    print('11月の比、対数比、新村−森、1.47と1.50の丸め',A/B,m,B-C,1.47*B-A,1.5*B-A)
    print('25%以上',[k for k in wards if int(a[k])/int(v[k])>=.25])
    z=[float(x['原案の表示値'])for x in read('repeat6.csv')]
    assert len(z)==6
    print('6例RMS、札幌を除く',rms(z),rms(z[:1]+z[2:]))
    print('市川の動き',log((46143/41880)/(28109/27725)))
    towns=read('towns.csv')
    assert len(towns)==26
    x=[log((int(r['H26'])/int(r['K26']))/(int(r['H22'])/int(r['K22'])))for r in towns]
    for what in ['今回二人計','今回有効票','均等']:
        w=[int(r['H26'])+int(r['K26']) if what=='今回二人計' else int(r['valid26']) if what=='今回有効票' else 1 for r in towns]
        u=sum(v*q for v,q in zip(x,w))/sum(w)
        print('宮崎',what,'加重平均, 母標準偏差',u,sqrt(sum(q*(v-u)**2 for v,q in zip(x,w))/sum(w)))
    db=read('history24.csv')
    assert len(db)==24 and all(r['eligible_for_fit']=='HOLD'for r in db)
    values=[log(int(r['official_votes_first_verified'])/int(r['official_votes_chaser_verified']))for r in db]
    for key,n,mu in [('close',12,.190),('slight',6,.423),('ahead_dominant',6,.936)]:
        z=[v for v,r in zip(values,db) if r['group_merged']==key]
        print(key,'原案',n,mu,'監査表',len(z),mean(z))
    print('24件平均 原案、監査表',(.190*12+.423*6+.936*6)/24,mean(values))
    print('以下は仮想例です。利得、中央値、80％下限、上限、AがBを上回る確率（％）')
    p=.43**2+100*.02**2
    r=.224**2*(1+1/12)
    cases=[('起点',.43**2,None,None),('100日後・情報なし',p,None,None),('競る A先記',p,.190,r),('競る B先記',p,-.190,r),('やや A先行',p,.423,.224**2*(1+1/6)),('やや B先行',p,-.423,.224**2*(1+1/6)),('分散を1.5倍',p,log(1.5),.2**2+1.5*(1/270+1/180)),('標準誤差を1.5倍',p,log(1.5),.2**2+1.5**2*(1/270+1/180))]
    checks=[[1.47,.80,2.69,79],[1.26,.96,1.64,86],[.92,.71,1.21,35],[1.51,1.15,2.,97],[.77,.59,1.02,12],[1.49,1.14,1.95,97]]
    for i,(title,p0,y,r)in enumerate(cases):
        val=combine(m,p0,y,r)
        if 1<=i<=6:assert [round(t,0 if j==3 else 2)for j,t in enumerate(val[1:])]==checks[i-1]
        print(title,*['%.7f'%z for z in val])
    print('照合終了。精度や実装の同一性は判定しません。')
if __name__=='__main__':test()
