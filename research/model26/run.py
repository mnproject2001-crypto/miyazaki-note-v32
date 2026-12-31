"""Reproducible experiment. Run python -B run.py after extraction."""
from model import *
import sys,csv,json,hashlib,scipy
from pathlib import Path
root=Path(__file__).resolve().parent;D=root/'input';O=root/'result'
O.mkdir(exist_ok=True)
def read(s):
 with (D/s).open(encoding='utf-8-sig',newline='')as f:return list(csv.DictReader(f))
def save(s,h,r):
 with (O/(s+'.csv')).open('w',encoding='utf-8-sig',newline='')as f:
    w=csv.writer(f);w.writerow(h.split('|'));w.writerows(r)
def verify():
 for n,digest in json.loads((root/'inputs.json').read_text('utf8')).items():
    if n!='all.md':assert hashlib.sha256((D/n).read_bytes()).hexdigest()==digest
verify()
r=read('calibration_data.csv')
G=np.array([min(2,int(q['段階']))for q in r]);Y=np.array([log(int(q['A得票数'])/int(q['B得票数']))for q in r])
M=np.array([(int(q['A得票数'])-int(q['B得票数']))/int(q['有効投票数']) for q in r])
day=np.array([q['投票日'] for q in r]);survey=np.array([q['調査最終日'] for q in r])
key=[q['選挙']for q in r];I=np.arange(24);names=['競る','やや','先行']
old={row['選挙']:row for row in read('LOO.csv')}
n,b,ss,sd,df=classical(Y,G)
assert list(n)==[12,6,6] and list(b.round(3))==[.190,.423,.936] and round(sd,3)==.224
fixed=[gauss(c,.224**2*(1+1/j))for c,j in zip([.190,.423,.936],n)]
conditions=['競る・稲富先記','競る・新村先記','稲富やや','新村やや','稲富先行','新村先行','報道なし']
def scen(models,h,days=100):
 q=update(models[h//2],(-1)**h,days) if h<6 else update(None,0,days)
 a=stats(q)
 return np.r_[np.exp(a[:3]),a[3]*100]
ids=['全体','共通N','共通t','共通B','別々B','幅階層','両階層']
def fit(y,g,level=0,anchor=.30,lam=.40,prior='U'):
 n,b,ss,s,df=classical(y,g)
 S,d=bayes(y,g,level=level,anchor=anchor,prior=prior,extra=True)
 J,_=bayes(y,g,lambda_mean=lam,level=level,anchor=anchor,prior=prior)
 return {'全体':[gauss(np.mean(y),np.var(y,ddof=1)*(1+1/len(y)))]*3,
    '共通N':[gauss(b[k],s*s*(1+1/n[k]))for k in range(3)],
    '共通B':d['shared'],'別々B':d['separate'],'幅階層':S,'両階層':J},d
def cv(kind='LOO',y=Y,level=0,anchor=.30,lam=.40,prior='U'):
 rows=[]
 for i in I:
    train={'LOO':I!=i,'同日除外':day!=day[i],'過去のみ':day<survey[i]}[kind]
    if min(np.bincount(G[train],minlength=3))<2:continue
    assert not train[i]
    x,g=y[train],G[train]; k=G[i]
    nv,bv,sse,s,df0=classical(x,g)
    mods,d=fit(x,g,level,anchor,lam,prior)
    for code in ids:
        st=tscore(y[i],nv[k],bv[k],s,df0)if code=='共通t' else stats(mods[code][k],y[i])
        rows.append([kind,code,key[i],day[i],names[k],r[i]['A'],r[i]['B'],len(x),nv[k],max(day[train]),y[i],*st])
        if kind=='LOO' and y is Y and code in ('共通N','幅階層'):
            assert abs(st[0]-float(old[key[i]+' '+day[i][:7]]['対数比段階予測']))<1e-10
 return rows
def pick(rows,k):return np.array([q[10:]for q in rows if q[1]==k],float)
def group(rows,tag='全件'):
 result=[]
 base=pick(rows,'共通N')
 for k in ids:
    a=pick(rows,k)
    # [actual, med, L, H, p, abs err, squared err, hit, width, IS, loss, Brier]
    assert len(a)==len(base)and np.allclose(a[:,0],base[:,0])
    result.append([rows[0][0],tag,k,len(a),a[:,5].mean(),np.sqrt(a[:,6].mean()),int(a[:,7].sum()),a[:,8].mean(),a[:,9].mean(),a[:,10].mean(),a[:,11].mean(),int((a[:,5]<base[:,5]-1e-10).sum()),int((a[:,10]<base[:,10]-1e-10).sum()),(base[:,10]-a[:,10]).sum(),np.std(base[:,10]-a[:,10],ddof=1)*sqrt(len(a))])
 return result
ch='分割|モデル|選挙|投票日|区分|A|B|学習数|同群学習数|学習中最新投票日|実績|予測中央値|80下|80上|A>B確率|絶対誤差|二乗誤差|区間内|幅|区間スコア|負の対数密度|Brier'
gh='分割|採点範囲|モデル|n|MAE|RMSE|80区間内|平均幅|IS80|平均負対数密度|Brier|対共通N点改善数|対共通N密度改善数|対共通N合計対数密度差|同参考SE'
def runs():
 main=cv();other=cv('同日除外');time=cv('過去のみ')
 save('predictions',ch,main+other+time)
 groups=group(main)+sum((group([a for a in main if a[4]==k],k)for k in names),[])+group(other)+group(time)
 save('scores',gh,groups)
 # Separate scale for point-difference task, 40 points per log-unit.
 pts=cv(y=M/.40)
 for z in pts:
    for j in [10,11,12,13,15,18,19]:z[j]*=40
    z[16]*=1600;z[20]+=log(40)
 save('points',ch,pts)
 save('point_scores',gh,group(pts))
 assert abs(pick(pts,'共通N')[:,5].mean()-7.685982635)<1e-7
 assert abs(pick(main,'共通N')[:,5].mean()-.192411529)<1e-7
 assert sum(pick(main,'共通t')[:,7])==20
 for a in groups[:7]:print(a[:11])
 return main
def full():
 models,d=fit(Y,G)
 est=[]
 for k in range(3):
    post=d['post'][k]
    est.append([names[k],n[k],b[k],sqrt(ss[k]/(n[k]-1)),sd,*posterior_q(d,k),post@d['sig'],*np.exp(stats(models['幅階層'][k])[:3])])
 save('scales','区分|件数|対数平均|個別標本SD|共通SD|条件SD_10%|条件SD_中央値|条件SD_90%|条件SD_平均|予測比中央値|80下|80上',est)
 save('rho','求積節点|事前重み|事後重み',zip(d['rho'],grid()[3],d['pr']))
 print('sigma',np.array([z[3:9] for z in est]),'rho',d['avg'])
 tmp=read('Fukuoka.csv')
 res=[]
 for h in [6,0,1,2,3,4,5]:
    a=scen(fixed,h);assert np.max(abs(a-np.array(list(tmp[h].values())[4:8],float)))<1e-9
    for k,Z in [('原案固定',fixed)]+[(k,models[k])for k in ['共通N','共通B','別々B','幅階層','両階層']]:
        v=scen(Z,h);res.append([conditions[h],k,*v,*(v-a)])
        if k in ['幅階層','両階層']:print(conditions[h],k,v,v[-1]-a[-1])
 save('Fukuoka','仮の1報|モデル|比中央値|80下|80上|稲富>新村%|対固定_比の差|対固定_下限差|対固定_上限差|対固定_確率差pt',res)
 city=read('wards_nov.csv')
 wards=list(city[0])[1:-1]
 assert int(city[7]['市計'])==137667 and int(city[5]['市計'])==93824
 wr=[]
 for z in res:
    if z[1] in ['原案固定','幅階層','両階層']:
        for ward in wards:
            x=int(city[7][ward])/int(city[5][ward])
            wr.append([z[0],z[1],ward,x,*(np.asarray(z[2:5])*x/exp(X0))])
 save('wards','仮の1報|モデル|区|初回の比|比中央値|80下|80上',wr)
 return models,d
if __name__=='__main__':
 print(sys.version,np.__version__,scipy.__version__)
 full();runs();verify()
