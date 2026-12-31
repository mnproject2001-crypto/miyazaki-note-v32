"""Write self-contained HTML; only Python standard library is needed for the report."""
from pathlib import Path
import csv,html,math
p=Path(__file__).resolve().parent
def rd(name):
 with (p/'result'/(name+'.csv')).open('r',encoding='utf-8-sig',newline='')as f:return list(csv.reader(f))[1:]
def table(header,rows):
 return '<div class="scroll"><table><thead><tr>'+''.join('<th>'+a+'</th>' for a in header.split('|'))+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(x)+'</td>'for x in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def f(x,n=2):return f'{float(x):.{n}f}'
def sign(x):return f'{float(x):+.2f}'
def ratio(a):return f(a[2],3)+' 倍'
def ci(a):return f(a[3],3)+' 〜 '+f(a[4],3)
def show(title):return '<details><summary>'+title+'</summary>'
def rows(name,idx,match):return [a for a in rd(name)if a[idx]==match]
label={'原案固定':'登録案の固定値','共通N':'原案方式・再推定','共通t':'元の集計式・t分布','共通B':'ベイズ・共通幅','別々B':'ベイズ・別々の幅','幅階層':'幅を部分共有','両階層':'中心と幅を部分共有','全体':'区分なし'}
compare=['原案固定','幅階層','両階層']
tests=['共通N','幅階層','両階層']
def scoretab(a):
 return table('方式|件数|平均絶対誤差|80％内|平均幅|区間スコア|負の対数密度|ブライア',[[label[b[2]],b[3],f(b[4],4),b[6],*[f(v,4)for v in b[7:11]]]for b in a])
def graphs():
 ks=['新村やや','稲富やや','競る・稲富先記','競る・新村先記','稲富先行','新村先行','報道なし']
 names=['新村氏やや先行','稲富氏やや先行','競る（稲富氏を先に記載）','競る（新村氏を先に記載）','稲富氏先行','新村氏先行','報道なし']
 css=''.join('#c%d:checked~.d%d{display:block}#c%d:checked~.choices [for=c%d]{background:#124961;color:white}#c%d:focus-visible~.choices [for=c%d]{outline:3px solid #de9756}'%(i,i,i,i,i,i)for i in range(7))
 s='<section class="choiceset"><style>'+css+'</style>'
 for i in range(7):s+=f'<input type="radio" name="news" id="c{i}" '+('checked'if i==0 else '')+'>'
 s+='<div class="choices">'+''.join(f'<label for="c{i}">{n}</label>'for i,n in enumerate(names))+'</div>'
 for i,k in enumerate(ks):
    data=[a for a in rows('Fukuoka',0,k)if a[1]in compare]
    s+=f'<article class="panel d{i}"><h3>{names[i]}　<span>稲富氏の票が新村氏を上回る確率</span></h3>'
    for row,color in zip(data,['#465e77','#008473','#82539a']):
        s+=f'<div class="bar"><span>{label[row[1]]}</span><div><b style="width:{row[5]}%;background:{color}"></b></div><strong>{f(row[5],3) if float(row[5])>99.99 else f(row[5])}%</strong></div>'
    s+=table('方式|比の中央値|80％予測区間|確率の変化',[[label[a[1]],ratio(a),ci(a),sign(a[-1])+' pt'if a[1]!='原案固定'else '基準']for a in data])
    ww=rows('wards',0,k)
    s+=show('7区の比に換算する')+table('区|11月|登録案|幅を部分共有|中心と幅を部分共有',[[ww[j][2],f(ww[j][3],3),*[f(ww[j+7*t][4],3)for t in range(3)]]for j in range(7)])+'<p>各区の11月の比に、市全体の比の変化倍率を一律に掛けます。各区でその変化を独立に観測したことにはなりません。3方式とも表内は中央値です。</p></details></article>'
 return s+'</section>'
