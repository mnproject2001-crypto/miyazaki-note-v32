"""各1件を母集団から外し、残る23件で再度1件外し。"""
from run import *
from itertools import combinations
def stress():
 tab={i:[]for i in I}; raw=[]
 for i,j in combinations(I,2):
    good=(I!=i)&(I!=j)
    y,g=Y[good],G[good];ns,bs,_,s,_=classical(y,g)
    B,_=bayes(y,g);C,_=bayes(y,g,.40)
    for remove,test in [(i,j),(j,i)]:
        k=G[test]
        vals=[stats(a,Y[test])for a in [gauss(bs[k],s*s*(1+1/ns[k])),B[k],C[k]]]
        tab[remove].append(vals)
        raw.append([key[remove],key[test],*[v[t]for v in vals for t in (4,6,8,9,10)]])
 out=[]
 for i in I:
    x=np.asarray(tab[i]);assert x.shape==(23,3,11)
    for j,code in enumerate(['共通N','幅階層','両階層']):
        z=x[:,j,:]
        out.append([key[i],code,z[:,4].mean(),z[:,6].sum(),z[:,8].mean(),z[:,9].mean(),z[:,10].mean(),(x[:,0,9]-z[:,9]).sum(),(x[:,0,4]-z[:,4]).mean()])
 save('stress','先に外した選挙|モデル|MAE|区間内|IS80|平均負対数密度|Brier|対共通N合計対数密度差|対共通N絶対誤差改善平均',out)
 save('stress_pairs','先に外した選挙|評価対象|'+'|'.join(k+a for k in ['共通N','幅階層','両階層']for a in ['絶対誤差','区間内','IS80','負対数密度','Brier']),raw)
 for a in out:
    if a[0] in ['兵庫県知事','東京都知事']:print(a[:2],*[round(f,6)for f in a[2:]])
 for k in ['幅階層','両階層']:print(k,sum(a[-2]>0 for a in out if a[1]==k),sum(a[-1]>1e-10 for a in out if a[1]==k))
def order(level):
 # Conditional on Z0,rho, the posterior CDFs of each log SD factorize.
 z,w,rho,pr,K,m=grid(level)
 v=(.30*np.exp(z))**2
 l=-.5*(n-1)[:,None]*np.log(v)-.5*ss[:,None]/v
 ll=np.exp(l-l.max(axis=1,keepdims=True))
 out=[]
 for M,weight in zip(K,pr):
    H=M[None,:,:]*ll[:,None,:]
    post=w*weight*np.prod(H.sum(axis=2),axis=0)
    keep=post>0
    H=H[:,keep,:];post=post[keep]
    P=H/H.sum(2,keepdims=True)
    F=P.cumsum(2)-.5*P
    y=P[1];a=F[0];b=F[2]
    out.append([post.sum(),post@np.sum(y*a,axis=1),post@np.sum(y*b,axis=1),post@np.sum(y*(a*b+P[0]*P[2]/12),axis=1)])
 r0=np.sum(out,axis=0)
 return r0[1:]/r0[0]
def rank():
 vals=[order(j) for j in [0,1,2]]
 assert np.isfinite(vals).all() and max(abs(vals[2]-vals[1]))<.001
 save('order','格子|中間SD>競るSD|中間SD>先行SD|中間SDが最大',[[i,*a] for i,a in enumerate(vals)])
 print(vals)
 verify()
if __name__=='__main__':
 stress()
 rank()
