 <!DOCTYPE html>
 index.html
 <!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<title>КУРАЖ GOLD — Standoff 2 · Обмен голды</title>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800&family=Playfair+Display:wght@700;800&display=swap" rel="stylesheet">
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<style>
:root{
  --bg:#030915;
  --panel:rgba(8,20,42,.86);
  --panel-2:rgba(12,28,56,.92);
  --ice:rgba(125,178,255,.52);
  --ice-bright:rgba(170,212,255,.88);
  --ice-glow:rgba(85,155,255,.35);
  --gold:#f5c653;
  --gold-l:#ffe99e;
  --gold-d:#c98f1a;
  --text:#eef5ff;
  --muted:#93a8c9;
  --teal:#58e6c0;
  --snow:#eef6ff;
}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html,body{margin:0;padding:0;overflow-x:hidden;background:#02060f;color:var(--text);font-family:Inter,system-ui,sans-serif}
body{display:flex;justify-content:center;min-height:100vh}
.app{position:relative;width:100%;max-width:460px;min-height:100vh;overflow-x:hidden;background:#040a17;box-shadow:0 0 60px #000}

/* Фон */
.bg{position:fixed;top:0;left:50%;transform:translateX(-50%);width:100%;max-width:460px;height:100vh;z-index:0;pointer-events:none;overflow:hidden;background:#040b19}
.bg svg{width:100%;height:100%;object-fit:cover;display:block}
.bg:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(3,9,22,.25),rgba(3,7,16,.68))}
.snow{position:fixed;top:0;left:50%;transform:translateX(-50%);width:100%;max-width:460px;height:100vh;z-index:1;pointer-events:none;overflow:hidden}
.fl{position:absolute;top:-14px;color:#dceeff;opacity:.75;font-size:10px;animation:fall linear infinite;text-shadow:0 0 6px #9fd0ff}
@keyframes fall{to{transform:translateY(106vh) translateX(24px) rotate(220deg);opacity:.1}}

.wrap{position:relative;z-index:2;padding:10px 10px 96px;min-height:100vh}

/* Снежные шапки на панелях */
.snowcap{position:relative}
.snowcap:before{
  content:"";position:absolute;top:-4px;left:6px;right:6px;height:14px;pointer-events:none;z-index:3;
  background:
    radial-gradient(ellipse 24px 9px at 12% 65%, #f3f9ff 70%, transparent 74%),
    radial-gradient(ellipse 34px 11px at 30% 45%, #ffffff 72%, transparent 76%),
    radial-gradient(ellipse 38px 12px at 52% 55%, #f4faff 72%, transparent 76%),
    radial-gradient(ellipse 30px 10px at 74% 48%, #ffffff 72%, transparent 76%),
    radial-gradient(ellipse 26px 9px at 91% 62%, #edf6ff 70%, transparent 74%);
  filter:drop-shadow(0 2px 3px rgba(120,180,255,.35));
}

/* Шапка */
.topbar{
  background:linear-gradient(180deg,rgba(13,30,62,.92),rgba(7,17,37,.92));
  border:1px solid var(--ice);
  border-radius:20px;
  padding:12px 12px 10px;
  box-shadow:0 0 18px var(--ice-glow), inset 0 1px 0 rgba(255,255,255,.15);
  margin-top:8px;
}
.brandrow{display:flex;justify-content:space-between;align-items:center;gap:8px}
.blogo{display:flex;align-items:center;gap:9px;min-width:0}
.bird{width:36px;height:36px;flex-shrink:0;filter:drop-shadow(0 0 8px rgba(245,198,83,.55))}
.bname{font-family:'Playfair Display',serif;font-size:19px;font-weight:800;background:linear-gradient(180deg,#fff7d6,#f5c653 55%,#c98f1a);-webkit-background-clip:text;background-clip:text;color:transparent;line-height:1.1;white-space:nowrap}
.bsub{font-size:8.5px;letter-spacing:1.4px;color:#9ec0f0;font-weight:700;text-transform:uppercase;margin-top:2px}
.bright{display:flex;flex-direction:column;align-items:flex-end;gap:6px}
.sndrow{display:flex;align-items:center;gap:6px}
.snd{background:rgba(8,18,38,.85);border:1px solid var(--ice);border-radius:99px;padding:5px 10px;color:var(--text);font-size:10.5px;font-weight:700;cursor:pointer;white-space:nowrap}
.speaker{width:22px;height:22px;border-radius:50%;background:rgba(15,35,70,.9);border:1px solid var(--ice);display:flex;align-items:center;justify-content:center;font-size:11px}
.brow{display:flex;align-items:center;gap:6px}
.blbl{font-size:11px;color:#a9c3ea;font-weight:700}
.bval{display:flex;align-items:center;gap:5px;background:rgba(5,12,26,.9);border:1px solid var(--gold);border-radius:99px;padding:4px 11px;font-size:13px;font-weight:800;color:var(--gold-l);box-shadow:0 0 12px rgba(245,198,83,.25)}
.coin{width:15px;height:15px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff3bf,#f5c653 55%,#a87210);display:inline-block;box-shadow:0 0 6px #f5c653}
.plus{width:30px;height:30px;border-radius:50%;border:2px solid #fff2c2;background:linear-gradient(180deg,#ffe99e,#e2ab2b);color:#241704;font-size:20px;font-weight:900;cursor:pointer;line-height:1;box-shadow:0 0 14px rgba(245,198,83,.6)}

/* Верхние 3 вкладки */
.main-tabs{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:10px}
.mtab{
  position:relative;border-radius:17px;padding:14px 6px 9px;
  background:linear-gradient(180deg,rgba(14,32,64,.9),rgba(7,17,36,.92));
  border:1px solid var(--ice);color:#c7dcfb;
  display:flex;flex-direction:column;align-items:center;gap:3px;
  font-weight:700;font-size:13px;cursor:pointer;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.12), 0 4px 12px rgba(0,0,0,.4);
}
.mtab .ico{font-size:16px;line-height:1}
.mtab.on{
  background:linear-gradient(180deg,#ffe699 0%,#f5c653 58%,#cc931f 100%);
  color:#1f1402;border-color:#fff0bd;
  box-shadow:0 0 18px rgba(245,198,83,.55);
}
.santa-hat{
  position:absolute;top:-12px;left:-6px;width:38px;height:28px;pointer-events:none;
  transform:rotate(-16deg);filter:drop-shadow(0 2px 3px rgba(0,0,0,.5));
}

/* Заголовок страницы */
.page-title{
  display:flex;align-items:center;justify-content:space-between;
  margin:12px 4px 6px;
  font-family:'Playfair Display',serif;font-size:28px;font-weight:800;
  background:linear-gradient(180deg,#ffffff,#c7e0ff 55%,#7daef5);
  -webkit-background-clip:text;background-clip:text;color:transparent;
  text-shadow:0 0 18px rgba(120,180,255,.35);
}
.page-title.gold-title{background:linear-gradient(180deg,#fff5cb,#f5c653 55%,#c98f1a);-webkit-background-clip:text;background-clip:text}

/* Панели / карточки */
.pan{
  background:var(--panel);border:1px solid var(--ice);border-radius:17px;
  padding:13px 14px;margin-top:10px;backdrop-filter:blur(8px);
  box-shadow:0 0 14px rgba(70,140,255,.18), inset 0 1px 0 rgba(255,255,255,.1);
}
.pt{font-family:'Playfair Display',serif;font-size:18px;font-weight:700;margin:0 0 7px;color:#f2f8ff}
.row{display:flex;justify-content:space-between;align-items:center;font-size:14px;font-weight:600}
.goldtx{color:var(--gold-l);font-family:'Playfair Display',serif;font-weight:700}

.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:9px}
.g2{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;margin-top:9px}
.btn{
  border-radius:14px;padding:11px 6px;font-family:'Playfair Display',serif;
  font-size:13.5px;font-weight:700;text-align:center;cursor:pointer;
  border:1px solid var(--ice);background:linear-gradient(180deg,rgba(14,32,64,.85),rgba(7,17,36,.9));
  color:#e6f1ff;box-shadow:inset 0 1px 0 rgba(255,255,255,.1);line-height:1.2;
}
.btn:active{transform:scale(.98)}
.btn.gold{
  background:linear-gradient(180deg,#ffe99e,#f5c653 58%,#cc931f);
  color:#1c1202;border-color:#fff2c2;
  box-shadow:0 0 18px rgba(245,198,83,.45), inset 0 1px 0 rgba(255,255,255,.65);
}
.btn.act{
  background:linear-gradient(180deg,rgba(110,85,30,.8),rgba(48,36,12,.88));
  border-color:var(--gold);color:var(--gold-l);box-shadow:0 0 12px rgba(245,198,83,.3);
}
.btn.sub{border-radius:99px;font-size:12.5px}
.btn.lg{padding:13px;font-size:15.5px}

.inp{
  width:100%;background:rgba(4,10,22,.9);border:1px solid var(--ice);
  border-radius:13px;padding:12px;color:#fff;font-size:15px;font-weight:700;outline:none;margin-top:6px;
}
.inp::placeholder{color:#6e85a8}
.hint{font-size:11.5px;color:#b7cdf2;text-align:center;margin:10px 4px 4px;opacity:.9}

.ic{
  background:var(--panel);border:1px solid var(--ice);border-radius:15px;
  padding:11px 13px;margin-top:9px;backdrop-filter:blur(8px);
}
.ic h4{margin:0 0 4px;font-family:'Playfair Display',serif;font-size:16px;color:#f4f9ff}
.ic p{margin:0;font-size:11.5px;line-height:1.4;color:#b6c9e8}

/* Статистика / списки */
.srow{
  display:flex;justify-content:space-between;align-items:center;
  background:var(--panel);border:1px solid rgba(125,178,255,.32);
  border-radius:13px;padding:11px 13px;margin-top:7px;font-size:13px;font-weight:600;
}
.srow b{font-family:'Playfair Display',serif;color:var(--gold-l);font-size:13.5px}

.lead{
  display:flex;justify-content:space-between;align-items:center;
  background:var(--panel);border:1px solid rgba(125,178,255,.42);
  border-radius:14px;padding:10px 13px;margin-top:8px;
}
.lead .nm{font-family:'Playfair Display',serif;font-size:15px;font-weight:700}
.lead .am{font-family:'Playfair Display',serif;font-size:15px;font-weight:800;color:var(--gold-l);text-align:right}
.lead .pz{font-size:11px;font-weight:700;color:var(--teal);text-align:right}

.empty-box{
  text-align:center;padding:18px 12px;color:#8fa9cf;font-size:12.5px;
  background:rgba(7,17,36,.65);border:1px dashed rgba(125,178,255,.35);border-radius:14px;margin-top:9px;
}

/* Инвентарь */
.invsum{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:9px}
.invst{background:var(--panel);border:1px solid var(--ice);border-radius:14px;padding:10px 13px}
.invst span{display:block;font-size:10.5px;color:var(--muted)}
.invst b{display:block;margin-top:2px;font-family:'Playfair Display',serif;font-size:17px;color:var(--gold-l)}
.skinlist{display:flex;flex-direction:column;gap:9px;margin-top:9px}
.scard{background:var(--panel);border:1px solid var(--ice);border-radius:15px;padding:11px 12px;cursor:pointer}
.scard.sel{border-color:var(--gold);box-shadow:0 0 14px rgba(245,198,83,.35)}
.thumb{width:86px;height:58px;background:rgba(4,10,22,.82);border:1px solid rgba(125,178,255,.22);border-radius:10px;display:flex;align-items:center;justify-content:center;margin-bottom:7px;padding:3px}
.thumb svg,.cimg svg,.ucard .em svg{width:100%;height:100%;display:block}
.snm{font-weight:700;font-size:13px;color:#fff}
.spz{font-size:12px;font-weight:700;color:var(--gold-l);margin:3px 0 7px}
.sell{background:rgba(14,32,64,.88);border:1px solid var(--ice);color:#e6f1ff;border-radius:9px;padding:6px 12px;font-size:12px;font-weight:600;cursor:pointer}

/* Покупка */
.ftop{display:flex;gap:8px;margin-top:9px}
.sort,.cart{background:var(--panel);border:1px solid var(--ice);border-radius:13px;padding:10px 12px;color:#eaf3ff;font-size:13px;font-weight:700;cursor:pointer}
.sort{flex:1;display:flex;justify-content:space-between}
.fprices{display:grid;grid-template-columns:1fr 1fr 1.05fr;gap:7px;margin-top:8px}
.pf label{display:block;font-size:10px;color:var(--muted);margin-bottom:3px}
.pf input{width:100%;background:var(--panel);border:1px solid var(--ice);border-radius:11px;padding:9px;color:#fff;font-size:13px;outline:none}
.clr{align-self:end;height:36px;background:rgba(12,28,56,.8);border:1px solid rgba(125,178,255,.35);border-radius:11px;color:var(--muted);font-size:10px;font-weight:700;cursor:pointer}
.cat{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:10px}
.ccard{background:var(--panel);border:1px solid var(--ice);border-radius:13px;padding:7px 5px 7px;display:flex;flex-direction:column;align-items:center;text-align:center;min-width:0}
.cimg{width:100%;height:54px;display:flex;align-items:center;justify-content:center;padding:2px}
.ctit{font-size:9.5px;font-weight:700;color:#fff;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;width:100%}
.crar{font-size:7.5px;font-weight:700;color:var(--muted);margin:2px 0}
.cpz{font-size:10.5px;font-weight:800;color:var(--gold-l);margin-bottom:5px}
.cctl{display:flex;align-items:center;justify-content:space-between;width:100%;background:rgba(8,18,38,.9);border:1px solid rgba(125,178,255,.28);border-radius:8px;padding:2px}
.qb{width:22px;height:20px;border-radius:5px;border:none;font-size:13px;font-weight:800;cursor:pointer}
.qm{background:rgba(30,55,95,.75);color:#cde2ff}
.qp{background:linear-gradient(180deg,#ffe99e,#e2ab2b);color:#1c1202}
.qv{font-size:11px;font-weight:700}

/* Апгрейд */
.banner{display:flex;align-items:center;gap:8px;background:var(--panel);border:1px solid var(--ice);border-radius:14px;padding:9px 12px;margin-top:8px;font-size:11.5px;line-height:1.35}
.info-i{width:22px;height:22px;border-radius:50%;background:linear-gradient(180deg,#69adff,#2c66c9);color:#031026;font-weight:900;display:flex;align-items:center;justify-content:center;font-size:13px;flex-shrink:0}
.feed{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
.fc{background:var(--panel);border:1px solid var(--ice);border-radius:13px;padding:8px 9px;font-size:9.5px;color:var(--muted);min-width:0}
.fc strong{display:block;font-size:10.5px;color:#fff;margin:2px 0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.fc .gain{color:var(--teal);font-weight:800;font-size:11px}

.ustage{display:grid;grid-template-columns:1fr 140px 1fr;align-items:center;gap:5px;margin-top:10px}
.ustage>div{min-width:0}
.slot{
  background:var(--panel);border:1px solid var(--ice);border-radius:16px;
  padding:9px 4px;height:154px;display:flex;flex-direction:column;align-items:center;justify-content:space-between;width:100%;
  box-shadow:0 0 14px rgba(70,140,255,.18);
}
.slot h5{margin:0;font-family:'Playfair Display',serif;font-size:13px;color:#f0f7ff}
.dash{
  width:66px;height:66px;border-radius:50%;border:2px dashed rgba(145,195,255,.55);
  margin:auto;display:flex;align-items:center;justify-content:center;
  font-size:26px;color:#d4e6ff;background:rgba(4,10,22,.5);padding:4px;overflow:hidden;
}
.wheel{position:relative;width:100%;max-width:140px;aspect-ratio:1/1;margin:0 auto;display:flex;align-items:center;justify-content:center}
.wheel-svg-wrap{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.ring{
  width:66%;height:66%;border-radius:50%;
  background:radial-gradient(circle,#16243d 0%,#070f1f 76%);
  box-shadow:inset 0 0 14px #000;
  display:flex;align-items:center;justify-content:center;
  transition:transform 2.2s cubic-bezier(.2,.8,.2,1);position:relative;z-index:2;
}
.ring svg{width:48%;height:48%}
.pct{display:flex;gap:4px;margin-top:6px}
.chip{
  flex:1;background:var(--panel);border:1px solid var(--ice);border-radius:99px;
  padding:5px 0;font-size:10.5px;font-weight:700;text-align:center;cursor:pointer;color:#dbeaff;
}
.chip.on{
  border-color:var(--gold);color:#1c1202;
  background:linear-gradient(180deg,#ffe99e,#e5b033);
}
.slide{display:flex;align-items:center;gap:8px;background:var(--panel);border:1px solid var(--ice);border-radius:14px;padding:8px 10px;margin-top:8px}
.cpill{background:linear-gradient(180deg,#ffe99e,#e2ab2b);color:#1c1202;border-radius:99px;padding:4px 10px;font-size:12px;font-weight:800;white-space:nowrap}
input[type=range]{flex:1;min-width:0;accent-color:#f5c653}
.betv{font-family:'Playfair Display',serif;font-size:14px;font-weight:700;color:var(--gold-l);min-width:40px;text-align:right}
.ugrid{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:9px}
.ucard{background:var(--panel);border:1px solid var(--ice);border-radius:13px;padding:8px 4px;text-align:center;cursor:pointer;min-width:0}
.ucard.on{border-color:var(--gold);box-shadow:0 0 14px rgba(245,198,83,.45)}
.ucard .em{height:44px;display:flex;align-items:center;justify-content:center;padding:2px}
.ucard .nm{font-size:9.5px;font-weight:700;color:#fff;margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ucard .rz{font-size:7.5px;color:var(--muted);font-weight:700}
.ucard .pz{font-size:10.5px;font-weight:800;color:var(--gold-l)}
.myitems{display:inline-flex;align-items:center;gap:6px;background:var(--panel);border:1px solid var(--ice);border-radius:99px;padding:7px 12px;margin-top:10px;font-size:12px;font-weight:700;cursor:pointer}
.cnt{background:linear-gradient(180deg,#ffe99e,#e2ab2b);color:#1c1202;border-radius:99px;padding:1px 7px;font-size:11px;font-weight:800}

/* Нижнее меню */
.nav{
  position:fixed;bottom:8px;left:50%;transform:translateX(-50%);
  width:calc(100% - 20px);max-width:440px;display:grid;grid-template-columns:repeat(3,1fr);gap:6px;
  background:rgba(6,15,32,.94);border:1px solid var(--ice-bright);border-radius:19px;padding:6px;z-index:50;
  backdrop-filter:blur(12px);box-shadow:0 8px 26px #000,0 0 18px rgba(90,155,255,.25);
}
.nv{
  border-radius:14px;border:1px solid transparent;background:rgba(12,26,52,.78);
  padding:7px 4px;display:flex;flex-direction:column;align-items:center;gap:2px;
  color:#9db7e0;cursor:pointer;font-family:'Playfair Display',serif;font-size:12px;font-weight:700;
}
.nv.on{
  background:linear-gradient(180deg,rgba(115,88,32,.78),rgba(48,36,12,.9));
  border-color:var(--gold);color:var(--gold-l);
  box-shadow:0 0 14px rgba(245,198,83,.35);
}

.toast{
  position:fixed;bottom:86px;left:50%;transform:translateX(-50%) translateY(20px);
  background:rgba(8,20,42,.97);border:1px solid var(--gold);color:var(--gold-l);
  padding:9px 15px;border-radius:99px;font-size:12px;font-weight:700;z-index:99;
  opacity:0;pointer-events:none;transition:.25s;white-space:nowrap;max-width:90vw;overflow:hidden;text-overflow:ellipsis;
}
.toast.on{opacity:1;transform:translateX(-50%)}
.hide{display:none!important}
@media(max-width:360px){.ustage{grid-template-columns:1fr 118px 1fr}.slot{height:144px}.dash{width:56px;height:56px}}
</style>
</head>
<body>
<div class="app">
  <!-- Зимний синий фон с ёлками и домиком -->
  <div class="bg">
    <svg viewBox="0 0 460 960" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#020814"/><stop offset="45%" stop-color="#071936"/><stop offset="100%" stop-color="#0b1b36"/></linearGradient>
        <radialGradient id="win" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#fff3c4" stop-opacity=".98"/><stop offset="38%" stop-color="#ffbe4a" stop-opacity=".8"/><stop offset="75%" stop-color="#d47612" stop-opacity=".32"/><stop offset="100%" stop-color="#d47612" stop-opacity="0"/></radialGradient>
        <radialGradient id="bulb" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="#fffbe6"/><stop offset="38%" stop-color="#ffd873"/><stop offset="72%" stop-color="#f3a02e" stop-opacity=".55"/><stop offset="100%" stop-color="#f3a02e" stop-opacity="0"/></radialGradient>
        <linearGradient id="sn" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#f3f9ff"/><stop offset="100%" stop-color="#9cb7de"/></linearGradient>
      </defs>
      <rect width="460" height="960" fill="url(#sky)"/>
      <g fill="#dceeff" opacity=".65"><circle cx="140" cy="44" r="1.3"/><circle cx="210" cy="88" r="1"/><circle cx="285" cy="58" r="1.4"/><circle cx="340" cy="105" r="1.1"/><circle cx="405" cy="70" r="1.2"/><circle cx="250" cy="150" r="1"/></g>
      <!-- Ёлка слева -->
      <g>
        <polygon points="-30,95 130,245 80,250 175,410 110,408 200,580 135,578 215,740 145,738 225,920 -40,920" fill="#071a1a"/>
        <polygon points="-25,105 116,250 72,253 160,415 98,412 183,585 122,582 197,745 132,740 208,920 -40,920" fill="#0c2c2b"/>
        <polygon points="-20,125 99,260 62,263 137,420 85,418 159,590 106,588 173,750 114,746 181,920 -40,920" fill="#124040" opacity=".9"/>
        <path d="M-10,145 Q45,168 92,202 Q52,198 12,182 Z" fill="#e4f0ff" opacity=".65"/>
        <path d="M-15,265 Q58,295 128,338 Q72,330 18,310 Z" fill="#e4f0ff" opacity=".6"/>
        <path d="M-20,405 Q65,440 142,490 Q78,478 18,455 Z" fill="#e4f0ff" opacity=".52"/>
        <path d="M-20,555 Q60,590 135,640 Q70,628 12,602 Z" fill="#e4f0ff" opacity=".45"/>
        <path d="M12,175 C55,205 22,255 68,292 C105,322 52,382 102,418 C142,448 88,515 138,558" fill="none" stroke="#eab949" stroke-width="2.2" stroke-dasharray="4 9" opacity=".88"/>
        <g><circle cx="38" cy="140" r="14" fill="url(#bulb)"/><circle cx="72" cy="182" r="12" fill="url(#bulb)"/><circle cx="26" cy="225" r="16" fill="url(#bulb)"/><circle cx="88" cy="262" r="13" fill="url(#bulb)"/><circle cx="48" cy="315" r="17" fill="url(#bulb)"/><circle cx="112" cy="355" r="14" fill="url(#bulb)"/><circle cx="32" cy="392" r="15" fill="url(#bulb)"/><circle cx="84" cy="438" r="16" fill="url(#bulb)"/><circle cx="136" cy="478" r="13" fill="url(#bulb)"/><circle cx="42" cy="512" r="18" fill="url(#bulb)"/></g>
      </g>
      <!-- Снег -->
      <path d="M0,850 Q120,810 240,845 T460,835 L460,960 L0,960 Z" fill="#7093c4" opacity=".42"/>
      <path d="M0,885 Q145,845 275,880 T460,870 L460,960 L0,960 Z" fill="#d0e2fa" opacity=".62"/>
      <!-- Домик со светящимся окном справа -->
      <g transform="translate(235,650)">
        <circle cx="138" cy="185" r="125" fill="url(#win)" opacity=".75"/>
        <rect x="52" y="120" width="165" height="165" fill="#3a2214"/>
        <polygon points="26,128 136,26 246,128 232,138 136,48 40,138" fill="url(#sn)"/>
        <path d="M18,130 Q136,12 254,130" stroke="#f3f9ff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".92"/>
        <rect x="102" y="146" width="68" height="68" rx="3" fill="#ffdf7e" stroke="#2d1708" stroke-width="5"/>
        <rect x="102" y="146" width="68" height="68" rx="3" fill="url(#win)"/>
        <line x1="136" y1="146" x2="136" y2="214" stroke="#2d1708" stroke-width="4.5"/>
        <line x1="102" y1="180" x2="170" y2="180" stroke="#2d1708" stroke-width="4.5"/>
      </g>
      <!-- Подарки и снеговик -->
      <g transform="translate(280,880)">
        <rect x="0" y="8" width="64" height="50" rx="4" fill="#9a1f1a" stroke="#4a0c09" stroke-width="2"/>
        <rect x="26" y="8" width="12" height="50" fill="#e8b949"/>
        <rect x="0" y="28" width="64" height="10" fill="#e8b949"/>
      </g>
      <g transform="translate(375,805)">
        <circle cx="36" cy="132" r="38" fill="url(#sn)"/>
        <circle cx="36" cy="82" r="29" fill="url(#sn)"/>
        <circle cx="36" cy="42" r="22" fill="url(#sn)"/>
        <circle cx="28" cy="38" r="2.6" fill="#121212"/><circle cx="44" cy="38" r="2.6" fill="#121212"/>
        <polygon points="36,42 56,46 36,49" fill="#f28b22"/>
        <path d="M17,58 Q36,68 55,58 L53,68 Q36,76 19,68 Z" fill="#b8231d"/>
        <ellipse cx="36" cy="22" rx="29" ry="6" fill="#17191d"/>
        <rect x="19" y="-4" width="34" height="25" rx="3" fill="#22262c"/>
        <rect x="19" y="13" width="34" height="6" fill="#e5b63c"/>
      </g>
    </svg>
  </div>
  <div class="snow" id="snow"></div>

  <div class="wrap">
    <!-- Шапка -->
    <div class="topbar snowcap">
      <div class="brandrow">
        <div class="blogo">
          <svg class="bird" viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg">
            <path d="M24 4 L29 15 L43 12 L33 22 L41 29 L28 27 L26 39 L24 44 L22 39 L20 27 L7 29 L15 22 L5 12 L19 15 Z" fill="#f5c653" stroke="#fff3c4" stroke-width="1.2"/>
            <circle cx="24" cy="20" r="3" fill="#3a2605"/>
          </svg>
          <div>
            <div class="bname">КУРАЖ GOLD</div>
            <div class="bsub">STANDOFF 2 · ОБМЕН ГОЛДЫ</div>
          </div>
        </div>
        <div class="bright">
          <div class="sndrow">
            <button class="snd" id="sndBtn" onclick="toggleSnd()">Звук: выкл.</button>
            <span class="speaker">🔊</span>
          </div>
          <div class="brow">
            <span class="blbl">Баланс</span>
            <span class="bval"><span class="coin"></span><span id="topBal">0 G</span></span>
            <button class="plus" onclick="go('cab');setCab('bal')">+</button>
          </div>
        </div>
      </div>
    </div>

    <!-- Верхние 3 вкладки -->
    <div class="main-tabs">
      <div class="mtab on snowcap" id="mtab-upg" onclick="go('upg')">
        <svg class="santa-hat" viewBox="0 0 44 32" xmlns="http://www.w3.org/2000/svg">
          <path d="M4 27 C1 12 18 1 34 5 C22 8 15 15 17 27 Z" fill="#d32f2f"/>
          <path d="M2 26 Q13 21 25 26 Q18 31 8 30 Z" fill="#f6f9ff"/>
          <circle cx="36" cy="5" r="4.5" fill="#fff"/>
        </svg>
        <span class="ico">▲</span><span>Апгрейд</span>
      </div>
      <div class="mtab snowcap" id="mtab-shop" onclick="go('shop')"><span class="ico">🛍</span><span>Покупка</span></div>
      <div class="mtab snowcap" id="mtab-cab" onclick="go('cab')"><span class="ico">👤</span><span>Кабинет</span></div>
    </div>

    <!-- ================= ЭКРАН АПГРЕЙД ================= -->
    <div id="screen-upg">
      <div class="page-title">Апгрейд <span style="font-size:24px">❄</span></div>

      <div class="banner snowcap">
        <span class="info-i">i</span>
        <div>Задание дня: <b>5 апгрейдов</b> — получите <b>2%</b> от их суммы. Осталось <b id="taskLeft">5</b>.</div>
      </div>

      <div class="feed">
        <div class="fc snowcap"><strong>Пока нет апгрейдов</strong>Лента пуста<div class="gain">0 G</div></div>
        <div class="fc snowcap"><strong>Пока нет апгрейдов</strong>Лента пуста<div class="gain">0 G</div></div>
      </div>

      <div class="ustage">
        <div>
          <div class="slot snowcap">
            <h5>Твои скины</h5>
            <div class="dash" id="ownSlot" onclick="openPick('own')">+</div>
          </div>
          <div class="pct">
            <div class="chip on" onclick="setPct(1,this)">1%</div>
            <div class="chip" onclick="setPct(10,this)">10%</div>
            <div class="chip" onclick="setPct(55,this)">55%</div>
          </div>
        </div>

        <div class="wheel">
          <svg class="wheel-svg-wrap" viewBox="0 0 144 144" xmlns="http://www.w3.org/2000/svg">
            <defs><radialGradient id="wg" cx="50%" cy="50%" r="50%"><stop offset="48%" stop-color="#f5c653" stop-opacity=".42"/><stop offset="100%" stop-color="#f5c653" stop-opacity="0"/></radialGradient></defs>
            <circle cx="72" cy="72" r="68" fill="url(#wg)"/>
            <circle cx="72" cy="72" r="62" fill="none" stroke="#f5c653" stroke-width="5" stroke-dasharray="12 5"/>
            <circle cx="72" cy="72" r="53" fill="none" stroke="#f5c653" stroke-width="2.5" opacity=".9"/>
            <polygon points="72,1 80,14 64,14" fill="#f5c653"/>
            <rect x="68" y="-6" width="8" height="12" rx="2" fill="#ffe99e"/>
            <polygon points="63,-6 72,-13 81,-6" fill="#f5c653"/>
          </svg>
          <div class="ring" id="ring">
            <svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg">
              <path d="M14 40 L32 22 L50 40 L42 40 L32 30 L22 40 Z" fill="#d2e2ff"/>
              <path d="M18 51 L32 37 L46 51 L39 51 L32 44 L25 51 Z" fill="#8fb1e6"/>
            </svg>
          </div>
        </div>

        <div>
          <div class="slot snowcap">
            <h5>Цель</h5>
            <div class="dash" id="tgtSlot" onclick="openPick('tgt')">+</div>
          </div>
          <div class="pct">
            <div class="chip on" onclick="setMult(2,this)">×2</div>
            <div class="chip" onclick="setMult(3,this)">×3</div>
            <div class="chip" onclick="setMult(5,this)">×5</div>
          </div>
        </div>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:8px;gap:8px">
        <div class="slide" style="margin-top:0;flex:1">
          <button class="btn" style="padding:3px 8px;border-radius:99px" onclick="setBet(0)">−</button>
          <span class="cpill" id="goldChip">G Голда</span>
          <input type="range" id="betRange" min="0" max="10000" value="0" oninput="setBet(this.value)">
          <button class="btn" style="padding:3px 8px;border-radius:99px" onclick="addBet(100)">+</button>
          <span class="betv" id="betVal">0 G</span>
        </div>
        <button class="btn" style="padding:7px 11px;border-radius:99px" onclick="quickBet()">Быстро</button>
      </div>

      <button class="btn lg snowcap" style="width:100%;margin-top:10px;font-size:17px" onclick="doUpgrade()">❄ Апгрейд ❄</button>

      <div class="pan snowcap" style="text-align:center;margin-top:11px">
        <div style="font-size:12px;color:#b7d0f5">Пока нет доступных скинов</div>
      </div>

      <div class="myitems snowcap" onclick="go('cab');setCab('inv')">
        <span>🎁 Мои предметы</span> <span class="cnt" id="myUpgCnt">0/5</span>
      </div>
      <div style="font-size:11.5px;color:var(--muted);margin:8px 4px 0">Предметов не осталось</div>
      <div style="text-align:center;font-size:11.5px;color:#9ab7e6;margin-top:14px">Политика конфиденциальности</div>
    </div>

    <!-- ================= ЭКРАН ПОКУПКА ================= -->
    <div id="screen-shop" class="hide">
      <div class="page-title gold-title">Покупка</div>
      <div class="ftop">
        <div class="sort snowcap" onclick="toggleSort()"><span id="sortTxt">Сначала дешёвые</span><span>⇅</span></div>
        <div class="cart snowcap" onclick="openCart()">🛒 <span id="cartTxt">Пусто</span></div>
      </div>
      <div class="fprices">
        <div class="pf"><label>Мин., G</label><input id="fMin" type="number" placeholder="От" oninput="renderShop()"></div>
        <div class="pf"><label>Макс., G</label><input id="fMax" type="number" placeholder="До" oninput="renderShop()"></div>
        <button class="clr" onclick="clearCart()">Очистить корзину</button>
      </div>
      <div class="cat" id="catGrid"></div>
      <div id="cartBox" class="pan snowcap hide" style="margin-top:12px">
        <div class="pt">Корзина</div>
        <div id="cartItems" style="font-size:12px;color:#c4d9fa;line-height:1.6"></div>
        <div class="row" style="margin-top:8px"><span>Итого</span><span class="goldtx" id="cartSum">0 G</span></div>
        <button class="btn gold lg" style="width:100%;margin-top:9px" onclick="buyCart()">Купить</button>
      </div>
    </div>

    <!-- ================= ЭКРАН КАБИНЕТ ================= -->
    <div id="screen-cab" class="hide">
      <div class="pan snowcap" style="margin-top:10px">
        <div class="pt">Баланс аккаунта</div>
        <div class="row"><span>Баланс</span><span class="goldtx" id="cabBal">0 G</span></div>
      </div>

      <div class="g3">
        <button class="btn act" id="t-bal" onclick="setCab('bal')">Баланс</button>
        <button class="btn" id="t-inv" onclick="setCab('inv')">Инвентарь</button>
        <button class="btn" id="t-bon" onclick="setCab('bon')">Бонусы</button>
      </div>
      <button class="btn lg" id="t-sta" style="width:100%;margin-top:8px" onclick="setCab('sta')">Статистика</button>

      <!-- КАБИНЕТ: БАЛАНС -->
      <div id="cab-bal">
        <div class="g2">
          <button class="btn sub act" id="b-dep" onclick="setDep(1)">Пополнить</button>
          <button class="btn sub" id="b-wit" onclick="setDep(0)">Вывести</button>
        </div>

        <div id="dep-box">
          <div class="pan snowcap">
            <div class="pt" style="font-size:15px;letter-spacing:.5px">КАССА КУРАЖ GOLD</div>
            <div class="g2" style="margin-top:6px">
              <button class="btn" id="pay-gold" onclick="setPay(1)">Голдой</button>
              <button class="btn gold" id="pay-star" onclick="setPay(2)">Звёздами ⭐</button>
            </div>
            <div class="ic" style="margin-top:8px">
              <div style="font-weight:700;font-size:13.5px;margin-bottom:3px">Оплата звёздами Telegram</div>
              <div style="font-size:11px;color:var(--muted);line-height:1.35">1 ⭐ = 2 G · от 10 ⭐ · до 100 000 ⭐ за раз · +10% бонус к пополнению</div>
              <input class="inp" id="starInp" type="number" value="0" oninput="updateStarCalc()">
              <div class="row" style="font-size:12px;margin-top:8px">
                <span>Получишь на баланс</span>
                <span class="goldtx" id="starOut">0 G</span>
              </div>
              <button class="btn gold lg" style="width:100%;margin-top:9px" onclick="submitStar()">Пополнить +10%</button>
            </div>
          </div>
          <div class="hint">Впиши сумму → выкупи лот в игре → приложи запись.</div>
          <div class="pan">
            <input class="inp" id="amtInp" type="number" placeholder="Сумма в G" style="margin-top:0">
            <button class="btn gold lg" style="width:100%;margin-top:9px" onclick="submitDep()" id="depBtn">Пополнить</button>
          </div>
        </div>

        <div id="wit-box" class="hide">
          <div class="pan snowcap">
            <div class="pt">Вывод голды</div>
            <div class="row" style="margin-bottom:6px"><span>На балансе</span><span class="goldtx" id="witBal">0 G</span></div>
            <div style="font-size:11px;color:var(--muted);margin-bottom:3px">СКОЛЬКО ВЫВЕСТИ</div>
            <input class="inp" id="witInp" type="number" value="0" style="margin-top:0">
            <div class="g3" style="margin-top:8px">
              <button class="btn" onclick="setWit(1000)">1000</button>
              <button class="btn" onclick="setWit('half')">Половина</button>
              <button class="btn" onclick="setWit('all')">Всё</button>
            </div>
            <button class="btn gold lg" style="width:100%;margin-top:9px" onclick="toast('Заявка недоступна: баланс 0 G')">Подать заявку</button>
            <div style="text-align:center;font-size:11px;color:var(--muted);margin-top:6px">Минимум 1000 G</div>
          </div>
          <div class="ic"><p>Вейджер: пока не отыграешь 0 G ставками в апгрейдере, заявку подать нельзя.</p></div>
          <div style="font-size:12px;color:#b7cdf2;margin:9px 4px">Заявок на вывод пока нет.</div>
        </div>

        <div class="ic snowcap"><h4>Рейбек 0,5%</h4><p>Вернём 0 G · твои ставки за сутки 0 G · в 20:00 по Москве · всего возвращено 0 G</p></div>
        <div class="ic snowcap"><h4>Вейджер</h4><p>Отыграть ещё 0 G ставками — после этого открывается вывод</p></div>
        <div class="ic snowcap">
          <h4>Звание</h4>
          <div style="display:flex;align-items:center;gap:8px;margin:7px 0 6px;font-size:12px;font-weight:700;color:var(--gold-l)">
            ★ Рядовой <div style="flex:1;height:7px;border-radius:99px;background:rgba(255,255,255,.12);overflow:hidden"><div style="width:0%;height:100%;background:var(--gold)"></div></div> 0%
          </div>
          <p>Звание растёт от числа апгрейдов. Всего апгрейдов: 0.</p>
        </div>
        <button class="btn lg snowcap" style="width:100%;margin-top:10px;color:var(--gold-l)" onclick="toast('Поддержка: @bagarepa')">Написать в поддержку · @bagarepa</button>
      </div>

      <!-- КАБИНЕТ: ИНВЕНТАРЬ -->
      <div id="cab-inv" class="hide">
        <div class="invsum">
          <div class="invst snowcap"><span>Баланс</span><b id="invBal">0 G</b></div>
          <div class="invst snowcap"><span>Скинов</span><b id="invCnt">0</b></div>
        </div>
        <div class="pt" style="margin-top:12px">Мои скины и продажа</div>
        <div class="row" style="font-size:11.5px"><span>Нажми на скин, чтобы выбрать</span><span class="goldtx" id="invTotal">Всего: 0 G</span></div>
        <div class="g2">
          <button class="btn" onclick="selAllInv()">Выбрать все</button>
          <button class="btn gold" onclick="sellSelected()">Продать всё</button>
        </div>
        <div class="skinlist" id="invList"></div>
      </div>

      <!-- КАБИНЕТ: БОНУСЫ -->
      <div id="cab-bon" class="hide">
        <div class="g3">
          <button class="btn sub act" id="sb-tur" onclick="setBon('tur')">Оборот</button>
          <button class="btn sub" id="sb-fr" onclick="setBon('fr')">Друзья</button>
          <button class="btn sub" id="sb-pro" onclick="setBon('pro')">Промокод</button>
        </div>

        <div id="bon-tur">
          <div class="pt" style="margin-top:12px">Топ по обороту</div>
          <div class="g3">
            <button class="btn sub" onclick="setPeriod(0,this)">1 день</button>
            <button class="btn sub" onclick="setPeriod(1,this)">3 дня</button>
            <button class="btn sub act" onclick="setPeriod(2,this)">Неделя</button>
          </div>
          <div class="ic" style="padding:10px 12px;font-size:11px;line-height:1.4;color:#b7cef2">Оборот — всё, что игрок потратил: ставки голдой и стоимость отданных скинов. Призы: 1 день — 250 / 100 / 50 G, 3 дня — 500 / 250 / 150 G, неделя — 1000 / 500 / 250 G.</div>
          <div style="font-size:11.5px;color:var(--muted);margin-top:10px">Оборот за неделю · призы у первых пяти</div>
          <div class="empty-box">Топ пока пуст. Сделай первый оборот — и займи 1 место!</div>
        </div>

        <div id="bon-fr" class="hide">
          <div class="pan snowcap">
            <div class="pt">Пригласи друга</div>
            <p style="margin:0;font-size:12px;color:#b7cef2">10% от пополнений друга — на твой баланс.</p>
            <div class="row" style="background:rgba(4,10,22,.88);border:1px solid var(--ice);border-radius:13px;padding:11px 13px;margin-top:10px">
              <span style="font-size:12px;color:var(--muted)">Мой код</span>
              <span class="goldtx" style="font-size:18px">0000000000</span>
            </div>
            <div style="margin-top:9px;background:rgba(12,28,56,.65);border:1px dashed rgba(125,178,255,.5);border-radius:12px;padding:10px;font-size:11.5px;word-break:break-all">https://t.me/Kyrajgold_upp_bot</div>
            <div class="g2">
              <button class="btn gold" onclick="copyRef()">Скопировать ссылку</button>
              <button class="btn gold" onclick="shareRef()">Поделиться</button>
            </div>
            <div class="goldtx" style="font-size:13px;margin-top:10px">Друзей: 0 · заработано 0 G</div>
          </div>
          <div class="ic snowcap"><h4>Рейбек 0,5%</h4><p>Вернём 0 G · твои ставки за сутки 0 G · в 20:00 по Москве · всего возвращено 0 G</p></div>
        </div>

        <div id="bon-pro" class="hide">
          <div class="pan snowcap">
            <div class="pt">Промокод</div>
            <input class="inp" id="promoInp" placeholder="КОД" style="text-align:center">
            <button class="btn gold lg" style="width:100%;margin-top:9px" onclick="applyPromo()">Активировать</button>
          </div>
          <div class="ic snowcap"><h4>Рейбек 0,5%</h4><p>Вернём 0 G · твои ставки за сутки 0 G · в 20:00 по Москве · всего возвращено 0 G</p></div>
          <div class="ic snowcap"><h4>Вейджер</h4><p>Отыграть ещё 0 G ставками — после этого открывается вывод</p></div>
        </div>
      </div>

      <!-- КАБИНЕТ: СТАТИСТИКА -->
      <div id="cab-sta" class="hide">
        <div class="pt" style="margin-top:12px">Моя статистика</div>
        <div class="srow"><span>Баланс</span><b id="stBal">0 G</b></div>
        <div class="srow"><span>Выиграно</span><b id="stWon">0 G</b></div>
        <div class="srow"><span>Выигрышей</span><b id="stW">0</b></div>
        <div class="srow"><span>Апгрейдов</span><b id="stU">0</b></div>
        <div class="srow"><span>Проигрышей</span><b id="stL">0</b></div>
        <div class="srow"><span>Друзей</span><b>0</b></div>
        <div class="srow"><span>Заработано с друзей</span><b>0 G</b></div>
        <div class="srow"><span>Бонус за первый апгрейд</span><b>0 G</b></div>
        <div class="ic snowcap"><h4>Рейбек 0,5%</h4><p>Вернём 0 G · твои ставки за сутки 0 G · в 20:00 по Москве · всего возвращено 0 G</p></div>
      </div>
    </div>
  </div>

  <!-- Нижнее меню -->
  <div class="nav">
    <div class="nv on" id="nav-upg" onclick="go('upg')"><span>▲</span><span>Апгрейд</span></div>
    <div class="nv" id="nav-shop" onclick="go('shop')"><span>🛍</span><span>Покупка</span></div>
    <div class="nv" id="nav-cab" onclick="go('cab')"><span>👤</span><span>Кабинет</span></div>
  </div>
</div>
<div class="toast" id="toast"></div>

<script>
const $=id=>document.getElementById(id);
/* Всё по нулям */
let balance=0, pct=1, mult=2, bet=0, sound=false, sortAsc=true;
let selectedOwn=null, selectedTgt=null;
let stats={won:0,wins:0,upg:0,lose:0};
let cart={}, inv=[];

/* Генератор иконок оружия (SVG для каждого скина) */
function weaponSVG(kind,c1,c2){
  const sh=`<ellipse cx="84" cy="82" rx="56" ry="5" fill="#000" opacity=".42"/>`;
  if(kind==='pistol'||kind==='dual'){
    const p=`
      <rect x="44" y="38" width="70" height="13" rx="4" fill="${c1}" stroke="#0a0f18" stroke-width="1.5"/>
      <rect x="108" y="41" width="22" height="7" rx="2" fill="${c2}"/>
      <path d="M68 51 L92 51 L86 80 L62 80 Z" fill="${c2}" stroke="#0a0f18" stroke-width="1.5"/>
      <rect x="52" y="42" width="42" height="4" fill="${c2}" opacity=".85"/>`;
    const g=kind==='dual'
      ?`<g transform="translate(14,2) rotate(-9 50 50)">${p}</g><g transform="translate(34,17) rotate(8 50 50)">${p}</g>`
      :`<g transform="translate(22,6) rotate(-5 50 50)">${p}</g>`;
    return `<svg viewBox="0 0 168 96">${sh}<g filter="drop-shadow(0 3px 4px rgba(0,0,0,.75))">${g}</g></svg>`;
  }
  if(kind==='gloves'){
    return `<svg viewBox="0 0 150 88">
      <g transform="translate(6,6) rotate(-12 38 38)">
        <path d="M22 62 L14 38 C13 32 18 28 23 31 L29 35 L29 16 C29 10 36 10 36 16 L36 34 L40 14 C41 8 48 8 48 14 L47 34 L52 17 C54 11 60 13 59 19 L55 44 C53 56 45 66 34 68 L26 68 Z" fill="#d12a32" stroke="#641015" stroke-width="2"/>
        <path d="M29 35 L36 38 M36 34 L47 37 M27 52 L52 48" stroke="#3a0a0e" stroke-width="2.2" fill="none"/>
        <rect x="18" y="58" width="28" height="11" rx="4" fill="#3b4552" stroke="#13181e" stroke-width="2"/>
      </g>
      <g transform="translate(78,20) rotate(15 28 28)">
        <path d="M16 45 L10 25 C9 21 12 18 16 20 L21 24 L21 10 C21 6 26 6 26 10 L26 22 L28 7 C29 3 34 3 34 8 L34 22 L37 9 C38 5 43 5 42 10 L41 24 L45 14 C47 10 51 12 50 16 L46 36 C44 44 38 50 30 51 L23 51 Z" fill="#b92229" stroke="#631015" stroke-width="2"/>
        <rect x="11" y="43" width="22" height="10" rx="3" fill="#3b4552" stroke="#13181e" stroke-width="2"/>
      </g>
    </svg>`;
  }
  const len=kind==='smg'?76:kind==='sniper'?102:96;
  const body=kind==='sniper'
    ?`<rect x="38" y="44" width="${len}" height="11" rx="4" fill="${c1}" stroke="#0a0f18" stroke-width="1.5"/>`
    :`<rect x="36" y="42" width="${len}" height="15" rx="4" fill="${c1}" stroke="#0a0f18" stroke-width="1.5"/>`;
  const rail=`<rect x="52" y="37" width="${len-18}" height="7" fill="${c2}" opacity=".85"/>`;
  const scope=kind==='sniper'
    ?`<rect x="54" y="25" width="58" height="9" rx="4" fill="#111a29" stroke="${c2}" stroke-width="1.5"/><circle cx="58" cy="29.5" r="4" fill="${c2}"/><circle cx="108" cy="29.5" r="4" fill="${c2}"/><rect x="72" y="34" width="5" height="6" fill="#111a29"/><rect x="90" y="34" width="5" height="6" fill="#111a29"/>`
    :`<rect x="58" y="37" width="18" height="6" rx="2" fill="${c2}"/><rect x="80" y="37" width="22" height="6" rx="2" fill="${c2}" opacity=".8"/>`;
  const bx=36+len-2;
  const barrel=`<rect x="${bx}" y="47" width="${kind==='sniper'?44:30}" height="${kind==='sniper'?4:5}" rx="2" fill="#141c2a"/><rect x="${bx+8}" y="45" width="10" height="8" rx="2" fill="${c2}"/>`;
  const stock=kind==='smg'
    ?`<polygon points="20,46 38,42 38,58 24,60" fill="${c1}" stroke="#0a0f18" stroke-width="1.4"/>`
    :`<polygon points="12,46 38,42 38,60 18,64" fill="${c1}" stroke="#0a0f18" stroke-width="1.4"/>`;
  const mag=kind==='smg'
    ?`<path d="M${bx-32} 56 L${bx-16} 56 L${bx-18} 84 L${bx-32} 84 Z" fill="${c2}" stroke="#0a0f18" stroke-width="1.4"/>`
    :`<path d="M62 56 L82 56 L88 82 L70 82 Z" fill="${c2}" stroke="#0a0f18" stroke-width="1.4"/>`;
  const grip=`<path d="M84 57 L102 57 L96 82 L80 82 Z" fill="${c2}" stroke="#0a0f18" stroke-width="1.4"/>`;
  return `<svg viewBox="0 0 168 96">${sh}<g filter="drop-shadow(0 3px 4px rgba(0,0,0,.75))">${stock}${body}${rail}${scope}${barrel}${mag}${grip}</g></svg>`;
}

/* Каталог скинов с ценами со скринов */
const catalog=[
 {id:1, n:'FAMAS «Battle ...»',  r:'COMMON',   p:0.03, img:weaponSVG('rifle','#e5c13a','#1f2938')},
 {id:2, n:'Berettas «Artifa...»',r:'COMMON',   p:0.04, img:weaponSVG('dual','#1e484d','#2f8a7c')},
 {id:3, n:'M16 «Bastion»',       r:'COMMON',   p:0.05, img:weaponSVG('rifle','#596848','#273424')},
 {id:4, n:'F/S «Corrosion»',     r:'UNCOMMON', p:0.08, img:weaponSVG('pistol','#5c3920','#c27b34')},
 {id:5, n:'FN FAL «Acid Ca...»', r:'COMMON',   p:0.09, img:weaponSVG('rifle','#1a2524','#7be038')},
 {id:6, n:'MAC10 «Cardbo...»',   r:'UNCOMMON', p:0.10, img:weaponSVG('smg','#705c3f','#d1b57c')},
 {id:7, n:'M110 «Tech Sha...»',  r:'COMMON',   p:0.11, img:weaponSVG('sniper','#141d2b','#dba932')},
 {id:8, n:'FN FAL «Suppre...»',  r:'UNCOMMON', p:0.13, img:weaponSVG('rifle','#f0d7de','#dc5b73')},
 {id:9, n:'M40 «Impale»',        r:'COMMON',   p:0.14, img:weaponSVG('sniper','#131c2a','#f2479c')},
 {id:10,n:'FabM «Mayhem»',       r:'RARE',     p:0.18, img:weaponSVG('rifle','#202a42','#78d93b')},
 {id:11,n:'FN FAL «Red-H...»',   r:'RARE',     p:0.22, img:weaponSVG('rifle','#182540','#f4b334')},
 {id:12,n:'VAL «Krait»',         r:'COMMON',   p:0.19, img:weaponSVG('smg','#161f2e','#77879c')},
 {id:13,n:'UMP45 «Crimson»',     r:'RARE',     p:0.25, img:weaponSVG('smg','#1e2d4f','#9c5cff')},
 {id:14,n:'MP7 «Space Blaster»', r:'RARE',     p:0.30, img:weaponSVG('smg','#163154','#49c6ff')},
 {id:15,n:'FN FAL «Empyrean»',   r:'ARCANE',   p:0.45, img:weaponSVG('rifle','#192a4a','#f5c653')}
];

/* Снег */
(function(){
  const s=$('snow');
  for(let i=0;i<34;i++){
    const d=document.createElement('div');
    d.className='fl';d.textContent='❄';
    d.style.left=Math.random()*100+'%';
    d.style.fontSize=(7+Math.random()*8)+'px';
    d.style.animationDuration=(7+Math.random()*10)+'s';
    d.style.animationDelay=(-Math.random()*12)+'s';
    s.appendChild(d);
  }
})();

const fmt=n=>Math.round(n*100)/100+' G';
const fmtRu=n=>Number(n).toLocaleString('ru-RU')+' G';

function toast(t){
  const el=$('toast');el.textContent=t;el.classList.add('on');
  clearTimeout(window._tt);window._tt=setTimeout(()=>el.classList.remove('on'),2200);
}
function toggleSnd(){sound=!sound;$('sndBtn').textContent='Звук: '+(sound?'вкл.':'выкл.');}

function syncUI(){
  $('topBal').textContent=balance+' G';
  $('cabBal').textContent=balance+' G';
  $('invBal').textContent=balance+' G';
  $('stBal').textContent=balance+' G';
  $('witBal').textContent=balance+' G';
  $('invCnt').textContent=inv.length;
  $('myUpgCnt').textContent=inv.length+'/5';
  $('stWon').textContent=fmtRu(stats.won);
  $('stW').textContent=stats.wins;
  $('stU').textContent=stats.upg;
  $('stL').textContent=stats.lose;
  renderInv();
  const c=Object.values(cart).reduce((a,b)=>a+b,0);
  $('cartTxt').textContent=c?c+' шт.':'Пусто';
}

function go(sc){
  ['upg','shop','cab'].forEach(x=>{
    $('screen-'+x).classList.toggle('hide',x!==sc);
    $('nav-'+x).classList.toggle('on',x===sc);
    $('mtab-'+x).classList.toggle('on',x===sc);
  });
  if(sc==='shop')renderShop();
  if(sc==='upg')renderUpg();
  window.scrollTo(0,0);
}

function setCab(v){
  ['bal','inv','bon','sta'].forEach(x=>{
    $('cab-'+x).classList.toggle('hide',x!==v);
    const b=$('t-'+x);
    b.classList.toggle('act',x===v);
    if(x==='sta')b.classList.toggle('gold',x===v);
  });
  if(v==='inv')renderInv();
}

function setDep(m){
  $('dep-box').classList.toggle('hide',m!==1);
  $('wit-box').classList.toggle('hide',m!==0);
  $('b-dep').classList.toggle('act',m===1);
  $('b-wit').classList.toggle('act',m===0);
}
function setPay(m){
  $('pay-gold').classList.toggle('gold',m===1);
  $('pay-star').classList.toggle('gold',m===2);
}
function updateStarCalc(){
  const st=+$('starInp').value||0;
  const g=st*2*1.1;
  $('starOut').textContent=(st>0?Math.round(g*100)/100:0)+' G';
}
function submitStar(){
  const st=+$('starInp').value||0;
  if(st<10)return toast('Минимум 10 звёзд');
  const g=Math.round(st*2*1.1*100)/100;
  balance+=g;syncUI();toast('Демо-пополнение +'+g+' G');
}
function submitDep(){
  const v=+$('amtInp').value;
  if(!v||v<1)return toast('Введи сумму');
  balance+=v;$('amtInp').value='';syncUI();toast('Демо-пополнение +'+v+' G');
}
function setWit(x){
  if(x==='half')$('witInp').value=Math.floor(balance/2);
  else if(x==='all')$('witInp').value=balance;
  else $('witInp').value=x;
}

function setBon(v){
  ['tur','fr','pro'].forEach(x=>{
    $('bon-'+x).classList.toggle('hide',x!==v);
    $('sb-'+x).classList.toggle('act',x===v);
  });
}
function setPeriod(i,el){
  el.parentElement.querySelectorAll('.btn').forEach(b=>b.classList.remove('act'));
  el.classList.add('act');
  toast('Топ пока пуст');
}
function copyRef(){navigator.clipboard?.writeText('https://t.me/Kyrajgold_upp_bot');toast('Ссылка скопирована');}
function shareRef(){if(navigator.share)navigator.share({title:'КУРАЖ GOLD',url:'https://t.me/Kyrajgold_upp_bot'});else copyRef();}
function applyPromo(){
  const v=$('promoInp').value.trim().toUpperCase();
  if(!v)return toast('Введи промокод');
  toast('Промокод не найден');
}

/* Инвентарь (пустой) */
function renderInv(){
  const box=$('invList');if(!box)return;
  if(!inv.length){
    box.innerHTML=`<div class="empty-box">Предметов не осталось</div>`;
  }else{
    box.innerHTML=inv.map((x,i)=>`
      <div class="scard ${x.sel?'sel':''}" onclick="toggleInv(${i})">
        <div class="thumb">${x.img}</div>
        <div class="snm">${x.nm}</div>
        <div class="spz">${fmt(x.pz)}</div>
        <button class="sell" onclick="event.stopPropagation();sellOne(${i})">Продать</button>
      </div>`).join('');
  }
  $('invTotal').textContent='Всего: '+fmtRu(inv.filter(x=>x.sel).reduce((a,b)=>a+b.pz,0));
}
function toggleInv(i){if(inv[i]){inv[i].sel=!inv[i].sel;renderInv();}}
function selAllInv(){inv.forEach(x=>x.sel=true);renderInv();}
function sellOne(i){
  if(!inv[i])return;
  balance+=inv[i].pz;toast('Продано: +'+fmt(inv[i].pz));inv.splice(i,1);syncUI();
}
function sellSelected(){
  const s=inv.filter(x=>x.sel);if(!s.length)return toast('Нет выбранных скинов');
  const sum=s.reduce((a,b)=>a+b.pz,0);
  inv=inv.filter(x=>!x.sel);balance+=sum;toast('Продано на '+fmt(sum));syncUI();
}

/* Магазин */
function renderShop(){
  const mn=+$('fMin').value||0,mx=+$('fMax').value||Infinity;
  const arr=catalog.filter(x=>x.p>=mn&&x.p<=mx).sort((a,b)=>sortAsc?a.p-b.p:b.p-a.p);
  $('sortTxt').textContent=sortAsc?'Сначала дешёвые':'Сначала дорогие';
  $('catGrid').innerHTML=arr.map(x=>`
    <div class="ccard snowcap">
      <div class="cimg">${x.img}</div>
      <div class="ctit">${x.n}</div>
      <div class="crar">${x.r}</div>
      <div class="cpz">${String(x.p).replace('.',',')} G</div>
      <div class="cctl">
        <button class="qb qm" onclick="chCart(${x.id},-1)">−</button>
        <span class="qv">${cart[x.id]||0}</span>
        <button class="qb qp" onclick="chCart(${x.id},1)">+</button>
      </div>
    </div>`).join('');
  renderCart();
}
function toggleSort(){sortAsc=!sortAsc;renderShop();}
function chCart(id,d){cart[id]=(cart[id]||0)+d;if(cart[id]<=0)delete cart[id];renderShop();syncUI();}
function clearCart(){cart={};$('cartBox').classList.add('hide');renderShop();syncUI();}
function openCart(){renderCart(true);}
function renderCart(open){
  const box=$('cartBox'),keys=Object.keys(cart);
  if(open&&keys.length)box.classList.remove('hide');
  if(!keys.length){box.classList.add('hide');return;}
  let sum=0;
  $('cartItems').innerHTML=keys.map(k=>{
    const it=catalog.find(c=>c.id==k),q=cart[k];sum+=it.p*q;
    return `${it.n} × ${q} — <b style="color:var(--gold-l)">${fmt(it.p*q)}</b>`;
  }).join('<br>');
  $('cartSum').textContent=fmt(sum);
  box.dataset.sum=sum;
}
function buyCart(){
  const sum=+$('cartBox').dataset.sum||0;
  if(!sum)return toast('Корзина пуста');
  if(sum>balance)return toast('Недостаточно G: нужно '+fmt(sum));
  balance-=sum;
  Object.keys(cart).forEach(k=>{
    const it=catalog.find(c=>c.id==k);
    for(let i=0;i<cart[k];i++)inv.push({nm:it.n,pz:Math.round(it.p*1000),img:it.img,sel:false});
  });
  cart={};$('cartBox').classList.add('hide');
  toast('Куплено на '+fmt(sum));syncUI();renderShop();
}

/* Апгрейд — рабочие проценты и множители */
function setPct(v,el){
  pct=v;
  el.parentElement.querySelectorAll('.chip').forEach(c=>c.classList.remove('on'));
  el.classList.add('on');
  toast('Шанс: '+v+'%');
}
function setMult(v,el){
  mult=v;
  el.parentElement.querySelectorAll('.chip').forEach(c=>c.classList.remove('on'));
  el.classList.add('on');
}
function setBet(v){
  bet=+v;$('betRange').value=v;$('betVal').textContent=bet+' G';
}
function addBet(v){setBet(Math.min(100000,bet+v));}
function quickBet(){setBet(100);}
function openPick(which){toast('Скинов пока нет (0 G)');}
function renderUpg(){
  if(!inv.length){
    $('upgGrid').innerHTML=`<div class="empty-box" style="grid-column:1/-1">Нет доступных предметов для апгрейда</div>`;
  }
}
function doUpgrade(){
  if(bet<=0)return toast('Добавь голду или выбери скин');
  if(bet>balance)return toast('Недостаточно G на балансе');
  const ring=$('ring');
  ring.style.transition='transform 2.2s cubic-bezier(.2,.8,.2,1)';
  ring.style.transform='rotate(1080deg)';
  $('betRange').disabled=true;
  setTimeout(()=>{
    ring.style.transition='none';ring.style.transform='rotate(0deg)';
    void ring.offsetWidth;$('betRange').disabled=false;
    stats.upg++;balance-=bet;
    const win=Math.random()*100<pct;
    if(win){
      const prize=bet*mult;balance+=prize;stats.won+=prize;stats.wins++;
      toast('🎉 Выигрыш! +'+fmt(prize));
    }else{
      stats.lose++;toast('Не зашло. Попробуй ещё');
    }
    const left=Math.max(0,(+$('taskLeft').textContent||5)-1);
    $('taskLeft').textContent=left;
    syncUI();
  },2200);
}

/* Init — всё по нулям */
syncUI();renderShop();renderUpg();updateStarCalc();
if(window.Telegram?.WebApp){try{Telegram.WebApp.ready();Telegram.WebApp.expand();}catch(e){}}
</script>
</body>
</html>