def report():
 yield """<!doctype html><html lang="ja"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>「やや先行」をどこまで信じるか｜福岡・部分プーリング試験</title>
<style>*{box-sizing:border-box}body{font-family:"Yu Gothic UI","Meiryo",sans-serif;line-height:1.88;background:#f2f5f5;margin:0;color:#173247}
main{max-width:1000px;background:#fff;margin:auto;padding:clamp(16px,4vw,56px)}header{border-top:6px solid #087c72;padding-top:22px}h1,h2,h3{line-height:1.5}h1{font-size:clamp(26px,4vw,39px);margin:12px 0}h2{margin:2.2em 0 .7em;font-size:clamp(21px,3vw,26px);border-bottom:2px solid #d8e7e7;padding-bottom:10px}h3{margin:1.6em 0 .8em;font-size:18px}small,a,summary,h3 span{color:#046d6b}summary{cursor:pointer;font-weight:bold}a{text-underline-offset:4px}nav a{display:inline-block;margin:0 17px 6px 0}
.scroll{overflow:auto;margin:1em 0}table{width:100%;border-collapse:collapse;white-space:nowrap;font-size:14px;font-variant-numeric:tabular-nums}th,td{padding:9px;text-align:right;border-bottom:1px solid #dbe5e5}th:first-child,td:first-child{text-align:left}th{background:#164960;color:white}tr:nth-child(even){background:#f2f8f6}
aside,pre{border-left:5px solid #168d7e;background:#ecf8f4;padding:16px 20px;margin:1.3em 0}aside.caution{background:#fff5df;border-color:#d79a39}pre{white-space:pre-wrap;font:14px/1.9 Consolas,monospace;overflow-wrap:anywhere}details{margin:1em 0;border:1px solid #d4e4e4;padding:14px;border-radius:8px}input{position:absolute;opacity:0;width:1px;height:1px}.panel{display:none}.choices{display:flex;gap:7px;flex-wrap:wrap}label{border:1px solid #afc9cd;background:#eef5f3;font-size:14px;padding:6px 12px;border-radius:7px;cursor:pointer}
.bar{display:grid;grid-template-columns:10em 1fr 6em;align-items:center;font-size:15px;margin:8px 0}.bar div{height:14px;background:#ecf0f5;border-radius:5px;overflow:hidden}.bar b{display:block;min-width:1px;height:100%}.bar strong{text-align:right;font-variant-numeric:tabular-nums}.columns{display:grid;grid-template-columns:repeat(3,1fr);gap:9px;margin:20px 0}.columns div{padding:15px;background:#ecf7f6;border-top:3px solid #008473}.columns b{font-size:clamp(17px,2.2vw,26px);display:block}.columns span{font-size:14px}li{margin:.4em 0}
@media(max-width:640px){.columns{grid-template-columns:1fr}.bar{font-size:13px;grid-template-columns:9.4em 1fr 5em}th,td{padding:7px}body{font-size:15px}details{padding:10px}}
@media print{main{max-width:100%;padding:0}.choices,nav{display:none}.panel{display:block!important;break-inside:avoid}table{font-size:10px}.scroll{overflow:visible}td,th{padding:3px}aside,tr{break-inside:avoid}h2,h3{break-after:avoid}}</style></head>
<body><main><header><small>福岡市長再選挙　／　独立検算 03　　提供資料 v0.3・事前登録書 1.0案</small>
<h1>「やや先行」をどこまで信じるか</h1>
<p>ひと口に「やや先行」と言っても、開票したら逆転した選挙も、大きな差がついた選挙もあります。そこで、報道の言い回しごとに、どれだけ数字が外れやすいかを過去24件で調べました。</p></header>
<div class="columns"><div><span>過去24件の平均絶対誤差</span><b>0.1924 → 0.1913</b><span>中心と幅を部分共有した場合</span></div><div><span>80％区間に実績が入った件数</span><b>20件 → 18件</b><span>幅だけでも、両方でも18件</span></div><div><span>福岡の仮の「新村氏やや先行」</span><b>11.70 → 31.61％</b><span>幅を部分共有した場合に稲富氏が上回る確率</span></div></div>
<aside><strong>判断</strong>　過去の平均誤差が少し小さくなった一方、区間を外れた選挙が増えました。事前登録案の数値を主計算に残し、部分共有を同じ締切で別に記録するのが妥当です。</aside>
<nav><a href="#city">福岡の試算</a><a href="#back">24件の採点</a><a href="#one">兵庫の影響</a><a href="#method">計算ノート</a></nav>
<h2 id="city">1　福岡で同じ記事を読んだら</h2>
<p><b>登録書と同じ仮定で、出発から100日後に報道が1本出たとします。</b> 実際の情勢の推定や当選確率は扱いません。比は稲富氏の得票数を新村氏の得票数で割った値で、1が同数です。下の見出しを選ぶと試算が切り替わります。</p>"""
 yield graphs()
 yield """<p>11月の出発点は稲富氏137,667票、新村氏93,824票で1.467倍。新村氏がやや先行という記事をそのまま強く信じると、新村氏に大きく傾きます。過去の「やや」にはかなり幅があったと見積もると、出発点の重みが残り、比は0.774倍から0.865倍に戻ります。中央値では引き続き新村氏の方が上です。</p>
<p>「競る」では登録案どおり記載順に方向を付けました。幅を部分共有すると、稲富氏を先に書けば89.33％、新村氏を先に書けば26.72％。記事の並び順が本当に強弱を表すかを別に記録する必要があります。数値調査だけの場合は変更した部分を使いません。</p>
<h3>「やや」の幅をどう見積もったか</h3>
<p>6件だけで決めると、1件の影響が大きくなります。そこで、他の言い回しでどのくらい外れたかも手がかりにし、似ている度合いそのものを推定しました。これが今回試したベイズ階層モデルによる部分プーリングです。</p>"""
 yield table('報道の区分|件数|区分別の標本SD|原案固定|幅の事後中央値|幅の80％信用区間',[[a[0],a[1],f(a[3],3),'0.224',f(a[6],3),f(a[5],3)+' 〜 '+f(a[7],3)]for a in rd('scales')])
 yield """<p>SDは対数得票比の標準偏差です。この表の区間は「ばらつきの大きさ自体がどのくらい不確かか」を示します。福岡の票の比を示す区間は上の試算で確認できます。中間群のSDが3群で最大となる事後確率はこの仮定で約77％です。</p>"""
 yield show('11.70％から31.61％に動いた過程を分けてみる')
 yield table('仮の新村氏やや先行|比の中央値|80％予測区間|稲富氏が上回る確率',[[label.get(a[0],a[0]),f(a[1],3),f(a[2],3)+' 〜 '+f(a[3],3),f(a[4])+'%']for a in rd('explain')])
 yield """<p>登録値を全桁に戻した影響は0.043ポイントにとどまります。共通の幅にも不確かさを持たせると14.19％、各群を独立に扱うと36.31％。その間にある31.61％は、幅の全候補を更新式の中で積分した試算です。幅の中央値だけを式に入れた場合は29.09％です。各行は比較用の別仕様です。</p></details>
<h2 id="back">2　過去24件で実際に近くなったか</h2>
<p>毎回1選挙を隠し、残り23件で平均、標準偏差、共有の強さを推定し直しました。24件の実績を含む固定値をそのまま採点に使うと答えが混じります。そのため、<b>過去の比較では毎回再推定し、福岡の比較では登録案を固定</b>しています。過去に試せるのは記事から得票比を読む部分です。再選挙の更新全体を24回試したわけではありません。</p>"""
 sc=rd('scores')
 yield scoretab([a for a in sc[:7]if a[2] in tests+['共通t']])
 yield """<p>誤差は得票比の自然対数で測ります。平均絶対誤差、区間スコア、負の対数密度、ブライアスコアは小さいほど良好です。区間スコアは、幅を広げすぎても、区間の外へ大きく外しても悪くなります。ブライアスコアは記事で先に挙がるAがBを上回る確率を採点します。Aが上回ったのは22件でした。</p>
<p><b>幅だけを変えても、対称な予測分布の中心は動きません。</b> 中心にも情報を分けた場合は24件中13件で近づき、平均絶対誤差が約0.60％減りました。ただし、同日選挙をまとめて隠すとこの差は逆転しました。</p>"""
 yield show('区分別・同日まとめ・過去だけの採点を見る')
 yield scoretab(sc[:7])
 yield table('条件|方式|平均絶対誤差|80％内|平均幅|区間スコア|ブライア',[[a[1] if a[0]=='LOO'else a[0],label[a[2]],f(a[4],4),a[6]+'／'+a[3],f(a[7],4),f(a[8],4),f(a[10],4)]for a in sc[7:]if a[2]in tests])
 yield """<p>「同日除外」は同じ投票日の選挙を一括で隠しました。「過去のみ」は対象の調査最終日より前に投票が終わった選挙だけを使い、各群2件以上がそろった17件で採点しました。分類の決め方は事後のため、いずれも探索的な比較です。</p>
<p>中間群のブライアスコアは0.1676から0.1744へ悪化し、80％内は双方4／6件でした。予測区間の全体の件数が2件減ったのは「競る」の沖縄と福井です。前回の福岡で採点した相手は調氏で、今回の試算相手は新村氏です。</p></details>"""
 yield show('全24選挙の実績と予測を一行ずつ見る')
 yield table('選挙|区分|実際の比|原案方式・幅共有|中心も共有|原案の区間内|幅共有の区間内|対数密度の改善',[[a[0],a[1],*[f(z,3)for z in a[2:5]],*['○'if float(x)else '外'for x in a[8:10]],sign(a[5])]for a in rd('changes')])
 yield """<p>比の分子・分母は開票前の記載順で固定。最終列は「幅を部分共有」から「原案方式・再推定」を引いた対数密度の差です。正なら実績の近くにより高い密度を置けました。</p></details>"""
 yield show('得票率差でも別に試す')
 yield scoretab([a for a in rd('point_scores')if a[2]in tests+['共通t']])
 yield """<p>補助試験では100×(A−B)／有効票をポイント単位で採点しました。中心も部分共有した場合、平均絶対誤差は7.686から7.542ポイントに下がりましたが、区間スコアは悪化しました。対数比とは尺度が違い、負の対数密度の値は両試験の間で比較できません。</p></details>
<h2 id="one">3　兵庫を外したら、評価は逆になりました</h2>
<p>中間群の6件で、記事に先に書かれた候補が相手を下回ったのは、兵庫県知事選だけです。稲村氏976,637票、斎藤氏1,113,911票。記事で前に出た人の得票が、追う人の約0.88倍にとどまりました。</p>
<aside class="caution"><b>ここで二つの実験を分けます。</b><br>① 兵庫を学習から外して福岡を再計算すると、仮の新村氏やや先行で稲富氏が上回る確率は31.61％から10.86％へ。<br>② 兵庫をデータから外して残る23件を1件ずつ隠し直すと、幅を部分共有したときの合計対数密度の改善は＋0.947から−1.413へ。東京を外しても−0.274です。</aside>
<p>全24件で幅を部分共有して実績の対数密度が上がったのは10件。兵庫での改善だけで＋2.033あり、全体の差を超えています。各選挙を一つずつ除く24通りの再採点では22通りでプラスですが、それぞれが同じ選挙の多くを使っています。逆転例を捨てる理由にはなりません。逆転例の少なさが、推定を不安定にしています。</p>"""
 infl=rd('influence')
 yield table('新村氏やや先行|原案方式・再推定|幅を部分共有|中心と幅を部分共有',[[t,*[f(a[7])+'%' for a in infl if a[0]==t]]for t in ['基準24件','大分を先行扱い','福岡市長を除外','宮崎県知事を除外','福岡・宮崎を除外','兵庫県知事を除外','東京都知事を除外']])
 yield """<p>ここでの除外は記事の読み方を学ぶ資料に限ります。11月の実票から決まる出発点は共通です。大分の「やや」の有無は前回の出典監査で保留のため、原案と別に試しました。</p>"""
 yield show('事前分布と設定を替えた試算')
 yield table('仮定|モデル|平均絶対誤差|80％内|ブライア|稲富氏が上回る確率',[[a[0],label[a[1]],f(a[2],4),a[4]+'／24',f(a[8],4),f(a[-1])+'%']for a in rd('priors')if a[0]!='細密積分'])
 yield """<p>仮の新村氏やや先行で、幅の部分共有は試した事前分布により29.56〜34.21％となりました。これは設定を替えて得た値の範囲です。確率の信用区間とは異なります。中心を強く寄せると平均絶対誤差が0.1953まで増え、原案方式を上回る誤差になります。</p></details>
<h2>4　福岡で何を記録するか</h2>
<p>登録書の主計算を保存し、同じ記事、同じ時刻、同じ候補の順序で、幅だけと中心も共有した計算を別の欄に残します。主評価の前日18時に使った資料を保管し、開票後に比の対数の絶対誤差、80％区間の内外と幅、二人の順序のブライアスコアを比較します。</p>
<p>「やや」と書かれたときに、どちらが上かを判断する難しさは残りました。特に次の検証に必要なのは、優勢と伝えられながら逆転した選挙も含む、同じ採用基準で集めた新しい事例です。</p>
<h2 id="method">計算ノート</h2>
<details open><summary>階層と福岡の更新式</summary>
<p>各行のAは記事で先に書かれた候補、Bは追う側で最初の候補です。元の段階2と3を統合し、区分を g とします。以下は今回の比較のために設定したモデルです。N の第2引数を分散とします。</p>
<pre>yᵢ = ln(Aᵢ/Bᵢ)
yᵢ | μg, σg ∼ N(μg, σg²)
ln σg = ln 0.30 + √ρ Z₀ + √(1−ρ) Zg
Z₀, Z₁, Z₂, Z₃ は独立の標準正規分布
ρ ∼ Uniform(0, 1)</pre>
<p>ρは各区分の対数標準偏差の事前相関です。投票者の行動や各選挙の誤差同士の相関を表す数値ではありません。ρ＝1が共通幅、ρ＝0が別々の幅。主試験ではρを積分し、事後平均は約0.565でした。3群しかなく、事前分布の影響が残ります。</p>
<p>幅だけの試験では各 μg に独立の平坦事前分布を置きます。区分の平均を ȳg、偏差平方和を Sg、件数を ng とすると、σg の周辺尤度と新しい1件の予測分布は次の形です。</p>
<pre>L(σg) ∝ σg^(1−ng) exp{−Sg/(2σg²)}
y新 | σg, D ∼ N(ȳg, σg²(1+1/ng))</pre>
<p>中心も共有する試験は m ∼ N(0,1)、μg | m ∼ N(m,λ²)、λ＝0.40 と仮定。v＝σg²/ng とすると、上の尤度に N(ȳg | m,λ²＋v) を掛け、予測平均を (λ²ȳg＋vm)/(λ²＋v)、予測分散を σg²＋vλ²/(v＋λ²) として m も積分します。3区分の順序制約は置きません。</p>
<p>0.30と0.40は分析者が置いた対数尺度上の広さで、別の母集団で確定した係数ではありません。SDの基準を半分・2倍、λを0.20・0.80、ρの分布をBeta(1,2)またはBeta(2,1)に変更して感度を確認しました。得票率差の補助試験では40ポイントを1単位と置き、同じ計算を行ってから元の単位へ戻しました。範囲を制限しない正規近似です。</p>
<h3>福岡への当てはめ</h3>
<pre>x₀ = ln(137667/93824)
P = 0.43² + 100 × 0.02²
事前の対数比 x ∼ N(x₀,P)
報道から得た分布 f(x) = Σⱼ wⱼ N(x | aⱼ, Vⱼ)
Kⱼ = P/(P+Vⱼ)
更新後平均ⱼ = x₀ + Kⱼ(aⱼ−x₀)
更新後分散ⱼ = KⱼVⱼ
更新後重みⱼ ∝ wⱼ N(x₀ | aⱼ, P+Vⱼ)</pre>
<p>新村氏側の報道は aⱼ の符号を反転します。更新後の重みを正規化し、混合分布から確率と10・50・90％点を求めます。固定案は a＝±(0.190, 0.423, 0.936)、V＝0.224²(1＋1/ng) の1成分です。実際の登録表示は丸めの指定があります。比較表には差を読めるように検算桁を残しました。</p>
<aside class="caution"><b>推論上の限界</b>　過去の資料から直接求まるのは「その記事が出たときの結果の分布」です。「ある得票比のとき、その記事が出る確率」とは向きが異なります。今回は原案との比較のため、前者を福岡の事前密度に掛ける重みとして利用しました。過去の選挙の得票比の出やすさを重ねて反映するおそれがあります。0.43に含まれる期間と日々の揺れの重複も原案のままです。更新結果の確率が実際の頻度と合うかは未確認です。</aside></details>
<details><summary>採点式、精度、出典と再現手順</summary>
<p>比較の共通Nは訓練内の残差平方和合計を（訓練数−3）で割った共通分散に (1＋1/ng) を掛けた正規分布です。共通tは同じ尺度で自由度（訓練数−3）のt分布を使い、calib.py の区間計算に対応させました。共通B、別々Bは上の階層モデルの両端です。全体は段階を使わず、全訓練行の平均と不偏分散×(1＋1/訓練数)で予測します。</p>
<pre>誤差 = |実測値 y − 予測中央値|
区間スコア = U−L + 10 max(L−y,0) + 10 max(y−U,0)
負の対数密度 = −ln f(y)
ブライア = (Pr(A＞B) − 1[A＞B])²</pre>
<p>区間 [L,U] は中央80％。合計対数密度差の参考標準誤差は、24件の個別差の標本標準偏差×√24。幅を部分共有した場合の差＋0.947に対し約2.345です。同日の調査や学習行の重複があるので厳密な検定には使いません。共有の設定は今回の資料を知った後の選択です。</p>
<p>正規混合と数値積分を使いました。Z は±5.5を161点、ρはガウス・ルジャンドル12点、mは±5を101点。福岡で441・28・251点に細分化したとき、確率の最大差は0.00006ポイント未満。幅だけの6条件は対数比の軸で別に直接積分して照合しました。積分誤差が小さくても、モデルの正しさは保証されません。</p>
<p>資料は提供の calibration_data.csv、llm_parameters.json、calib.py、事前登録書1.0案、前回監査の票数・出典表と予測値、第25稿の区別開票表です。報道原文の確認状況は input/audit_v1.csv に保存しました。24件は無作為抽出ではなく、未確認の表現も残ります。</p>
<p>方法の参考文献　<a href="https://doi.org/10.1214/06-BA117A">Gelman（2006）階層分散の事前分布</a>、<a href="https://arxiv.org/abs/1507.04544">Vehtari・Gelman・Gabry（2017）1件外し</a>、<a href="https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf">Gneiting・Raftery（2007）予測分布の採点</a>。今回の階層式、設定値、福岡への適用は本検算の仕様です。</p>
<p>ZIPを展開し、Python 3.10以降とNumPy、SciPy 1.12以降のある環境で <code>python -B reproduce.py</code>。表を更新後に <code>python -B report.py</code> で閲覧ページを再出力できます。本文中の解説と注記は今回の入力に限定した記述です。実行確認環境は Python 3.14.6、NumPy 2.5.5、SciPy 1.18.1です。</p></details>
<small>研究用の比較資料　／　事前登録案・第25稿・過去の監査記録は変更していません。</small></main></body></html>"""
if __name__=='__main__':(p/'index.html').write_text('\n'.join(report()),encoding='utf8')
