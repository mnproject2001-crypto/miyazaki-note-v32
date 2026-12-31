"""第28稿を読むための小さな検算。Python 3.10 以上、標準ライブラリのみ。"""
from pathlib import Path
import csv,io,itertools,zipfile
root=Path(__file__).resolve().parent
archive=next(t for t in (root/'extra27.zip',root.parent/'docs'/'extra27.zip',root.parent/'web'/'extra27.zip')if t.is_file())
def rows(k):
 with zipfile.ZipFile(archive)as z:
    return list(csv.reader(io.StringIO(z.read(k+'.csv').decode('utf-8-sig'))))[1:]
print('AI予想の平均と開票の票差のずれ',120470-28450)
a=rows('HT27/result/pairs_BC')
assert len(a)==len({tuple(sorted(t[:2]))for t in a})==276
for h,t in [(0,0),(1,0),(0,1),(1,1)]:
 g=[r for r in a if (int(r[2]),int(r[3]))==(h,t)]
 print('兵庫除外',h,'東京除外',t,len(g),'組、AがBより高い組',sum(float(r[4])<0 for r in g))
print('福岡の仮定例。稲富得票が新村得票を上回る確率（％）')
for key,model,info,*r in rows('HT27/result/Fukuoka'):
 if info=='新村やや':print(key,model,round(float(r[3]),2))
w=[(int(r[1]),int(r[2]))for r in rows('SW27/result/wards')if r[0] in ['東区','博多区','中央区','南区','城南区','早良区','西区']]
assert len(w)==7 and tuple(map(sum,zip(*w)))==(137667,93824)
for g in [0.1,0.2]:
 vals=[]
 for coef in itertools.product([1-g,1+g],repeat=7):
    p=sum(c*a for c,(a,b)in zip(coef,w))
    total=sum(c*(a+b)for c,(a,b)in zip(coef,w))
    vals.append(100*p/total)
 print('区ごとの二人計を上下',round(100*g),'％まで動かすと',round(min(vals),2),'〜',round(max(vals),2),'％')
print('集計表の再集計と構成比の感度を確認。モデル全体の再推定ではありません。')
