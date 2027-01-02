"""第33稿の表を再集計する。Python 3.10+、標準ライブラリのみ。入力・出力ファイルは変更しない。"""
from collections import Counter
from decimal import Decimal as D
from pathlib import Path
import csv

DATA = Path(__file__).resolve().parent.parent / 'check32'


def rows(path):
    with (DATA / path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def check(value, expected):
    if value != expected:
        raise ValueError(f'再集計 {value} / 照合先 {expected}')


towns = rows('data/towns.csv')
early = rows('data/early.csv')
check(len(towns), 26)
check(len(early), 26)
check(len({r['name'] for r in towns}), 26)
check({r['name'] for r in towns}, {r['name'] for r in early})
forecasts = rows('data/forecasts.csv')
check(len(forecasts), 4)
h, k, t = (sum(int(r[c]) for r in towns) for c in ['H26', 'K26', 'cast26'])
a, b = (sum(D(r[c]) for r in forecasts) / 4 for c in ['H', 'K'])
gap = h - k - (a - b)
delta = (a - b) * (D(h + k) / (a + b) - 1)
check((h, k, a, b, gap), (312870, 192400, 257050, 228600, 92020))
check(round(delta, 2), D('1149.36'))
print(f'票差のずれ {gap:,}票。二人計を先に直したときの縮小幅 {delta:,.2f}票')

# 同じ南北四組。票差の絶対誤差が縮んだ町を照合する。
errors = rows('26市町村の誤差.csv')
check(len(errors), 26)
check({r['市町村'] for r in errors}, {r['name'] for r in towns})


def improved(start, end):
    return {r['市町村'] for r in errors if D(r[end + '_誤差']) < D(r[start + '_誤差'])}


first = improved('共通加算', '15日')
second = improved('15日', '6日')
check((len(first), len(second), len(first & second)), (17, 17, 11))
print(f'共通加算から15日へ {len(first)}市町村、15日から6日へ {len(second)}市町村。両方で縮小 {len(first & second)}')
for label, places in [('前だけ', first - second), ('後だけ', second - first)]:
    print(label, '、'.join(r['市町村'] for r in errors if r['市町村'] in places))

# 26市町村の全域だけ。前回調整の式と、そこへ6日・15日分を足した各式を比較する。
splits = [r['分割ID'] for r in rows('results/splits.csv') if r['範囲'] == '全域']
check((len(splits), len(set(splits))), (87, 87))
models = ('prev', 'prev6', 'prev15')
scores = {}
for r in rows('results/all_splits.csv'):
    key = (r['分割ID'], r['モデル'])
    if key[0] in splits and key[1] in models and r['目的'] == 'Q':
        if key in scores:
            raise ValueError(f'重複 {key}')
        scores[key] = (D(r['町平均絶対誤差']), D(r['合算絶対誤差']))
check(len(scores), len(splits) * len(models))


def closer(x, y):
    return 6 if x < y else 15 if y < x else 0


wins = Counter()
for s in splits:
    base, six, fifteen = [scores[s, model] for model in models]
    check((six[0] < base[0], fifteen[0] < base[0]), (True, True))
    wins[closer(six[0], fifteen[0]), closer(six[1], fifteen[1])] += 1
check(dict(wins), {(6, 6): 15, (6, 15): 28, (15, 6): 19, (15, 15): 25})
for column, label in enumerate(['町別', '県計']):
    print(label, '6日 対 15日', *(sum(n for w, n in wins.items() if w[column] == d) for d in [6, 15]))
print('町と県で判定が異なる分割', sum(n for (i, j), n in wins.items() if i != j))

# 金曜までの投票者が同じ最終の投票者に含まれ、一人一票で対応する場合。
total = h + k
e = sum(int(r['E26_15']) for r in early)
lower, upper = max(0, e - (t - total)), min(e, total)
check((t, e, total, lower, upper), (516359, 226090, 505270, 215001, 226090))
print(f'先に投じられた二人票の範囲 {lower:,}〜{upper:,}票（{lower/total:.2%}〜{upper/total:.2%}）')
print(f'練習用に40%とすると {total*40//100:,}票。下限との差 {lower-total*40//100:,}票')
