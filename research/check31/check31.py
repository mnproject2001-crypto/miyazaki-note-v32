"""第31稿の追加検算。python check31.py。NumPy、SciPy使用。
原稿側のスクリプトは実行せず、CSVを読みます。入力は変更しません。
分割は原稿と共通です。selectQだけは付属の採点表から読み、他の4方式と区別しています。
"""
import csv,io,sys
from pathlib import Path
p=Path(__file__).resolve().parent
def text(f):return f.read_text(encoding='utf-8-sig')
import numpy as np
from scipy.stats import t as student
b=p
def data(n,kind='data'):return list(csv.DictReader(io.StringIO(text(b/kind/(n+'.csv')))))
town=data('towns');early=data('early');a=data('forecasts')
assert [i['name'] for i in town]==[i['name']for i in early]
def vec(z):return np.array([float((i|j)[z]) for i,j in zip(town,early)])
h,k,h0,k0,t,t0,n,n0=map(vec,'H26 K26 H22 K22 cast26 cast22 N26 N22'.split())
S=int(sum(h+k));D=int(sum(h-k));limit=int(sum(n));q=h/(h+k);q0=h0/(h0+k0)
pairs=[(u['model'],int(u['H']),int(u['K']))for u in a]
pairs.append(('票数を平均',sum(u[1] for u in pairs)//4,sum(u[2]for u in pairs)//4))
outcomes=[]
for name,H,K0 in pairs:
    d=H-K0;f=d/(H+K0);c=S*f;outcomes.append([name,H,K0,H+K0,d,100*H/(H+K0),c,D-c,limit*f,D/f,(H+K0)*D/S])
dq=q-q0;change=t/n-t0/n0;x=vec('E26_6')/n-vec('E22_6')/n0
Z=np.array([np.ones(26),q0,x]).T
cov=np.linalg.inv(Z.T@Z);coef=cov@Z.T@dq;hat=Z@cov@Z.T
res=dq-Z@coef;s1=(cov[-1,-1]*(res@res)/23)**.5;s2=np.linalg.norm((cov@Z.T)[-1]*res/(1-hat.diagonal()))
idx={row['name']:i for i,row in enumerate(town)}
segments=data('splits','results')
facts={(z['分割ID'],z['モデル']):z for z in data('all_splits','results')if z['目的']=='Q'}
report=[]
for r in segments:
    if r['範囲']!='全域':continue
    sid=r['分割ID'];G=np.zeros((3,len(idx)))
    for choices in r['各組'].split('|'):
        test=[idx[c] for c in choices.split()];tr=sorted(set(range(26))-set(test))
        weight=(t0[test]/n0[test]+np.mean(change[tr]))*n[test]*(h0[test]+k0[test])/t0[test]
        for j in range(3):
            X=Z[:,:1+j]
            est=q0[test]+X[test]@np.linalg.lstsq(X[tr],dq[tr],rcond=None)[0]
            G[j,test]=weight*(2*np.clip(est,0,1)-1)
    r1=np.abs(G-(h-k)).mean(axis=1);r2=G.sum(axis=1)
    for j,model in enumerate(['flat','prev','prev6']):
        u=facts[sid,model]
        assert abs(r1[j]-float(u['町平均絶対誤差']))<.00001 and abs(r2[j]-float(u['合算推計']))<.0001
    u=facts[sid,'selectQ'];report.append([sid,*r1,float(u['町平均絶対誤差']),*r2,float(u['合算推計'])])
assert len(report)==87
array=np.array([row[1:]for row in report]);maes=array[:,:4];err=np.abs(array[:,4:]-D)
def rate(xs):return [int((xs[:,j]<xs[:,1]).sum()) for j in range(4)]
def ladder():
    rows=[]
    for r in segments:
        if r['範囲']!='全域':continue
        sid=r['分割ID'];G=np.zeros((5,len(idx)))
        U=np.zeros(26)
        for choices in r['各組'].split('|'):
            test=[idx[c] for c in choices.split()];tr=sorted(set(range(26))-set(test))
            U[test]=(t0[test]/n0[test]+np.mean(change[tr]))*n[test]*(h0[test]+k0[test])/t0[test]
            d15=vec('E26_15')/n-vec('E22_15')/n0
            G[0,test]=U[test]*(28450/485650)
            for j,X in enumerate([Z[:,:1],Z[:,:2],np.array([np.ones(26),q0,d15]).T,Z],1):
                est=q0[test]+X[test]@np.linalg.lstsq(X[tr],dq[tr],rcond=None)[0]
                G[j,test]=U[test]*(2*np.clip(est,0,1)-1)
        assert abs(G[3].sum()-float(facts[sid,'prev15']['合算推計']))<.0001
        rows.append([sid,U.sum(),*G.sum(axis=1),*np.abs(G-(h-k)).mean(axis=1)])
    return rows
ld=ladder()

# 距離帯。得票率の分母は全有効票。
la=np.radians(vec('lat'));lo=np.radians(vec('lon'))
diff=100*((h-k)/vec('valid26')-(h0-k0)/vec('valid22'))
ii,jj=np.triu_indices(26,k=1)
dist=2*6371*np.arcsin(np.sqrt(np.sin((la[ii]-la[jj])/2)**2+np.cos(la[ii])*np.cos(la[jj])*np.sin((lo[ii]-lo[jj])/2)**2))
def geo(l,u):
    mask=(dist>=l)&(dist<u)
    return int(sum(mask)),float(np.mean((diff[ii]-diff[jj])[mask]**2)/2)
assert geo(0,20)[0]==34 and round(geo(0,20)[1],2)==3.88 and round(geo(20,40)[1],2)==24.83
assert S==505270 and D==120470 and limit==860031
assert round(outcomes[-1][6])==29599 and round(max(o[8]for o in outcomes))==59916
assert abs(coef[-1]-.2474)<.00005
assert [round(a)for a in ld[0][2:7]]==[29440,110156,123093,119622,120906]
assert np.rint(np.median(maes,axis=0)).tolist()==[423,419,338,429]
assert rate(maes)==[48,0,87,36] and rate(err)==[0,0,87,75]
assert ((err[:,3]<err[:,1]) & (maes[:,3]>maes[:,1])).sum()==39
def show():
    print('名簿, 二人計, 票差',limit,S,D)
    print('AI, H, K, 二人計, 票差, Hの割合%, 合計だけ実際にした票差, 残差, 名簿上限での差, 必要な票数, 配分だけ実際にした票差')
    for o in outcomes:print(*o,sep=', ')
    print('南北4組。二人計の推計合計、配分5方式の票差、同5方式の町MAE。順にAI、同幅、前回、15日、6日。')
    print(ld[0][0],*[round(float(x),4)for x in ld[0][1:]])
    print('同幅、前回、6日、自動選択の中央値。自動選択は元表を集計。')
    print('市町村',np.median(maes,axis=0),rate(maes))
    print('県計',np.median(err,axis=0),rate(err))
    print('自動選択で県計改善かつ町悪化',int(((err[:,3]<err[:,1])&(maes[:,3]>maes[:,1])).sum()))
    for se in [s1,s2]:print('6日 c, SE, p, 95% CI',coef[-1],se,2*student.sf(abs(coef[-1])/se,23),*student.interval(.95,23,loc=coef[-1],scale=se))
    print('組数と半分散',geo(0,20),geo(20,40))
if __name__=='__main__':show()

def compare_csv(filename,expected):
    t=list(csv.reader(io.StringIO(text(p/filename))))[1:]
    assert len(t)==len(expected)
    for line,goal in zip(t,expected,strict=True):
        assert line[0]==goal[0] and len(line)==len(goal)
        np.testing.assert_allclose(np.array(line[1:],dtype=float),goal[1:],rtol=1e-11,atol=1e-6)
compare_csv('四つの予想と上限.csv',outcomes)
compare_csv('87分割の検算.csv',[u+[report[i][8],report[i][4],int(err[i,3]<err[i,1]and maes[i,3]>maes[i,1])]for i,u in enumerate(ld)])
assert len(set(u[0]for u in ld))==87
assert [round(x)for x in ld[0][7:]]==[3761,484,339,268,277]
assert round(abs(outcomes[0][6]-outcomes[2][6]),2)==7.22
assert sum((err[:,3]<err[:,1])&(maes[:,3]<maes[:,1]))==36
assert sum((err[:,3]>=err[:,1])&(maes[:,3]<maes[:,1]))==0
print('OK  四つの予想と上限・87分割の検算。全行照合済み。')
