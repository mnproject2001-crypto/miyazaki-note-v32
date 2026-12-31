"""福岡の独立した比較実験。入力は変更しない。σの対数を階層化。"""
import os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
import numpy as np
from scipy.special import ndtr
from scipy.optimize import brentq
from scipy.stats import t
from functools import lru_cache
from math import sqrt,log,exp,pi
from numpy.polynomial.legendre import leggauss
SQ=sqrt(2*pi)
X0=log(137667/93824)
def normal(x,v):return np.exp(-.5*x*x/v)/np.sqrt(v)/SQ
def prob(x):return x/np.sum(x)
def mix(w,m,v):
 w,m,v=(a.ravel() for a in np.broadcast_arrays(w,m,v))
 keep=w>np.max(w)*1e-16
 assert w[~keep].sum()<w.sum()*1e-10
 return prob(w[keep]),m[keep],v[keep]
def gauss(m,v):return mix(1.,m,v)
def quant(M,p):
 w,m,v=M
 s=np.sqrt(v)
 return brentq(lambda x:w@ndtr((x-m)/s)-p,float(min(m-9*s)),float(max(m+9*s)),xtol=2e-13)
def stats(M,y=None):
 w,m,v=M
 median=quant(M,.5)
 lo=quant(M,.1);hi=quant(M,.9)
 p=w@ndtr(m/np.sqrt(v))
 if y is None:return np.array([median,lo,hi,p])
 density=w@normal(y-m,v)
 return scores(y,median,lo,hi,p,density)
def scores(y,median,lo,hi,p,density):
 return np.array([median,lo,hi,p,abs(y-median),(y-median)**2,lo<=y<=hi,hi-lo,
  hi-lo+10*(max(0,lo-y)+max(0,y-hi)),-log(density),(float(y>0)-p)**2])
def classical(y,g):
 n=np.bincount(g);b=np.bincount(g,weights=y)/n
 ss=np.bincount(g,weights=(y-b[g])**2);df=len(y)-3
 s=sqrt(sum(ss)/df)
 return n,b,ss,s,df
def tscore(val,n,b,s,df):
 scale=s*sqrt(1+1/n)
 a=t.ppf(.9,df)*scale
 return scores(val,b,b-a,b+a,t.cdf(b/scale,df),t.pdf((val-b)/scale,df)/scale)
def pre(days=100):return .43**2+days*.02**2
def update(M,sign,days=100):
 # Historical conditional predictive density used as a compatibility factor,
 # including the different overlap normalizers for all mixture components.
 if not sign:return gauss(X0,pre(days))
 w,b,v=M;z=sign*b;P=pre(days);k=P/(P+v)
 return mix(w*normal(X0-z,P+v),X0+k*(z-X0),v*k)
@lru_cache(None)
def grid(level=0):
 # Z in log(sigma) and common latent Z0 both measured in prior SD units.
 N,Q,J=[(161,12,101),(281,20,181),(441,28,251)][level]
 z=np.linspace(-5.5,5.5,N);p=prob(normal(z,1.))
 rho,pr=leggauss(Q);rho=(rho+1)/2;pr=pr/2
 K=[]
 for r in rho:
    A=normal(z[None,:]-sqrt(r)*z[:,None],1-r)
    K.append(A/A.sum(1,keepdims=True))
 return z,p,rho,pr,np.array(K),np.linspace(-5.,5.,J)
def bayes(y,g,lambda_mean=None,level=0,anchor=.30,prior='U',extra=False):
 # y=log(A/B). Improper flat prior on the group means for scale-only fit.
 # For the optional joint fit, m~N(0,1), mu_g|m~N(m,lambda_mean^2).
 n,b,ss,sd,df=classical(y,g)
 assert np.all(n>=2)
 z,w0,rho,pr,K,m=grid(level)
 if prior=='weak':pr=prob(pr*(1-rho)*2)
 if prior=='strong':pr=prob(pr*rho*2)
 if lambda_mean is None:m=np.array([0.])
 mw=prob(normal(m,1.))
 sig=anchor*np.exp(z);v=sig**2
 t2=v[None,:]/n[:,None];dfr=n-1
 loglik=-dfr[:,None]*np.log(sig)-ss[:,None]/(2*v)
 L=np.exp(loglik-loglik.max(1,keepdims=True))[:,None,:]
 if lambda_mean is None:
    center=b[:,None,None];pv=(v+t2)[:,None,:]
 else:
    a=lambda_mean**2
    L=L*normal(b[:,None,None]-m[None,:,None],a+t2[:,None,:])
    center=(a*b[:,None,None]+t2[:,None,:]*m[None,:,None])/(a+t2[:,None,:])
    pv=v[None,None,:]+a*t2[:,None,:]/(a+t2[:,None,:])
 # Given Z0, rho and m, the three groups are conditionally independent.
 # Integrate other groups' scales first. No fitted parameter carried across folds.
 W=np.zeros_like(L)
 postrho=[]
 for ar,mat in zip(pr,K):
    H=L@mat.T
    C=ar*mw[:,None]*w0[None,:]
    postrho.append((C*H[0]*H[1]*H[2]).sum())
    other=np.stack((H[1]*H[2],H[0]*H[2],H[0]*H[1]))
    W+=L*((C*other)@mat)
 assert np.allclose(W.sum(axis=(1,2))/sum(postrho),1,rtol=1e-10)
 outs=[mix(W[j],center[j],pv[j])for j in range(3)]
 par=prob(np.array(postrho))
 details=dict(rho=rho,pr=par,avg=par@rho,sig=sig,post=W.sum(axis=1)/sum(postrho))
 if not extra:return outs,details
 assert lambda_mean is None
 common=prob(w0*np.prod(L[:,0,:],axis=0))
 details['shared']=[mix(common,center[j],pv[j])for j in range(3)]
 details['separate']=[mix(w0*L[j],center[j],pv[j])for j in range(3)]
 return outs,details
def posterior_q(d,j):
 p=d['post'][j];z=d['sig']
 # linear interpolation at the grid-cell CDF boundaries on log scale
 mids=np.log(z);edges=np.r_[mids[0]-(mids[1]-mids[0])/2,(mids[1:]+mids[:-1])/2,mids[-1]+(mids[1]-mids[0])/2]
 return np.exp(np.interp([.1,.5,.9],np.r_[0.,p.cumsum()],edges))
