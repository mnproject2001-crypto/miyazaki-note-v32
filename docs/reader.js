/* Reading controls shared by the serial, its two books and the standalone experiments. */
(() => {
  'use strict';
  const script = document.currentScript;
  const base = new URL('.', script.src);
  const page = script.dataset.reader;
  const [serial, research, calc] = [
  [
    [
      "index.html",
      "総合案内"
    ],
    [
      "entry.html",
      "特別入門編　消えた9万票を追いかけて"
    ],
    [
      "p01.html",
      "第1回　全員正解！　でも、あと9万票はどこへ？"
    ],
    [
      "p02.html",
      "第2回　橋を調べた4人。地面の穴は何本？"
    ],
    [
      "p03.html",
      "第3回　AIを替える？　読ませる資料を替える？"
    ],
    [
      "p04.html",
      "第4回　どちらも80点。自慢するなら、どっち？"
    ],
    [
      "p05.html",
      "第5回　勝った町は19。では、伸びた町は？"
    ],
    [
      "p06.html",
      "第6回　「よくやったね」と「次もお願い」"
    ],
    [
      "p07.html",
      "第7回　投票所には、二つの扉がある"
    ],
    [
      "p08.html",
      "第8回　私だけ、答えを見ていませんか？"
    ],
    [
      "p09.html",
      "第9回　あと436票。近づいたのに、遠ざかった？"
    ],
    [
      "p10.html",
      "第10回　地図を回して87勝。丸をつけていい？"
    ],
    [
      "p11.html",
      "第11回　宮崎のものさし、福岡で使える？"
    ],
    [
      "p12.html",
      "第12回　あれっ、投票した人が減っていく！？"
    ],
    [
      "p13.html",
      "第13回　二つの町の宿題、覚えていますか？"
    ],
    [
      "p14.html",
      "第14回　正解のレシピが、4,723通りも！"
    ],
    [
      "p15.html",
      "第15回　1票差で首位。それでも市長になれない？"
    ],
    [
      "p16.html",
      "第16回　最初の予想、消さずに残せますか？"
    ]
  ],
  [
    [
      "research.html#expert",
      "専門の方へ　方法、不確かさ、限界"
    ],
    [
      "research.html#r1",
      "研究1　勝敗・票差・投票率を、同じ表に置き直す"
    ],
    [
      "research.html#r2",
      "研究2　似た予想が出た理由を三つに分ける"
    ],
    [
      "research.html#r3",
      "研究3　宮崎26市町村で、実際に一組ずつ隠す"
    ],
    [
      "research.html#r4",
      "研究4　何を、いつ、だれに聞くか"
    ],
    [
      "research.html#r5",
      "研究5　二つの扉を、予想に使える式にする"
    ],
    [
      "research.html#r6",
      "研究6　9万2,020票をどこまで説明できるか"
    ],
    [
      "research.html#r7",
      "研究7　大差と不当選を先に問う"
    ],
    [
      "research.html#r8",
      "研究8　福岡用の封筒に何を入れるか"
    ],
    [
      "research.html#vnote1",
      "検証ノート1　票数の表から、配分の限界を調べる"
    ],
    [
      "research.html#vnote2",
      "検証ノート2　予想時点にあった数字を足す"
    ],
    [
      "research.html#vnote3",
      "検証ノート3　どの数字を残すか。14通りの内訳"
    ],
    [
      "research.html#vnote4",
      "検証ノート4　何を当てたいかで、選ぶ式が変わる"
    ],
    [
      "research.html#vnote5",
      "検証ノート5　「同じ資料だから似た」をどう試す？"
    ],
    [
      "research.html#vnote6",
      "検証ノート6　436票と848票。二枚の答案を裏返す"
    ],
    [
      "research.html#vnote7",
      "検証ノート7　234通りから選べても、朝には使えない数字"
    ],
    [
      "research.html#vnote8",
      "検証ノート8　金曜までの40枚と、仮の袋を使った240万回"
    ],
    [
      "research.html#vnote9",
      "検証ノート9　宮崎の線を、福岡まで延ばす前に"
    ],
    [
      "research.html#vnote10",
      "検証ノート10　福岡の封筒に、計算の約束も入れる"
    ],
    [
      "research.html#vnote11",
      "検証ノート11　四つ目の目盛りを動かす"
    ],
    [
      "research.html#vnote12",
      "検証ノート12　見えない一日を、先に計算する"
    ],
    [
      "research.html#vnote13",
      "検証ノート13　二つの扉に、同じ材料を一つずつ"
    ],
    [
      "research.html#vnote14",
      "検証ノート14　箱を二つにして、答えから戻る"
    ],
    [
      "research.html#vnote15",
      "検証ノート15　福岡の紙には、先に空欄を作る"
    ],
    [
      "research.html#vnote16",
      "検証ノート16　24件の表と、兵庫の一枚。福岡で比べる三つの式"
    ],
    [
      "research.html#vnote17",
      "検証ノート17　二枚が変えた得点と、福岡の見込み"
    ],
    [
      "research.html#vnote18",
      "検証ノート18　11万9,871通りの採点と、割り算の下の名前"
    ],
    [
      "research.html#vnote19",
      "検証ノート19　雨と定規。観測のずれを疑い、福岡で試す"
    ],
    [
      "research.html#bayes23",
      "研究補遺　投票箱を開ける前に、どこまで確率を付けられるか"
    ]
  ],
  [
    [
      "calc.html#eq1",
      "式1　票差と中央値"
    ],
    [
      "calc.html#eq2",
      "式2　平均を取る順序"
    ],
    [
      "calc.html#eq3",
      "式3　同じ勝率と平均を持つ二例"
    ],
    [
      "calc.html#eq4",
      "式4　正規分布を仮定した逆算"
    ],
    [
      "calc.html#eq5",
      "式5　前回の数字を据え置く予想との比較"
    ],
    [
      "calc.html#eq6",
      "式6　市町村の得票率差の変化"
    ],
    [
      "calc.html#eq7",
      "式7　集計した票の比を比べる"
    ],
    [
      "calc.html#eq8",
      "式8　距離帯別の半分散"
    ],
    [
      "calc.html#eq9",
      "式9　1人の変更と票差の変化"
    ],
    [
      "calc.html#eq10",
      "式10　保持率を逆算する二通りの例"
    ],
    [
      "calc.html#eq11",
      "式11　県政を評価した層の中の割合"
    ],
    [
      "calc.html#eq12",
      "式12　投票参加と投票先を分ける"
    ],
    [
      "calc.html#eq13",
      "式13　福岡市長選の法定得票数"
    ],
    [
      "calc.html#eq14",
      "補足　80点の計算　なぜ英語のひと目盛りは5点？"
    ]
  ]
];
  const experiments = [
    ['motion/journey.html', '地下水・火山から宮崎の選挙へ', 'entry.html'],
    ['motion/time.html', '26市町村を時間で比べる', 'p12.html'],
    ['lab/index.html', '宮崎と福岡の選挙研究室', 'p09.html'],
    ['parameter-test/index.html', '票差を読む材料を試す', 'p13.html'],
    ['motion/inverse.html', '二つの箱を動かす', 'p14.html'],
    ['bayes/coins.html', 'コインで二つの町を比べる', 'p14.html'],
    ['trial26.html', '「やや先行」をどう読む？', 'p15.html'],
    ['pairs27.html', '兵庫と東京を外したら？', 'p16.html#study27'],
    ['correct27.html', '補正の仮定を動かす', 'p16.html#study29'],
    ['見出し画像一覧.html', '全17本の見出し画像・図解', 'entry.html']
  ];
  const other = [['register.html','福岡市長再選挙の事前登録案'],['sources.html','共通出典・照合記録'],['updates.html','更新履歴・note全63本']];
  const aid = [
    ['research.html#v32-R01','検証編①〜㉛の式を探す'],
    ['research.html#crosswalk','検証編と式の対応表'],
    ['research.html#testB','追算10B　名前の順序を入れ替える'],
    ['register.html#part0','福岡で比べる三つの方法']
  ];
  const all = [...serial, ...other, ...experiments, ['research.html','研究ノート'],['calc.html','計算ノート']];
  const file = path => path.split('#')[0];
  const abs = path => new URL(path, base).href;
  const label = path => all.find(a => a[0] === file(path))?.[1] || '';
  const short = path => label(path).split('　')[0];
  const exp = experiments.find(row => row[0] === page);
  const parent = exp?.[2] || (page === 'register.html' ? 'p16.html' : 'index.html');
  const volume = page === 'research.html' ? research : page === 'calc.html' ? calc : null;
  const at = serial.findIndex(a => a[0] === page);
  const heading = el => {
    const clone = el.cloneNode(true);
    clone.querySelectorAll('rt,rp').forEach(n => n.remove());
    return clone.textContent.trim().replace(/\s+/g,' ');
  };
  const sections = [];
  const section = (el, text) => {
    if (!el || !text) return;
    if (!el.id) el.id = 'reader-part-' + (sections.length + 1);
    sections.push([page + '#' + el.id, text]);
  };
  if (page === 'sources.html') {
    for (const el of document.querySelectorAll('.src[id]')) {
      const h = el.querySelector('h3');
      if (h) section(el, heading(h));
    }
  } else if (page === 'lab/index.html') {
    for (const btn of document.querySelectorAll('#tabs button[data-id]')) {
      section(document.getElementById(btn.dataset.id), heading(btn));
    }
    for (const h of document.querySelectorAll('#note h2[id]')) section(h,heading(h));
  } else if (volume) {
    if (volume === research) sections.push(...aid.slice(0,2));
    sections.push(...volume);
  } else {
    const sel = exp ? 'main h2, main h3[id]' : '#read h2, #read h3[id], #read .playbox h3';
    for (const el of document.querySelectorAll(sel)) {
      if (el.closest('[hidden]') || el.closest('.movie')) continue;
      section(el,heading(el));
    }
    section(document.querySelector('#read .trail[id]'),'続き・関連するノート');
  }
  const groups = [
    ['本編', serial], ['研究', [['research.html','研究ノートの冒頭'], ...research]],
    ['計算', [['calc.html','計算ノートの冒頭'], ...calc]],
    ['実験', experiments], ['資料', [...other,...aid]]
  ];
  const here = ['このページ',sections];
  const related = [...new Set([...document.querySelectorAll('#read .trail a[href], #read .tool a[href]')]
    .map(a=>a.getAttribute('href')))].map(path=>[...research,...calc,...experiments].find(row=>row[0]===path)).filter(Boolean);
  if (related.length) groups.unshift(['関連',related]);
  if (sections.length && !volume) groups.unshift(here);
  const groupId = volume === research ? '研究' : volume === calc ? '計算' :
    sections.length ? 'このページ' : exp ? '実験' : '本編';
  const chapter = volume ? label(page) : exp ? exp[1] : at >= 0 ? short(page) : label(page);
  const element = (tag,cl,text) => {
    const node = document.createElement(tag);
    if (cl) node.className=cl;
    if (text) node.textContent=text;
    return node;
  };
  const link = (path,text,cl) => {
    const a=element('a',cl,text);
    a.href=abs(path);
    return a;
  };
  const button = (text,cl,fn) => {
    const b=element('button',cl,text);
    b.type='button';
    b.addEventListener('click',fn);
    return b;
  };
  const host = element('div');
  host.id='miya-reader';
  const top = element('div','mr-bar');
  const rail = element('aside','mr-rail');
  rail.setAttribute('aria-label','読書用の目次');
  const dock = element('div','mr-dock');
  const sheet = element('dialog','mr-sheet');
  sheet.setAttribute('aria-label','目次と検索');
  const back = link(parent,'← 戻る','mr-back');
  const home = link('index.html','総合案内','mr-home');
  const menu = button('目次','mr-index',() => openMenu(groupId));
  menu.setAttribute('aria-haspopup','dialog');
  const context=element('span','mr-context',at===0 ? '消えた9万票を追いかけて' : chapter);
  const barRow=element('div','mr-row');
  barRow.append(back,home,menu,context);
  for (const [path,caption] of [['research.html','研究'],['calc.html','計算'],['sources.html','出典']]) {
    const a=link(path,caption,'mr-quick');
    if(page===path)a.setAttribute('aria-current','page');
    barRow.append(a);
  }
  barRow.append(button('実験室','mr-quick',()=>openMenu('実験')));
  const ruby=document.getElementById('ruby');
  if(ruby && !ruby.hidden)barRow.append(ruby);
  const meter=element('div','mr-meter');
  top.append(barRow,meter);

  // Keep the back control inside this publication even on an external deep link.
  const inBook = address => {
    if (!address) return false;
    try {
      const u=new URL(address);
      return u.href.startsWith(base.href) && (u.pathname.endsWith('/') || u.pathname.endsWith('.html'));
    } catch { return false; }
  };
  const hasBack=()=>{
    const nav=window.navigation;
    if (nav?.currentEntry && nav.currentEntry.index>=0) {
      return inBook(nav.entries()[nav.currentEntry.index-1]?.url);
    }
    return history.length > 1 && (history.state?.mrLocal || inBook(document.referrer));
  };
  function backLabel() {
    const local=hasBack();
    back.textContent=local ? '← 戻る' : page==='index.html' ? '入門編へ' :
      parent==='index.html' ? '← 目次へ' : '← ' + short(parent);
    back.href=abs(page==='index.html' ? 'entry.html':parent);
    back.title=local ? '直前に読んでいた場所へ戻る' : label(page==='index.html' ? 'entry.html':parent);
    // Direct visits to a chapter already have a home link. Combine them into one control.
    if (!local && parent==='index.html' && at!==0) {
      back.textContent='← 総合案内';
      home.hidden=true;
    } else home.hidden=false;
  }
  back.addEventListener('click',e=>{
    if (e.button===0 && !e.ctrlKey && !e.metaKey && !e.shiftKey && !e.altKey && hasBack()) {
      e.preventDefault();
      history.back();
    }
  });
  // Current local heading and one-click paths to the rest of the series.
  const layout = element('div','mr-scroll');
  const localHead=element('div','mr-heading',volume ? chapter : page==='sources.html' ? '資料の記号' : 'このページ');
  const chapterLinks=element('div','mr-list');
  const localLinks=element('div','mr-list mr-local');
  const named = ([path,text],container,focus=false)=>{
    const a=link(path,'','mr-item');
    const [key,...rest] = text.split('　');
    if(rest.length && /^(第\d+回|研究\d+|検証ノート\d+|式\d+|補足|特別入門編|専門の方へ|研究補遺)$/.test(key)){
      a.append(element('span','mr-key',key),element('span','mr-text',rest.join('　')));
    } else a.append(element('span','mr-text',text));
    a.title=text;
    if(focus)a.setAttribute('aria-current','page');
    container.append(a);
    return a;
  };
  const watchers=sections.map(row=>[document.getElementById(row[0].split('#')[1]),named(row,localLinks)]);
  if (exp)layout.append(link(parent,'← '+short(parent)+'へ','mr-parent'));
  if (sections.length) {
    layout.append(localHead);
    if(page==='sources.html') layout.append(button('資料名・記号を検索','mr-find',()=>openMenu(groupId,true)));
    layout.append(localLinks);
  }
  if(related.length){
    const relatedList=element('div','mr-list mr-local');
    for (const row of related) named(row,relatedList);
    layout.append(element('div','mr-heading','この回の研究・計算と実験'),relatedList);
  }
  if (!volume && page!=='sources.html') {
    layout.append(element('div','mr-heading','連載を読む'));
    serial.slice(1).forEach(row=>named(row,chapterLinks,row[0]===page));
    layout.append(chapterLinks);
  }
  const railHead=element('div','mr-rail-head');
  railHead.append(element('b','','目次'),button('全体から探す','mr-find',()=>openMenu('本編',true)));
  const more=element('div','mr-more');
  for(const [path,text] of [['entry.html','入門編'],['research.html','研究ノート'],['calc.html','計算ノート'],['sources.html','共通出典'],['register.html','福岡の追試']])
    more.append(link(path,text,'mr-sublink'));
  more.append(button('実験室','mr-sublink',()=>openMenu('実験')), link('updates.html','更新履歴','mr-sublink'));
  layout.append(more);
  rail.append(railHead,layout);
  const flow = volume || (exp ? experiments : serial.concat([other[0]]));
  const previous = link('index.html','','mr-prev');
  const next = link('index.html','','mr-next');
  const jumpTop = button('↑ 先頭','mr-up',()=>window.scrollTo({top:0,behavior:'instant'}));
  dock.append(previous,jumpTop,next);
  let oldStep=-99;
  function changeStep(i){
    if(i===oldStep)return;
    oldStep=i;
    const prevItem=flow[i-1], nextItem=flow[i+1];
    const getLabel = (item,isNext) => {
      if(!item)return isNext ? '総合案内':'入門編';
      if(exp)return isNext ? '次の実験':'前の実験';
      if(item[0]==='register.html')return '福岡の追試';
      if(item[0]==='entry.html')return '入門編';
      if(volume)return isNext ? '次の項目' : '前の項目';
      return item[1].split('　')[0];
    };
    function configure(el,item,fwd){
      const href=item?.[0] || (fwd?'index.html':'entry.html');
      el.href=abs(href);
      el.title=item?.[1] || label(href);
      el.textContent=(fwd?'':'‹ ')+getLabel(item,fwd)+(fwd?' ›':'');
      el.setAttribute('aria-label',(fwd?'次へ　':'前へ　')+el.title);
    }
    configure(previous,prevItem,false);
    configure(next,nextItem,true);
    if(volume && i<0) {
      previous.textContent='‹ 本編';
      previous.href=abs('entry.html');
      previous.title='本編・特別入門編';
      previous.setAttribute('aria-label',previous.title);
      next.textContent='最初の項目 ›';
    }
    if (at===0 || page==='sources.html') {
      previous.href=abs(page==='sources.html'?'entry.html':'research.html');
      previous.textContent=page==='sources.html'?'‹ 入門編':'研究ノート';
      previous.title=page==='sources.html'?'特別入門編':'研究ノート';
      previous.setAttribute('aria-label',previous.title);
      if(page==='sources.html'){
        next.href=abs('index.html');
        next.title='総合案内';
        next.textContent='総合案内 ›';
        next.setAttribute('aria-label',next.title);
      }
    }
  }

  if (page === 'updates.html') {
    for (const [el, path, text] of [[previous,'index.html','‹ 総合案内'], [next,'entry.html','入門編 ›']]) {
      el.href = abs(path);
      el.title = label(path);
      el.textContent = text;
      el.setAttribute('aria-label', el.title);
    }
  }
  // The same catalogue is searchable on mobile and desktop.
  const sheetHead=element('div','mr-sheet-head');
  const sheetTitle=element('div','mr-sheet-title');
  sheetTitle.append(element('b','','目次'),button('閉じる ×','mr-close',()=>sheet.close()));
  const search=element('input','mr-search');
  search.type='search';
  search.placeholder='回・見出し・キーワードで探す';
  search.setAttribute('aria-label','目次を検索');
  search.autocomplete='off';
  const categories=element('div','mr-categories');
  const results=element('div','mr-results mr-list');
  const tabs=new Map();
  let selected=groupId;
  const normalize=s=>s.normalize('NFKC').toLowerCase().replace(/\s+/g,'');
  const catalogue=Array.from(new Map([...groups.flatMap(g=>g[1]),...aid].map(row=>[row[0],row])).values());
  function render(){
    const query=normalize(search.value);
    let rows=query ? catalogue.filter(([,text])=>normalize(text).includes(query)) :
      groups.find(([name])=>name===selected)[1];
    for (const [name,b] of tabs)b.setAttribute('aria-pressed',String(!query && selected===name));
    results.replaceChildren();
    if(!rows.length)results.append(element('p','mr-empty','見つかりませんでした。短い言葉で探してみてください。'));
    for (const row of rows) {
      const current=(row[0]===page&&!volume&&!location.hash) || row[0]===activePath;
      named(row,results,current);
    }
    results.scrollTop=0;
    const focus=results.querySelector('[aria-current]');
    if (!query && focus && sheet.open) {
      results.scrollTop=Math.max(0,focus.offsetTop-results.clientHeight*.3);
    }
  }
  for (const [name] of groups) {
    const b=button(name,'mr-category',()=>{selected=name;search.value='';render()});
    categories.append(b);
    tabs.set(name,b);
  }
  function openMenu(group,focusSearch=false) {
    selected=group;
    search.value='';
    sheet.showModal();
    render();
    document.documentElement.classList.add('mr-lock');
    if(focusSearch)search.focus();
  }
  sheet.addEventListener('close',()=>document.documentElement.classList.remove('mr-lock'));
  sheet.addEventListener('click',e=>{
    const r=sheet.getBoundingClientRect();
    if(e.target===sheet && (e.clientX<r.left || e.clientX>r.right || e.clientY<r.top || e.clientY>r.bottom))sheet.close();
  });
  search.addEventListener('input',render);
  search.addEventListener('keydown',e=>{
    if(e.key==='Enter'&&!e.isComposing && results.childElementCount===1) results.querySelector('a')?.click();
  });
  sheetHead.append(sheetTitle,search,categories);
  sheet.append(sheetHead,results);
  host.append(top,rail,dock,sheet);
  document.body.prepend(host);
  document.documentElement.classList.add('mr-ready');
  backLabel();
  let activePath='',lastNode=null,pending=false;
  const initialStep=exp ? experiments.indexOf(exp) : page==='register.html' ? serial.length : at;
  if(!volume && page!=='updates.html')changeStep(initialStep);
  function progress(){
    pending=false;
    const height=document.documentElement.scrollHeight-innerHeight;
    meter.style.transform='scaleX('+(height>0 ? Math.min(1,Math.max(0,scrollY/height)):0)+')';
    const bottom=height>0 && scrollY>=height-3;
    let candidate;
    for (const pair of watchers) {
      const el=pair[0];
      if (!el || !el.getClientRects().length) continue;
      if (el.getBoundingClientRect().top>110 && !bottom) break;
      candidate=pair;
    }
    const current=candidate?.[1];
    if (lastNode===current)return;
    lastNode?.removeAttribute('aria-current');
    lastNode=current;
    activePath=current ? page+current.hash : '';
    if(current){
      current.setAttribute('aria-current','location');
      if(!rail.matches(':hover') && !rail.contains(document.activeElement) && rail.clientWidth>0) {
        const offset=current.getBoundingClientRect().top-layout.getBoundingClientRect().top;
        if(offset<0 || offset>layout.clientHeight-current.offsetHeight)
          layout.scrollTop+=offset-layout.clientHeight*.25;
      }
    }
    if (volume) {
      const i=volume.findIndex(row=>row[0]===activePath);
      context.textContent=chapter+(i>=0 ? '　/　'+volume[i][1].split('　')[0] : '');
      changeStep(i);
    }
  }
  function queue(){
    if(!pending){pending=true;requestAnimationFrame(progress)}
  }
  addEventListener('scroll',queue,{passive:true});
  addEventListener('resize',queue);
  document.addEventListener('toggle',queue,true);
  // Preserve the exact paragraph on the return trip. Positions belong to individual history entries.
  const positions=new Map();
  const entryKey=()=>window.navigation?.currentEntry?.key;
  const remember=()=>{
    const details=[...document.querySelectorAll('details')];
    const state={
      mrY:scrollY,
      mrTab:document.querySelector('#tabs button.active[data-id]')?.dataset.id,
      mrOpen:details.flatMap((el,i)=>el.open ? [i] : [])
    };
    if(entryKey()) positions.set(entryKey(),state);
    try {
      history.replaceState({...history.state,...state},'');
    } catch {}
  };
  const showTab=id=>{
    if(page!=='lab/index.html')return;
    const toggle=[...document.querySelectorAll('#tabs button[data-id]')].find(btn=>btn.dataset.id===id);
    if(toggle && !toggle.classList.contains('active')) toggle.click();
  };
  function reveal(hash){
    let el;
    try {el=document.getElementById(decodeURIComponent(hash.slice(1)))} catch {return}
    if (!el) return;
    const tab=el.closest('section[hidden]');
    if(tab)showTab(tab.id);
    for(let n=el; n; n=n.parentElement){
      if(n.tagName==='DETAILS') n.open=true;
    }
    el.scrollIntoView({block:'start',behavior:'instant'});
    queue();
  }
  function restore(){
    backLabel();
    const state=positions.get(entryKey()) || history.state;
    if(typeof state?.mrY==='number'){
      if(state.mrTab)showTab(state.mrTab);
      const details=document.querySelectorAll('details');
      if(state.mrOpen)details.forEach((el,i)=>{el.open=state.mrOpen.includes(i)});
      window.scrollTo({top:state.mrY,behavior:'instant'});
    }else if(location.hash)reveal(location.hash);
    queue();
  }
  // Let the browser finish its native fragment jump before restoring the saved paragraph.
  let frame;
  function afterNavigation(){
    cancelAnimationFrame(frame);
    frame=requestAnimationFrame(()=>{frame=requestAnimationFrame(restore)});
  }
  document.addEventListener('click',ev=>{
    const a=ev.target.closest('a[href]');
    if(!a || ev.defaultPrevented || ev.button || ev.ctrlKey || ev.metaKey || ev.shiftKey || ev.altKey ||
      a.target && a.target!=='_self' || a.hasAttribute('download') || !inBook(a.href))return;
    const dest=new URL(a.href);
    if (a===back && hasBack())return;
    if(sheet.open){sheet.close();document.documentElement.classList.remove('mr-lock')}
    if (document.getElementById('toc')?.open)document.getElementById('toc').close();
    const target=decodeURIComponent(dest.pathname.slice(base.pathname.length)) || 'index.html';
    if (target===page) {
      ev.stopPropagation();
      if(dest.hash!==location.hash) {
        remember();
        // Real fragment navigation keeps :target, keyboard focus and shared URLs in sync.
        ev.preventDefault();
        if(dest.hash) {
          if(!document.getElementById(decodeURIComponent(dest.hash.slice(1))))return;
          location.hash=dest.hash;
        } else {
          history.pushState({mrLocal:true},'',location.pathname+location.search);
        }
      } else {
        ev.preventDefault();
      }
      if(dest.hash)reveal(dest.hash);
      else window.scrollTo(0,0);
      backLabel();queue();
    } else remember();
  },true);
  addEventListener('popstate',afterNavigation);
  addEventListener('pageshow',e=>{
    if(e.persisted) {backLabel();queue();return}
    const type=performance.getEntriesByType('navigation')[0]?.type;
    if(type==='back_forward')afterNavigation();
    else if(type!=='reload' && location.hash)requestAnimationFrame(()=>reveal(location.hash));
  });
  addEventListener('hashchange',()=>{
    if (history.state==null) {
      try {history.replaceState({mrLocal:true},'')} catch {}
    }
    afterNavigation();
  });
  progress();
})();
