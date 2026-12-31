from run import *
from scipy.integrate import simpson,cumulative_simpson
def runcheck():
 def fetch(z):return np.array([scen(z,i)for i in range(7)])
 mods,detail=fit(Y,G)
 # Independent 1D integration in the log ratio for each branch of the main mixture
 rr=[];axis=np.linspace(-5,5,40001)
 for j in range(6):
    w,c,v=mods['幅階層'][j//2]
    pdf=np.zeros_like(axis)
    for wi,ci,vi in zip(w,c,v):pdf+=wi*normal(axis-(-1)**j*ci,vi)
    pdf*=normal(axis-X0,pre())
    pdf/=simpson(pdf,x=axis)
    a=np.exp(np.interp([.50,.10,.90],cumulative_simpson(pdf,x=axis,initial=0),axis))
    p=simpson(pdf[20000:],x=axis[20000:])*100
    ref=scen(mods['幅階層'],j)
    diff=np.r_[a,p]-ref
    assert max(abs(diff))<1e-6
    rr.append([conditions[j],*diff])
 save('direct_check','仮の1報|中央値差|80下差|80上差|確率差pt',rr)
 more,_=fit(Y,G,level=2)
 errs=[]
 for k in ['幅階層','両階層']:
    err=abs(fetch(mods[k])-fetch(more[k]))
    errs.append([k,err[:,:3].max(),err[:,3].max()])
 save('precision','モデル|福岡_比最大差|福岡_確率最大差pt',errs)
 print('精度',errs)
 # Re-estimate all held-out forecasts for each perturbation.
 ab=[];fuk=[];sn=[]
 for tag,kw in [('主設定',{}),('共有弱め',dict(prior='weak')),('共有強め',dict(prior='strong')),('SD基準0.15',dict(anchor=.15)),('SD基準0.60',dict(anchor=.60)),('中心寄せ強',dict(lam=.20)),('中心寄せ弱',dict(lam=.80)),('細密積分',dict(level=1))]:
    fitset,d=fit(Y,G,**kw)
    lo=cv(**kw)
    for c in group(lo):
        k=c[2]
        if k not in ['両階層','幅階層']:continue
        if tag.startswith('中心') and k=='幅階層':continue
        ab.append([tag,k,*c[4:11],*scen(fitset[k],3)])
    for h in range(6):
        for k in ['幅階層','両階層']:
            sn.append([tag,k,conditions[h],*scen(fitset[k],h)])
    if tag=='主設定':orig=lo
    if tag=='細密積分':
        for k in ['幅階層','両階層']:
            z=abs(pick(orig,k)-pick(lo,k))
            print('grid LOO',k,z.max())
            assert z.max()<.0005
 save('priors','仮定|モデル|MAE|RMSE|80内|平均幅|IS80|平均負対数密度|Brier|新村やや_比|80下|80上|稲富>新村%',ab)
 save('scenarios_prior','仮定|モデル|仮の1報|比中央値|80下|80上|稲富>新村%',sn)
 sets=[('基準24件',I,G),('大分を先行扱い',I,np.where(I==key.index('大分県知事'),2,G)),('福岡・宮崎を除外',I[~np.isin(key,['福岡市長','宮崎県知事'])],G)]
 for j in I:sets.append((key[j]+'を除外',I[I!=j],G))
 for tag,train,gr in sets:
    z,d=fit(Y[train],gr[train])
    for k in ['共通N','幅階層','両階層']:
        fuk.append([tag,k,len(train),sum(gr[train]==1),*scen(z[k],3),scen(z[k],2)[-1],scen(z[k],1)[-1],scen(z[k],0)[-1]])
 save('influence','条件|モデル|学習数|中間件数|新村やや_比|80下|80上|稲富>新村%|稲富やや_確率%|競る新村先記_確率%|競る稲富先記_確率%',fuk)
 # Separate the change due to substituting the estimated SD and due to the full mixture.
 z=[]
 for k in ['原案固定','共通N','共通B','別々B','区分標本SD','幅階層SD中央値のみ','幅階層','両階層']:
    if k=='原案固定':model=fixed
    elif k in mods:model=mods[k]
    else:
        sdv=np.sqrt(ss/(n-1))if k=='区分標本SD' else np.array([posterior_q(detail,j)[1]for j in range(3)])
        model=[gauss(b[j],sdv[j]**2*(1+1/n[j]))for j in range(3)]
    z.append([k,*scen(model,3)])
 save('explain','仕様|新村やや_比|80下|80上|稲富>新村%',z)
 # Per-election log density differences, positive if hierarchical model ranks higher
 comp=[]
 for i in I:
    q0,qs,qj=[pick(orig,k)[i]for k in ['共通N','幅階層','両階層']]
    comp.append([key[i],names[G[i]],*np.exp([q0[0],q0[1],qj[1]]),q0[10]-qs[10],q0[10]-qj[10],q0[11]-qs[11],q0[7],qs[7],qj[7],q0[5]-qj[5]])
 save('changes','選挙|区分|実際の比|共通Nと幅階層の比|両階層の比|幅階層の対数密度改善|両階層の対数密度改善|幅階層のBrier改善|共通N内|幅階層内|両階層内|両階層の絶対誤差改善',comp)
 verify()
if __name__=='__main__':runcheck()
