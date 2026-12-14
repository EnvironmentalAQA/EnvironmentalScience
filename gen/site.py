"""Static site generator - environmental palette, topic hub pages, subtopic pages,
progress tracking, filtering / search, timed self-marked mock papers, dark mode,
print styles and a quick-fire random-question mode.  All state lives in the browser's
localStorage so the site still works as plain files with no server."""
import math, os, re, html, json
from bank.topics import PAPERS, subtopic_index, BOOK
from .model import Table as QTable, Chart
from .pdf import plain, LEVELS_9, LEVELS_25, nice_axis as _nice_axis, minor_count as _minor_count
from .marking import scheme
from bank.official_index import OFFICIAL_INDEX
try:
    from bank.old_index import OLD_INDEX, OLD_FILES   # old AQA Environmental Studies papers (tools/old_index.py)
except ImportError:
    OLD_INDEX, OLD_FILES = {}, {}
from bank.exemplars import EXEMPLARS, ESSAY_EXEMPLARS
from bank.terms import TERMS
from . import diagrams

EXAM_SECONDS = 3 * 60 * 60   # AQA 7447: each paper is 3 hours

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Source+Sans+3:ital,wght@0,400;0,600;0,700;1,400&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Young+Serif&family=Mulish:wght@400;600;700&display=swap');  /* subject fonts */
:root{--ink:#22302a;--muted:#5c6660;--paper:#f6f3ec;--card:#fff;--line:#dcd6c8;--soft:#ece6d8;--accent:#3f6b4a;--accent-2:#1f3d2b;--accent-soft:#e6f0dc;
--navy:#1f3d2b;--copper:#8b5e3c;--ms:#eef5e8;--ms-line:#cfe0bf;--input:#fff;--good:#3f8f5a;--bad:#c0554a;--warn:#d9a441;
--m1:#3f6b4a;--m2:#2f5f73;--m3:#5e8f5a;--m4:#8b5e3c;--m5:#b07a2a;--m6:#4f7d74;--m7:#6b5a8e;--p1:#2f5f73;--p2:#3f6b4a;
--shadow:0 1px 2px rgba(31,61,43,.06),0 4px 14px rgba(31,61,43,.05);
/* the older EnvSci names, kept so every older rule follows the same palette */
--forest:var(--navy);--moss:var(--accent);--leaf:#7fb069;--leaf-light:var(--accent-soft);--sand:var(--paper);--sand-dark:var(--soft);--earth:var(--copper);
--stone:var(--muted);--head:var(--navy);--ms-bg:var(--ms);--note-bg:#fff8e6;--note-line:#ecd9a3;--ok:var(--good);
--p1-light:#e2edf2;--p2-light:#e6f0dc;--ac-bg:#eef7ea;--ac-line:#c6e0b8;--rj-bg:#fdf1ef;--rj-line:#edc9c4}
[data-theme=dark]{--ink:#e4e8e2;--muted:#a6b0a8;--paper:#131a15;--card:#192219;--line:#2c3a31;--soft:#1c2620;--accent:#8fc17f;--accent-2:#a9d49a;--accent-soft:#22301f;
--navy:#0f1a13;--copper:#d6a878;--ms:#1f2d21;--ms-line:#33513a;--input:#0f1611;--shadow:0 1px 2px rgba(0,0,0,.3);--head:#dfe9d9;--note-bg:#2b2716;--note-line:#5a4c22;
--p1-light:#1c3140;--p2-light:#22301f;--ac-bg:#1b2a1d;--ac-line:#35533c;--rj-bg:#2b1d1b;--rj-line:#5a3732}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:'Source Sans 3',Segoe UI,Arial,sans-serif;font-size:17px;line-height:1.55;color:var(--ink);background:var(--paper)}
h1,h2,h3,.brand,.num{font-family:Outfit,'Segoe UI',sans-serif;letter-spacing:-.01em}
main h2,main h3,.q .qh .num{color:var(--head)}
a{color:var(--accent)}sub,sup{font-size:.72em;line-height:0}code{background:var(--soft);padding:1px 5px;border-radius:4px;font-size:.9em}
.wrap{max-width:1140px;margin:0 auto;padding:0 20px}
header.top{background:var(--navy);color:#fff;position:sticky;top:0;z-index:30}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:60px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:700;font-size:1.15rem}
.brand svg{display:block;box-sizing:border-box;width:38px;height:38px;padding:8px;border-radius:10px;color:#fff;flex:none;background:linear-gradient(145deg,color-mix(in oklab,#3f8f5a 82%,#fff),#3f8f5a 55%,color-mix(in oklab,#3f8f5a 75%,#000));box-shadow:inset 0 1px 0 rgba(255,255,255,.25),inset 0 -2px 0 rgba(0,0,0,.2),0 6px 16px -8px #3f8f5a;transition:transform .22s}.brand:hover svg{transform:rotate(-6deg) scale(1.06)}@media (prefers-reduced-motion:reduce){.brand svg{transition:none}.brand:hover svg{transform:none}}
nav.main{display:flex;flex-wrap:wrap;align-items:center;gap:2px}nav.main a{color:#d9def0;text-decoration:none;padding:7px 11px;border-radius:8px;font-size:.95rem}
nav.main a:hover,nav.main a.on{background:rgba(255,255,255,.12);color:#fff}
.tbtn{background:rgba(255,255,255,.1);border:1px solid rgba(255,255,255,.25);color:#fff;border-radius:8px;padding:5px 10px;cursor:pointer;font:inherit;font-size:.88rem;margin-left:6px}
.hero{background:linear-gradient(135deg,#1f3d2b 0%,#2f5a3f 55%,#5e8f5a 120%);color:#fff;padding:46px 0 40px;position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;right:-60px;top:-40px;width:420px;height:420px;background:radial-gradient(circle,rgba(255,255,255,.10) 0 2px,transparent 3px) 0 0/22px 22px;transform:rotate(12deg);opacity:.7}
.hero .wrap{position:relative;z-index:1}.hero h1{margin:0 0 8px;font-size:2.3rem;line-height:1.15}.hero p{margin:0;max-width:780px;color:#dfe6f3}
.hero.small{padding:30px 0 26px}.hero.small h1{font-size:1.8rem}
.crumbs{font-size:.88rem;margin-bottom:10px;color:#bcc7dc}.crumbs a{color:#fff}.crumbs span{margin:0 6px;opacity:.7}
.pill{display:inline-block;border:1px solid rgba(255,255,255,.35);background:rgba(255,255,255,.1);border-radius:999px;padding:2px 11px;font-size:.82rem;margin:10px 6px 0 0}
main{padding:26px 0 50px}
h2.sec{font-size:1.45rem;margin:30px 0 12px;display:flex;align-items:center;gap:12px}h2.sec:after{content:"";flex:1;height:1px;background:var(--line)}
.grid{display:grid;gap:16px}.g2{grid-template-columns:repeat(2,1fr)}.g3,.grid3{grid-template-columns:repeat(3,1fr)}.g4,.grid4{grid-template-columns:repeat(4,1fr)}
.grid3,.grid4{display:grid;gap:16px}
@media(max-width:900px){.g3,.g4,.grid3,.grid4{grid-template-columns:1fr 1fr}}@media(max-width:640px){.g2,.g3,.g4,.grid3,.grid4{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;box-shadow:var(--shadow)}
.card h3{margin:0 0 6px;font-size:1.15rem}.card p{margin:0 0 8px;color:var(--muted)}
.stat{font-family:Outfit,sans-serif;font-size:2rem;font-weight:700;color:var(--accent);line-height:1.1}
.btn,a.btn,button.btn{display:inline-block;background:var(--accent);color:#fff!important;text-decoration:none;border:0;border-radius:9px;padding:8px 14px;font:inherit;font-weight:600;font-size:.93rem;cursor:pointer}
.btn:hover,a.btn:hover,button.btn:hover{background:var(--accent-2)}
.btn.ghost,a.btn.ghost,button.btn.ghost{background:transparent;color:var(--accent)!important;border:1.5px solid var(--accent)}.btn.ghost:hover{background:var(--accent-soft)}
.btn.sm{padding:4px 10px;font-size:.84rem}
[data-theme=dark] .btn:not(.ghost),[data-theme=dark] .links a.nt{color:#10180f!important}
.ppill{display:inline-block;font-size:.74rem;font-weight:700;border-radius:5px;padding:0 6px;color:#fff;margin-right:3px}.ppill.p1{background:var(--p1)}.ppill.p2{background:var(--p2)}
/* topics as chemistry's modules: a coloured head, then a two-column list of rows */
.mod{border-left:5px solid var(--mc,var(--accent))}
.mod-1{--mc:var(--m1)}.mod-2{--mc:var(--m2)}.mod-3{--mc:var(--m3)}.mod-4{--mc:var(--m4)}.mod-5{--mc:var(--m5)}.mod-6{--mc:var(--m6)}.mod-7{--mc:var(--m7)}
.modhead{display:flex;align-items:baseline;flex-wrap:wrap;gap:6px 12px;margin:26px 0 10px}.modhead .tag{background:var(--mc);color:#fff;border-radius:8px;padding:2px 10px;font-family:Outfit;font-weight:600;font-size:.95rem}
.modhead h2{margin:0;font-size:1.3rem}.modhead h2 a{color:inherit;text-decoration:none}.modhead h2 a:hover{color:var(--accent)}.modhead .pp{color:var(--muted);font-size:.9rem}
.tlist{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}@media(max-width:760px){.tlist{grid-template-columns:1fr}}
.tlist.one{grid-template-columns:1fr}
.trow{display:flex;gap:12px;align-items:center;text-decoration:none;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;transition:transform .1s,box-shadow .1s}
a.trow:hover{transform:translateY(-1px);box-shadow:var(--shadow)}
.trow .code{font-family:Outfit;font-weight:700;color:var(--mc,var(--accent));min-width:66px;font-size:.92rem}.trow .nm{font-weight:600}.trow a.nm{color:inherit;text-decoration:none}.trow a.nm:hover{color:var(--accent)}
.trow .meta{font-size:.84rem;color:var(--muted)}.trow>div{flex:1;min-width:0}.trow .prog{margin-top:6px}.trow .prog .bar{max-width:none}.trow .links{margin-top:8px}
.paper-head{display:flex;align-items:center;gap:14px;margin:8px 0 14px}.paper-head .tag{white-space:nowrap;font-family:Outfit,sans-serif;font-size:1rem;font-weight:600;color:#fff;border-radius:8px;padding:2px 10px}
.tag.p1{background:var(--p1)}.tag.p2{background:var(--p2)}.paper-head span.assessed{color:var(--muted);font-size:.95rem}
.papers2{display:grid;grid-template-columns:1fr 1fr;gap:14px 28px;align-items:start}
.papers2 .paper-head{display:block;position:sticky;top:var(--hdr,60px);z-index:6;background:var(--paper);margin:0;padding:10px 0 8px;border-bottom:1px solid var(--line)}
.papers2 .paper-head .tag{display:inline-block}.papers2 .paper-head span.assessed{display:block;font-size:.85rem;margin-top:5px;min-height:1.3em}
.papers2 table.list{margin:10px 0 0}
table.list.compact th,table.list.compact td{padding:7px 10px;font-size:.9rem;vertical-align:top}
table.list.compact td:first-child{font-family:Outfit,sans-serif;white-space:nowrap}
table.list.compact td a{text-decoration:none;font-weight:600;white-space:nowrap}table.list.compact td a:hover{text-decoration:underline}
table.list.compact a.sit{background:var(--accent-soft);border:1px solid var(--accent);border-radius:999px;padding:1px 9px}
.tcov{display:inline-block;margin-left:8px;vertical-align:baseline}.tcov summary{cursor:pointer;color:var(--muted);font-size:.78rem;white-space:nowrap}
.tcov[open]{display:block;margin:3px 0 0}.tcov>div{font-size:.8rem;color:var(--muted);line-height:1.45;margin-top:3px}
@media(max-width:900px){.papers2{grid-template-columns:1fr}.papers2 .paper-head{position:static}}
.links{display:flex;flex-wrap:wrap;gap:6px}.links a{font-size:.8rem;padding:2px 9px;border-radius:7px;text-decoration:none;border:1.5px solid var(--accent);background:transparent;color:var(--accent);font-weight:600}
.links a:hover{background:var(--accent-soft)}.links a.nt{background:var(--accent);color:#fff}
table.list{border-collapse:collapse;width:100%;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;font-size:.94rem;margin:10px 0 20px}
table.list th,table.list td{padding:9px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}table.list th{background:var(--soft)}table.list tr:last-child td{border-bottom:0}
table.list a{font-weight:600;text-decoration:none}
/* tabs (topic page) */
.tabs{display:flex;gap:6px;flex-wrap:wrap;border-bottom:1px solid var(--line);margin:18px 0 12px}
.tabs button{background:none;border:0;border-bottom:3px solid transparent;padding:9px 12px;font:inherit;font-weight:600;color:var(--muted);cursor:pointer}
.tabs button.on{color:var(--ink);border-color:var(--accent)}.tabs .n{font-size:.78rem;background:var(--soft);border-radius:999px;padding:1px 7px;margin-left:4px}
.panel{display:none}.panel.on{display:block}
/* question cards, as on the chemistry site */
.q{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--line);border-radius:14px;padding:16px 20px;margin:16px 0;box-shadow:var(--shadow)}
.q[data-status="1"]{border-left-color:var(--warn)}.q[data-status="2"]{border-left-color:var(--good)}
.q .qh{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line);padding-bottom:8px;margin-bottom:10px}
.q .qh .num{font-weight:700;font-size:1.08rem}.q .meta{font-size:.84rem;color:var(--muted)}.q .qh .right{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.tagt{display:inline-block;font-size:.76rem;background:var(--soft);border-radius:999px;padding:1px 8px;margin:0 3px 3px 0;color:var(--muted);text-decoration:none}a.tagt:hover{color:var(--accent)}
.q .part{display:grid;grid-template-columns:52px 1fr;gap:4px;margin:10px 0}.q .part .pn{font-weight:700;font-family:Outfit,sans-serif}
.q .marks{float:right;font-weight:700;margin-left:10px;font-size:.92rem}.q .pbody{min-width:0}.qtags{margin:-2px 0 6px}
.q table.data{border-collapse:collapse;margin:10px auto;background:var(--card)}.q table.data th,.q table.data td{border:1px solid var(--muted);padding:5px 10px;text-align:center;font-size:.93rem}.q table.data th{background:var(--soft)}
.q .cap{text-align:center;font-weight:700;font-size:.92rem;margin:10px 0 2px}
.q ul.mcq{list-style:none;padding-left:10px}.q ul.mcq li:before{content:"\\2610  ";}
.q ul.plabels{list-style:none;margin:7px 0 2px;padding:0}.q ul.plabels li{font-weight:600;margin:4px 0;padding-left:12px;border-left:3px solid var(--accent-soft)}
svg.chart{max-width:100%;height:auto;display:block;margin:6px auto;background:#fff;border-radius:8px}
details.ms{margin-top:12px;border:1px solid var(--ms-line);background:var(--ms);border-radius:10px;padding:0 12px 6px}
details.ms>summary{cursor:pointer;padding:8px 0;font-weight:700;color:var(--accent);list-style:none}details.ms>summary::-webkit-details-marker{display:none}
details.ms>summary:before{content:"\\25B8  "}details.ms[open]>summary:before{content:"\\25BE  "}
details.ms ul{margin:6px 0 8px 18px;padding:0}details.ms .lvl{font-size:.88rem;margin:4px 0;color:var(--muted)}details.ms .src{font-size:.85rem;color:var(--copper);margin-top:8px;border-top:1px dashed var(--ms-line);padding-top:6px}
.deepintro{color:var(--muted);font-size:.92rem;margin:-4px 0 10px}
details.deep{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--accent);border-radius:10px;padding:10px 16px;margin:10px 0}
details.deep summary{cursor:pointer;font-weight:700;font-family:Outfit,sans-serif;font-size:1.05rem}
details.deep[open] summary{margin-bottom:6px;padding-bottom:6px;border-bottom:1px solid var(--line)}
.deepb p{margin:8px 0;line-height:1.6}.deepb ol,.deepb ul{margin:8px 0 8px 20px}.deepb li{margin:5px 0;line-height:1.55}
.deepb .step{background:var(--paper);border-radius:8px;padding:8px 12px;margin:8px 0;font-size:.95rem}
@media print{details.deep{display:block}details.deep summary{list-style:none}.deepb{display:block!important}}
.note{background:var(--accent-soft);border:1px solid var(--ms-line);border-radius:12px;padding:12px 16px;font-size:.95rem}
footer{border-top:1px solid var(--line);padding:22px 0 30px;color:var(--muted);font-size:.85rem}footer a{color:var(--accent)}
.hidden{display:none!important}.muted{color:var(--muted)}.small{font-size:.86rem}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px}@media(max-width:860px){.two{grid-template-columns:1fr}}
/* progress */
.st{display:inline-flex;gap:4px;margin-left:auto}.st button{font-family:inherit;font-size:.78rem;border:1px solid var(--line);background:var(--soft);color:var(--ink);border-radius:999px;padding:2px 9px;cursor:pointer}
.st button:hover{border-color:var(--moss)}.st button.on[data-s="1"]{background:var(--warn);color:#fff;border-color:var(--warn)}.st button.on[data-s="2"]{background:var(--ok);color:#fff;border-color:var(--ok)}
.prog{display:flex;align-items:center;gap:10px;font-size:.82rem;color:var(--stone);margin-top:8px}.prog .bar{flex:1;height:6px;background:var(--soft);border-radius:4px;overflow:hidden;display:flex;max-width:260px}
.prog .bar .ok{background:var(--ok);height:100%}.prog .bar .wk{background:var(--warn);height:100%}.prog .pl{white-space:nowrap;min-width:90px}
.hero .prog{color:rgba(255,255,255,.85)}.hero .prog .bar{background:rgba(255,255,255,.25)}
/* filter bar & tools */
.filterbar{position:sticky;top:var(--hdr,60px);z-index:10;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 14px;margin:8px 0 14px;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;font-size:.92rem;box-shadow:var(--shadow)}
.filterbar input[type=search]{flex:1 1 220px;font:inherit;padding:7px 10px;border:1px solid var(--line);border-radius:8px;background:var(--input);color:var(--ink)}
.filterbar label{font-size:.85rem;color:var(--stone);display:inline-flex;align-items:center;gap:4px;cursor:pointer}.filterbar .chip{border:1px solid var(--line);border-radius:999px;padding:2px 10px;background:var(--sand);color:var(--stone);font-size:.82rem;cursor:pointer;font-family:inherit}
.filterbar .chip.on{background:var(--moss);color:#fff;border-color:var(--moss)}.filterbar .cnt{font-size:.85rem;color:var(--stone);margin-left:auto}
.filterbar select{font:inherit;font-size:.88rem;padding:5px 8px;border:1px solid var(--line);border-radius:8px;background:var(--input);color:var(--ink)}
.tools{position:sticky;top:calc(var(--hdr,60px) + 4px);z-index:20;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:8px 14px;margin:10px 0;display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;box-shadow:var(--shadow)}
.tools .time{font-family:Outfit,sans-serif;font-size:1.5rem;font-weight:700;color:var(--head);min-width:120px}.tools .time.low{color:var(--bad)}
.tools .score{font-weight:700;color:var(--moss)}.tools .score b{font-family:Outfit,sans-serif;font-size:1.3rem}.tools .pct{font-size:.85rem;color:var(--stone)}
.tools button{font-family:inherit;font-size:.88rem;padding:6px 12px;border-radius:8px;border:1px solid var(--moss);background:transparent;color:var(--moss);cursor:pointer}.tools button.primary{background:var(--moss);color:#fff}
.aw{display:flex;align-items:center;gap:8px;margin:4px 0 8px;font-size:.88rem;color:var(--stone)}.aw input{width:64px;font:inherit;padding:3px 6px;border:1px solid var(--line);border-radius:6px;background:var(--input);color:var(--ink)}
.q.hide{display:none}
/* quick-fire & search */
.qf-controls{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin:8px 0 14px;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 14px;box-shadow:var(--shadow)}.qf-controls label{font-size:.9rem;color:var(--stone);display:inline-flex;gap:5px;align-items:center}
.qf-controls select,.qf-controls input[type=search]{font:inherit;padding:6px 10px;border:1px solid var(--line);border-radius:8px;background:var(--input);color:var(--ink)}
.kbd{font-size:.8rem;color:var(--stone)}.kbd kbd{border:1px solid var(--line);border-radius:4px;padding:0 5px;background:var(--sand-dark);font-family:inherit}
.res{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;margin:8px 0;text-decoration:none;color:inherit;transition:transform .1s,box-shadow .1s}.res:hover{transform:translateY(-1px);box-shadow:var(--shadow)}
.res .t{font-weight:700;color:var(--head)}.res .m{font-size:.82rem;color:var(--stone)}.res .s{font-size:.92rem;margin-top:4px}.res mark{background:#ffe58a;color:#222;border-radius:3px;padding:0 2px}
.empty{color:var(--stone);font-style:italic}
/* mark scheme points, levels, links */
.mspart{margin:10px 0 14px;background:var(--card);border:1px solid var(--ms-line);border-radius:10px;padding:9px 13px 11px}
.msh{display:flex;align-items:center;gap:9px;flex-wrap:wrap;padding-bottom:6px;margin-bottom:6px;border-bottom:1px solid var(--ms-line)}
.msh b{font-family:Outfit,sans-serif;font-size:1.02rem;color:var(--head)}.msh .mtot{font-size:.78rem;color:var(--earth);font-weight:700}
.msh .mtag{font-size:.74rem;font-weight:700;background:var(--leaf-light);color:var(--moss);border:1px solid var(--leaf);border-radius:999px;padding:1px 10px}
.msh .tcount{margin-left:auto;font-size:.78rem;color:var(--stone)}.msh .tcount.full{color:var(--ok);font-weight:700}
.mrule{font-size:.85rem;color:var(--stone);margin:0;line-height:1.45}
ol.pts,ul.pts{list-style:none;margin:5px 0 7px 0!important;padding:0}
ol.pts>li,ul.pts>li{display:flex;gap:10px;align-items:flex-start;padding:7px 0;border-top:1px dashed var(--ms-line)}
ol.pts>li:first-child,ul.pts>li:first-child{border-top:0}
.pb{flex:1;min-width:0}.pm{margin:0;line-height:1.5}.plab{color:var(--moss)}
ul.pd{list-style:none;margin:5px 0 0 0!important;padding:0 0 0 11px;border-left:2px solid var(--ms-line)}
ul.pd>li{font-size:.92rem;color:var(--stone);margin:3px 0;line-height:1.45}
.pa{font-size:.93rem;margin:5px 0 0}
.ortag{font-size:.68rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--earth);border:1px solid var(--line);border-radius:4px;padding:0 4px;margin-right:5px}
button.mk,span.mk{flex:0 0 auto;min-width:32px;text-align:center;font-family:inherit;font-size:.74rem;font-weight:700;border-radius:7px;padding:3px 7px;margin-top:2px}
button.mk{cursor:pointer;color:var(--moss);background:var(--sand);border:1px solid var(--leaf)}button.mk:hover{background:var(--leaf-light)}
button.mk.on{background:var(--ok);border-color:var(--ok);color:#fff}button.mk.on:after{content:" \2713"}
span.mk{color:var(--stone);background:var(--sand);border:1px solid var(--line)}
.tol{font-size:.88rem;border-radius:8px;padding:7px 11px;margin:7px 0 0}
.tol>b{display:block;font-size:.72rem;text-transform:uppercase;letter-spacing:.06em;margin-bottom:3px}
.tol ul{list-style:disc;margin:0 0 0 17px!important;padding:0}.tol li{margin:3px 0;line-height:1.45}
.tol.ac{background:var(--ac-bg);border:1px solid var(--ac-line)}.tol.ac>b{color:var(--moss)}
.tol.rj{background:var(--rj-bg);border:1px solid var(--rj-line)}.tol.rj>b{color:var(--bad)}
.mnote{font-size:.82rem;color:var(--stone);font-style:italic;margin:8px 0 0}
.mshelp{font-size:.85rem;margin:6px 0 0;color:var(--stone)}.mshelp summary{cursor:pointer;color:var(--moss);font-weight:700}
.mshelp ul{margin:6px 0 0 18px}.mshelp li{margin:3px 0}
table.levels{border-collapse:collapse;width:100%;margin:6px 0 10px;font-size:.86rem;background:var(--card)}table.levels th,table.levels td{border:1px solid var(--ms-line);padding:5px 8px;text-align:left;vertical-align:top}table.levels th{background:var(--sand-dark)}table.levels td.r{white-space:nowrap;font-weight:700;color:var(--earth)}
ul.ind{margin:4px 0 8px 18px}
.st button.lnk{padding:2px 7px}
#totop{position:fixed;right:18px;bottom:18px;z-index:15;background:var(--moss);color:#fff;border:0;border-radius:50%;width:42px;height:42px;font-size:1.2rem;cursor:pointer;box-shadow:0 3px 10px rgba(0,0,0,.25);opacity:0;pointer-events:none;transition:opacity .2s}#totop.show{opacity:1;pointer-events:auto}
.jump{display:flex;flex-wrap:wrap;gap:6px;margin:8px 0 4px}.jump a{font-size:.82rem;padding:3px 10px;border-radius:999px;border:1px solid var(--line);background:var(--sand);color:var(--moss);text-decoration:none;font-weight:600}.jump a:hover{background:var(--leaf-light)}
.real .row{display:flex;gap:6px 14px;align-items:center;flex-wrap:wrap;background:var(--card);border:1px solid var(--line);border-left:5px solid var(--p1);border-radius:12px;padding:10px 14px;margin:8px 0;font-size:.95rem;box-shadow:var(--shadow)}.real .row.p2{border-left-color:var(--p2)}.real .row.old{border-left-color:var(--muted)}.real .row.empty{border-left-color:var(--line);color:var(--muted);font-style:italic}.real .row .ser{font-family:Outfit,sans-serif;font-weight:700;min-width:150px}.real .row .qn{color:var(--muted);font-size:.86rem;min-width:90px}.real .row .t{flex:1 1 260px}
.oldtag{display:inline-block;font-size:.7rem;font-weight:700;letter-spacing:.03em;text-transform:uppercase;padding:1px 7px;border-radius:999px;border:1px solid var(--stone);color:var(--stone);vertical-align:middle}
.real .row a{font-size:.84rem;padding:3px 10px;border-radius:9px;border:1.5px solid var(--accent);color:var(--accent);background:transparent;text-decoration:none;font-weight:600;white-space:nowrap}.real .row a:hover{background:var(--accent-soft)}
/* real AQA questions, shown open: the question cropped from the paper, its mark scheme one click away */
.q.past{border-left:5px solid var(--p1)}.q.past.p2{border-left-color:var(--p2)}.q.past.old{border-left-color:var(--muted)}
.q.past .ptitle{color:var(--muted);font-size:.92rem;margin:2px 0 10px}
.q.past .crop{background:#fff;border:1px solid var(--line);border-radius:10px;padding:10px;margin:8px 0;overflow-x:auto}
.q.past .crop img{display:block;max-width:100%;height:auto;margin:0 auto}
.q.past .acts{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:8px}
.q.past .msimg{margin-top:10px}.q.past .msimg[hidden]{display:none}
.q.past .showms.on{background:var(--accent-2)}
.bans{margin:8px 0 4px}.bans .wa{min-height:110px}.q.past .acts .aw{margin-left:auto;font-size:.86rem;color:var(--stone);display:inline-flex;align-items:center;gap:6px}
.q.past .acts .aw input{width:58px;font:inherit;padding:3px 6px;border:1px solid var(--line);border-radius:6px;background:var(--input);color:var(--ink)}
.pimg{margin:6px 0 10px;text-align:center}.pimg img{max-width:100%;height:auto}
[data-theme="dark"] .q.past .crop{filter:invert(.88) hue-rotate(180deg);background:#fff}
/* paper builder */
.bctl{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 20px;margin:14px 0}
.brow{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px 26px;align-items:start}
.bfield{display:flex;flex-direction:column;gap:7px}
.bfield>label:first-child{font-weight:700;color:var(--head);font-size:.92rem}
.bfield input[type=number]{font:inherit;font-size:1.3rem;font-family:Outfit,sans-serif;font-weight:700;color:var(--head);padding:6px 10px;border:1px solid var(--line);border-radius:8px;background:var(--input);width:130px}
.bfield input[type=range]{width:100%;max-width:260px;accent-color:var(--moss)}
.bfield .hint{font-size:.85rem;color:var(--stone)}
.bfield .opt{font-size:.9rem;color:var(--stone);display:inline-flex;align-items:center;gap:6px;cursor:pointer}
.presets{display:flex;gap:6px;flex-wrap:wrap}
.presets .chip,.bphead .chip{border:1px solid var(--line);border-radius:999px;padding:3px 12px;background:var(--sand);color:var(--moss);font-size:.82rem;cursor:pointer;font-family:inherit;font-weight:600}
.presets .chip:hover,.bphead .chip:hover{background:var(--leaf-light);border-color:var(--leaf)}
.bavail{margin-top:14px;padding-top:12px;border-top:1px solid var(--line);font-size:.9rem;color:var(--stone)}
.bavail .warn{color:var(--bad);font-weight:600}
.btn.primary[disabled]{opacity:.45;cursor:not-allowed}
.bphead{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin:26px 0 10px}
.tgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));gap:16px}
.tcard{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px}
.tcard .th{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;font-family:Outfit,sans-serif;font-size:1.03rem;color:var(--head);cursor:pointer;padding-bottom:8px;border-bottom:1px solid var(--line)}
.tcard .th .pn{margin-left:auto;font-family:"Source Sans 3",sans-serif;font-size:.76rem;color:var(--stone);font-weight:600;white-space:nowrap}
.tcard .subs{display:flex;flex-direction:column;gap:3px;margin-top:8px}
.tcard .sub{display:block;font-size:.9rem;padding:4px 6px;border-radius:7px;cursor:pointer;line-height:1.35}
.tcard .sub:hover{background:var(--sand)}
.tcard .sub .cnt{display:block;font-size:.76rem;color:var(--stone);margin-left:21px}
.bout{margin-top:10px}
.bpaper-head{background:var(--card);border:1px solid var(--line);border-left:5px solid var(--moss);border-radius:14px;padding:16px 22px;margin:26px 0 8px}
.bpaper-head h2{margin:0 0 4px;font-size:1.5rem;color:var(--head)}
.bpaper-head .meta{margin:0;font-size:.92rem;color:var(--stone)}
.bpaper-head .meta .warn{color:var(--warn)}
.bpaper-head .tools{position:static;box-shadow:none;border:0;padding:12px 0 0;margin:8px 0 0;border-top:1px solid var(--line);border-radius:0}
.bsec{margin:18px 0 26px}
.bsec>h3{font-family:Outfit,sans-serif;font-size:1.25rem;color:var(--head);margin:0 0 4px;display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.bsec>h3 .m{font-size:.8rem;font-weight:700;color:var(--moss);background:var(--leaf-light);border:1px solid var(--leaf);border-radius:999px;padding:1px 10px;font-family:"Source Sans 3",sans-serif}
.bsec>h3:after{content:"";flex:1;height:1px;background:var(--line);min-width:30px}
.bsec .sub{font-size:.9rem;color:var(--stone);margin:0 0 10px}.bsec .sub.empty{font-style:italic}
.bsec .real .row label.aw{margin-left:auto;font-size:.82rem;color:var(--stone);display:inline-flex;align-items:center;gap:6px}
.bsec .real .row label.aw input{width:58px;font:inherit;padding:3px 6px;border:1px solid var(--line);border-radius:6px;background:var(--input);color:var(--ink)}
@media(max-width:720px){.tgrid{grid-template-columns:1fr}}
/* boxed AQA question numbers + printable paper */
.qbox{display:inline-flex;gap:2px;vertical-align:middle;white-space:nowrap}
.qbox>span{display:inline-block;min-width:1.15em;padding:0 3px;border:1px solid var(--head);border-radius:2px;text-align:center;font-family:Outfit,sans-serif;font-weight:700;line-height:1.35}
.qbox>span.dot{border:0;min-width:.3em;padding:0}
.bsec .real .row .ser .qbox>span{border-color:var(--stone)}
.pdfdoc{display:none}
@media screen{body.pdfmode>:not(#bPrint){display:none!important}body.pdfmode #bPrint{display:block;max-width:820px;margin:0 auto;padding:30px}}
@media print{body.pdfmode>:not(#bPrint){display:none!important}body.pdfmode #bPrint{display:block}
 body.pdfmode{background:#fff;color:#000;font-size:11pt;font-family:Arial,Helvetica,sans-serif}
 #bPrint .qbox>span{border-color:#000}
 #bPrint .pq{page-break-inside:auto}
 #bPrint .ppart{page-break-inside:avoid}
 #bPrint .pcover{page-break-after:always}
 #bPrint svg.chart,#bPrint table.data{page-break-inside:avoid}
}
#bPrint{color:#000;background:#fff;line-height:1.45}
#bPrint .pcover{border:1px solid #000;padding:26px 30px;margin-bottom:22px}
#bPrint .pc-top{font-size:1.1rem}
#bPrint .pcover h1{font-family:Arial,Helvetica,sans-serif;font-size:1.9rem;letter-spacing:.01em;margin:2px 0 6px;color:#000}
#bPrint .pc-sub{font-size:.95rem;margin-bottom:4px}
#bPrint .pc-topics{font-weight:700;font-size:1.05rem;margin:10px 0 16px}
#bPrint table.pc-info{border-collapse:collapse;width:100%;margin-bottom:14px}
#bPrint table.pc-info th,#bPrint table.pc-info td{border:1px solid #000;padding:5px 9px;text-align:left;font-size:.9rem;vertical-align:top}
#bPrint table.pc-info th{width:130px;background:#f2f2f2;white-space:nowrap}
#bPrint .pc-note{font-size:.88rem;border-left:3px solid #000;padding:4px 0 4px 10px;margin-bottom:18px}
#bPrint .pc-name{display:flex;gap:30px;margin-top:22px}
#bPrint .pc-name span{flex:1;border-bottom:1px solid #000;padding-bottom:22px;font-size:.85rem}
#bPrint h2.psec{font-size:1.15rem;border-bottom:2px solid #000;padding-bottom:4px;margin:26px 0 12px;color:#000;font-family:Arial,Helvetica,sans-serif}
#bPrint .pq{margin:0 0 20px}
#bPrint .pqh{display:flex;gap:12px;align-items:flex-start;margin:12px 0 4px}
#bPrint .pqt{flex:1;min-width:0}
#bPrint .pqt p{margin:0 0 7px}
#bPrint .pmk{font-weight:700;white-space:nowrap;font-size:.9rem}
#bPrint .popen{font-size:.86rem}
#bPrint .ppart{margin:0 0 14px}
#bPrint .alines{margin:6px 0 0}
#bPrint .aline{border-bottom:1px dotted #777;height:1.65em}
#bPrint ul.plabels{list-style:none;margin:6px 0 0;padding:0}
#bPrint ul.plabels li{font-weight:700;border-bottom:1px dotted #777;padding:0 0 2px;margin:10px 0 0}
#bPrint ul.mcq{list-style:none;padding-left:4px}
#bPrint table.data{border-collapse:collapse;margin:10px auto}
#bPrint table.data th,#bPrint table.data td{border:1px solid #000;padding:4px 10px;text-align:center;font-size:.88rem}
#bPrint .cap{text-align:center;font-weight:700;margin:10px 0 2px}
#bPrint svg.chart{max-width:460px;display:block;margin:6px auto}
#bPrint .pms .pmsb{border:1px solid #000;padding:8px 12px;font-size:.9rem}
#bPrint .pms .mspart{border:0;border-top:1px solid #bbb;border-radius:0;padding:8px 0;margin:0;background:none}
#bPrint .pms .mspart:first-child{border-top:0}
#bPrint .pms button.mk{background:#fff;color:#000;border:1px solid #000;cursor:default}
#bPrint .pend{text-align:center;font-weight:700;margin:24px 0;letter-spacing:.06em}
#bPrint .pdfbar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 16px;margin-bottom:20px;font-size:.9rem;color:var(--ink)}
#bPrint .pdfbar span{color:var(--stone);flex:1;min-width:200px}
#bPrint .pdfbar button{font-family:inherit;font-size:.88rem;padding:6px 14px;border-radius:8px;border:1px solid var(--moss);background:transparent;color:var(--moss);cursor:pointer}#bPrint .pdfbar button.primary{background:var(--moss);color:#fff}
#bPrint .mtag{background:none;border:1px solid #888;color:#000}
#bPrint .tol{background:none!important;border:1px solid #999!important}#bPrint .tol>b{color:#000}
.plan input[type=date]{font:inherit;padding:6px 10px;border:1px solid var(--line);border-radius:8px;background:var(--input);color:var(--ink)}.plan .big{font-family:Outfit,sans-serif;font-size:2rem;color:var(--moss)}
table.list td .bar{height:8px;background:var(--sand-dark);border-radius:999px;overflow:hidden;display:flex;width:140px}table.list td .bar .ok{background:var(--ok)}table.list td .bar .wk{background:var(--warn)}
@media(max-width:720px){header.top{position:static}nav.main a{padding:6px 8px;font-size:.88rem}.filterbar,.tools{top:0}.hero h1{font-size:1.8rem}.hero{padding:34px 0 28px}.sub-item .t{flex-basis:100%}}
/* write-first mode, exemplars, drills */
.modew{font-size:.85rem;color:var(--stone);display:inline-flex;align-items:center;gap:5px;cursor:pointer;border:1px solid var(--line);border-radius:999px;padding:2px 10px;background:var(--sand)}
body.wmode .q:not(.revealed) details.ms{display:none}
.wa{display:block;width:100%;min-height:70px;font:inherit;font-size:.95rem;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--input);color:var(--ink);margin:6px 0 2px;resize:vertical}
.wctl{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:10px 0 4px}.wctl .hint{font-size:.82rem;color:var(--stone)}
.sm{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin:8px 0;padding:8px 12px;border:1px dashed var(--ms-line);border-radius:8px;font-size:.88rem}.sm input{width:60px;font:inherit;padding:3px 6px;border:1px solid var(--line);border-radius:6px;background:var(--input);color:var(--ink)}
.am{margin:10px 0 4px}.amctl{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center}.amhint{font-size:.82rem;color:var(--stone)}.amhint a{color:var(--moss)}
.amres{margin-top:10px;border:1px solid var(--ms-line);border-left:5px solid var(--ok);border-radius:10px;background:var(--card);padding:10px 14px;font-size:.93rem}.amres.mid{border-left-color:var(--warn)}.amres.low{border-left-color:var(--bad)}
.amtot{font-size:1.05rem;margin-bottom:6px}.amtot span{font-size:.85rem;color:var(--stone)}.ampart{border-top:1px dashed var(--ms-line);padding:7px 0}.amph{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.amm{font-weight:700;color:var(--moss)}.amlvl{font-size:.78rem;font-weight:700;background:var(--leaf-light);color:var(--moss);border:1px solid var(--leaf);border-radius:999px;padding:1px 9px}
.amres ul{margin:3px 0 4px 18px;padding:0}.amc>b{color:var(--ok);font-size:.85rem}.amx>b{color:var(--bad);font-size:.85rem}.amf,.amo{margin:5px 0}.amn{margin-top:6px}.amnote{font-size:.8rem;color:var(--stone);margin:8px 0 0}
.amerr{color:var(--bad);font-weight:600;margin:8px 0}.amwait{color:var(--stone);margin:8px 0;display:flex;align-items:center;gap:8px}.amspin{width:14px;height:14px;border:2px solid var(--ms-line);border-top-color:var(--moss);border-radius:50%;animation:amspin .8s linear infinite}@keyframes amspin{to{transform:rotate(360deg)}}
dialog.amdlg{max-width:560px;border:1px solid var(--line);border-radius:14px;background:var(--card);color:var(--ink);padding:18px 22px}dialog.amdlg::backdrop{background:rgba(0,0,0,.4)}dialog.amdlg h3{margin:0 0 8px;color:var(--head)}dialog.amdlg p{font-size:.92rem}dialog.amdlg a{color:var(--moss)}
.amk{display:block;font-weight:700;font-size:.9rem}.amk input{display:block;width:100%;margin-top:4px;font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--input);color:var(--ink)}.amwarn{color:var(--earth)}.ambtns{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.sm .res{font-weight:700}.sm .res.ok{color:var(--ok)}.sm .res.wk{color:var(--warn)}
details.ex{margin:10px 0 4px;background:var(--card);border:1px solid var(--ms-line);border-radius:8px;padding:8px 12px}details.ex summary{cursor:pointer;font-weight:700;color:var(--earth)}
.exwrap{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:8px}@media(max-width:860px){.exwrap{grid-template-columns:1fr}}
.exa{border-radius:8px;padding:10px 14px;font-size:.93rem;line-height:1.5}.exa p{margin:0 0 8px}.exa.top{background:var(--leaf-light);border-left:4px solid var(--ok)}.exa.low{background:var(--note-bg);border-left:4px solid var(--warn)}
.exh{font-weight:700;font-size:.85rem;margin-bottom:6px;color:var(--head)}.exn{margin-top:10px;font-size:.9rem}.exn ul{margin:4px 0 0 18px}
.drill{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px 26px;margin:14px 0;min-height:160px}
.drill .term{font-family:Outfit,sans-serif;font-size:1.6rem;color:var(--head);margin:0 0 6px}.drill .def{font-size:1.05rem;margin:8px 0}.drill .src{font-size:.82rem;color:var(--stone)}
.drill .btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}.drill input.ans{font:inherit;padding:8px 10px;border:1px solid var(--line);border-radius:8px;background:var(--input);color:var(--ink);width:100%;max-width:520px}
.drill .fb{margin-top:8px;font-weight:700}.drill .fb.ok{color:var(--ok)}.drill .fb.bad{color:var(--bad)}
.drill .work{white-space:pre-line;background:var(--sand-dark);border-radius:8px;padding:10px 14px;font-size:.92rem;margin-top:8px}
.modecard{display:flex;gap:16px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px;margin-bottom:14px;box-shadow:var(--shadow);transition:transform .1s}.modecard:hover{transform:translateY(-1px)}.modecard .mi{font-size:1.6rem;flex:0 0 40px;text-align:center}.modecard h3{margin:0 0 4px;color:var(--head)}.modecard p{margin:0 0 8px;color:var(--stone)}
.due{font-size:.85rem;color:var(--stone)}
/* revision notes */
.notes{max-width:900px}.notes h2{font-size:1.4rem;color:var(--head);margin:34px 0 8px;padding-top:8px;border-top:1px solid var(--line);display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.notes h2 .pg{font-family:'Source Sans 3',sans-serif;font-size:.8rem;font-weight:600;color:var(--earth);background:var(--sand-dark);border-radius:999px;padding:2px 10px;white-space:nowrap}
.notes p{margin:8px 0}.notes ul,.notes ol{margin:6px 0 10px 22px;padding:0}.notes li{margin:4px 0}
.notes .summary{font-size:1.1rem;line-height:1.6;background:var(--leaf-light);border-left:4px solid var(--leaf);border-radius:0 12px 12px 0;padding:14px 18px;margin:18px 0}
table.nt{border-collapse:collapse;width:100%;margin:10px 0 14px;font-size:.93rem;background:var(--card)}table.nt th,table.nt td{border:1px solid var(--line);padding:6px 10px;text-align:left;vertical-align:top}table.nt th{background:var(--sand-dark);color:var(--head)}
figure.diag{margin:18px 0;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px 8px}figure.diag figcaption{font-family:Outfit,sans-serif;font-weight:700;color:var(--head);margin-bottom:6px}
figure.diag svg{max-width:100%;height:auto;display:block;margin:0 auto;background:#fff;border-radius:8px}figure.diag .dcap{font-size:.85rem;color:var(--stone);margin-top:6px}
[data-theme=dark] figure.diag svg{background:#f6f3ec}
.toc{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 18px;margin:14px 0 6px;font-size:.92rem}.toc b{color:var(--head)}.toc a{margin-right:14px;white-space:nowrap;line-height:1.9}
.nums{background:var(--note-bg);border:1px solid var(--note-line);border-radius:12px;padding:12px 18px;margin:16px 0}.nums h3,.examh h3{margin:0 0 6px;font-size:1.05rem;color:var(--head)}
.examh{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 18px;margin:16px 0}
.nlinks{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}
.notes-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}@media(max-width:860px){.notes-grid{grid-template-columns:1fr}}
.ncard{display:block;background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;text-decoration:none;color:inherit;transition:transform .1s,box-shadow .1s}.ncard:hover{transform:translateY(-1px);box-shadow:var(--shadow)}.ncard b{color:var(--head)}.ncard span{display:block;font-size:.85rem;color:var(--stone)}
/* print */
@media print{header.top,footer,.tools,.filterbar,.st,.pill,.aw,.hero .crumbs,.prog,.noprint{display:none!important}
body{background:#fff;color:#000;font-size:12pt}.hero{background:#fff!important;color:#000;padding:10px 0}.hero p,.hero h1{color:#000}.hero:after{display:none}
.q{break-inside:avoid;box-shadow:none;border:1px solid #999;page-break-inside:avoid}.mspart{break-inside:avoid;border:1px solid #bbb}button.mk{background:#fff!important;color:#000!important;border:1px solid #000!important}.tol{background:#f6f6f6!important;border:1px solid #bbb!important}.mshelp{display:none}details.ms{display:none}body.print-ms details.ms{display:block;background:#f3f3f3}body.print-ms details.ms summary{display:none}
svg.chart{max-width:420px}a{color:#000;text-decoration:none}}
/* subject-worlds start */
/* Subject worlds: EnvironmentalScience (Young Serif / Mulish, leaves motif) */
:root{--tile:#3f8f5a;--display:'Young Serif',Georgia,serif;--body:'Mulish',system-ui,-apple-system,'Segoe UI',sans-serif;--r:18px;
  --paper:color-mix(in oklab,#3f8f5a 5%,#faf9f6);--card:#fff;--ink:color-mix(in oklab,#3f8f5a 18%,#14161c);--line:color-mix(in oklab,#3f8f5a 16%,#e4e2dc);--soft:color-mix(in oklab,#3f8f5a 8%,#f4f2ee);
  --accent:color-mix(in oklab,#3f8f5a 88%,#000);--accent-2:color-mix(in oklab,#3f8f5a 70%,#000);--accent-soft:color-mix(in oklab,#3f8f5a 10%,#fff);--ms:color-mix(in oklab,#3f8f5a 7%,#fff);--ms-line:color-mix(in oklab,#3f8f5a 22%,#fff);
  --hero-bg:color-mix(in oklab,#3f8f5a 26%,#06070b);--navy:var(--hero-bg)}
[data-theme=dark]{--paper:color-mix(in oklab,#3f8f5a 7%,#0b0d12);--card:color-mix(in oklab,#3f8f5a 9%,#13161d);--ink:#e8eaf0;--line:color-mix(in oklab,#3f8f5a 22%,#232835);--soft:color-mix(in oklab,#3f8f5a 10%,#181b24);--input:color-mix(in oklab,#3f8f5a 6%,#0f1118);
  --accent:color-mix(in oklab,#3f8f5a 55%,#fff);--accent-2:color-mix(in oklab,#3f8f5a 40%,#fff);--accent-soft:color-mix(in oklab,#3f8f5a 18%,#121418);--ms:color-mix(in oklab,#3f8f5a 14%,#121418);--ms-line:color-mix(in oklab,#3f8f5a 30%,#232835)}
body{font-family:var(--body);font-size:16px;background:var(--paper)}
h1,h2,h3,.brand,.num{font-family:var(--display);font-weight:400;letter-spacing:-.01em}
header.top{background:var(--hero-bg);border-bottom:3px solid #3f8f5a}
header.top .wrap{padding-top:8px;padding-bottom:8px}
.brand{position:relative;gap:12px}
.brand svg{display:block;box-sizing:border-box;width:38px;height:38px;padding:8px;border-radius:10px;color:#fff;flex:none;background:#3f8f5a;box-shadow:0 6px 16px -8px #3f8f5a;transition:transform .22s}
.brand:hover svg{transform:rotate(-6deg) scale(1.06)}
nav.main a{color:color-mix(in oklab,#fff 80%,#3f8f5a);border-radius:10px;transition:background-color .15s,color .15s}
nav.main a:hover{background:rgba(255,255,255,.09);color:#fff}
nav.main a.on{background:#3f8f5a;color:#fff;box-shadow:none}
.tbtn{border-radius:10px}
.hero{background:var(--hero-bg);color:#fff;border-bottom:0}
.hero:before{content:"";position:absolute;inset:0;pointer-events:none;background:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%221.3%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22 width=%22120%22 height=%22120%22%3E%3Cpath d=%22M20 60C20 40 35 28 55 26 55 46 42 60 20 60zM20 60l24-22%22/%3E%3Cpath d=%22M80 110c0-18 12-30 30-32 0 18-12 30-30 32zM80 110l22-22%22/%3E%3Cpath d=%22M78 30c10-12 22-14 32-10-4 12-16 18-32 10zM78 30l22-8%22/%3E%3C/svg%3E");opacity:0.4;-webkit-mask:linear-gradient(100deg,transparent 18%,#000 72%);mask:linear-gradient(100deg,transparent 18%,#000 72%)}
.hero:after{content:"";position:absolute;right:4%;left:auto;top:50%;width:220px;height:220px;transform:translateY(-50%) rotate(-8deg);background:url("data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 24 24%22 fill=%22none%22 stroke=%22%233f8f5a%22 stroke-width=%22.9%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M6 18C4 10 9 4 20 3.5 20.5 15 14 20 6 18z%22/%3E%3Cpath d=%22M3.5 21C7 15.5 11 11.5 15.5 8.5%22/%3E%3C/svg%3E") center/contain no-repeat;opacity:1}
.hero.small:after{width:150px;height:150px;opacity:.9}
.hero .wrap{position:relative;z-index:1}
.hero .wrap>h1,.hero .wrap>p,.hero .crumbs{max-width:min(760px,calc(100% - 240px))}
.hero h1{font-size:clamp(1.9rem,4.6vw,3rem);line-height:1.06}.hero.small h1{font-size:clamp(1.5rem,3.6vw,2.1rem)}
.hero p{color:color-mix(in oklab,#fff 82%,#3f8f5a)}.crumbs{color:color-mix(in oklab,#fff 65%,#3f8f5a)}.crumbs a{color:#fff}
.pill{border-radius:10px;border-color:color-mix(in oklab,#3f8f5a 60%,transparent);background:color-mix(in oklab,#3f8f5a 24%,transparent);color:#fff}
h2.sec:before{content:"";width:10px;height:10px;border-radius:5px;background:#3f8f5a;flex:none}
.card,a.trow,.q,.filters,table.list,.essay{border-radius:18px}
a.trow{transition:transform .2s cubic-bezier(.2,.8,.2,1),box-shadow .2s,border-color .2s}
a.trow:hover,a.trow:focus-visible{transform:translateY(-2px);border-color:color-mix(in oklab,var(--mc,#3f8f5a) 60%,var(--line));box-shadow:0 12px 28px -16px color-mix(in oklab,var(--mc,#3f8f5a) 80%,transparent)}
.modhead .tag{border-radius:10px;background:var(--mc);color:#fff}
.btn{border-radius:10px;transition:transform .15s,background-color .15s}.btn:hover{transform:translateY(-1px)}
[data-theme=dark] .btn:not(.ghost){color:#0b0d14!important}
a:focus-visible,button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
@media (max-width:760px){.hero:after{width:120px;height:120px;right:-10px;opacity:.35}.hero .wrap>h1,.hero .wrap>p,.hero .crumbs{max-width:none}.hero:before{opacity:0.24}}
@media (prefers-reduced-motion:reduce){a.trow,.btn,.brand svg{transition:none}a.trow:hover,.btn:hover,.brand:hover svg{transform:none}}
.hero{background:radial-gradient(60rem 30rem at 10% 0%,color-mix(in oklab,#3f8f5a 40%,#06070b),transparent 60%),var(--hero-bg)}
header.top nav a{color:color-mix(in oklab,#fff 82%,#3f8f5a)}header.top nav a:hover,header.top nav a.on{border-color:#3f8f5a;color:#fff}.hero.p1,.hero.p2{background:var(--hero-bg)}.brand{color:#fff}.brand .sig{display:none}main h2,main h3,.q .qh .num{color:inherit}
/* subject-worlds end */
"""

ICONS = {
    "physical": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M7 18a4 4 0 0 1-.8-7.9A6 6 0 0 1 17.7 8.6 4 4 0 0 1 17 18H7z"/><path d="M8 21h8"/></svg>',
    "energy": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/></svg>',
    "pollution": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6"/><path d="M10 3v6L4.5 18a2 2 0 0 0 1.7 3h11.6a2 2 0 0 0 1.7-3L14 9V3"/><path d="M7 15h10"/></svg>',
    "research": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m21 21-5.5-5.5"/><path d="M8 10.5h5M10.5 8v5"/></svg>',
    "living": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 4c-8 0-14 4-14 12 0 1.5.3 3 1 4 2-6 6-9 11-11-4 3-7 6-8 12 8 0 12-6 10-17z"/></svg>',
    "bioresources": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22V9"/><path d="M12 9c-3 0-5-2-5-5 3 0 5 2 5 5zM12 9c3 0 5-2 5-5-3 0-5 2-5 5zM12 15c-3 0-5-2-5-5 3 0 5 2 5 5zM12 15c3 0 5-2 5-5-3 0-5 2-5 5z"/></svg>',
    "sustainability": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 0 1-15.5 6.2"/><path d="M3 12a9 9 0 0 1 15.5-6.2"/><path d="m18.5 2.8.2 4-4-.2"/><path d="m5.5 21.2-.2-4 4 .2"/></svg>',
}
LEAF = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 18C4 10 9 4 20 3.5 20.5 15 14 20 6 18z"/><path d="M3.5 21C7 15.5 11 11.5 15.5 8.5"/></svg>'  # subject icon, shared with the Stanley Studying Section hub
FAVICON = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%227%22 fill=%22%233f8f5a%22/%3E%3Cg transform=%22translate(4 4)%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%222.1%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M6 18C4 10 9 4 20 3.5 20.5 15 14 20 6 18z%22/%3E%3Cpath d=%22M3.5 21C7 15.5 11 11.5 15.5 8.5%22/%3E%3C/g%3E%3C/svg%3E">'

# Shared JavaScript: theme, progress tracking, filtering, print helpers.  Runs on every page.
JS = r"""
(function(){
const LS=k=>{try{return JSON.parse(localStorage.getItem(k)||'null')}catch(e){return null}};
const SV=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
window.ES={LS,SV};
/* ---- theme ---- */
const root=document.documentElement;
function applyTheme(t){if(t==='dark')root.dataset.theme='dark';else delete root.dataset.theme;}
applyTheme(LS('envsci.theme')||'light');
const tb=document.getElementById('themeBtn');if(tb)tb.onclick=()=>{const t=root.dataset.theme==='dark'?'light':'dark';SV('envsci.theme',t);applyTheme(t);};
/* ---- progress ---- */
let prog=LS('envsci.progress')||{};
window.ES.prog=()=>prog;
function paint(){
  document.querySelectorAll('.q[data-qid],.q[data-rid]').forEach(el=>{const s=prog[el.dataset.qid||el.dataset.rid]||0;el.dataset.status=s;el.querySelectorAll('.st button[data-s]').forEach(b=>b.classList.toggle('on',+b.dataset.s===s&&s>0));});
  document.querySelectorAll('[data-qids]').forEach(el=>{const ids=el.dataset.qids.split(',').filter(Boolean);const n=ids.length;if(!n)return;
    const ok=ids.filter(i=>prog[i]===2).length,wk=ids.filter(i=>prog[i]===1).length;
    const o=el.querySelector('.bar .ok'),w=el.querySelector('.bar .wk'),p=el.querySelector('.pl');
    if(o)o.style.width=(100*ok/n)+'%';if(w)w.style.width=(100*wk/n)+'%';if(p)p.textContent=ok+'/'+n+' secure'+(wk?' \u00b7 '+wk+' to revisit':'');});
  const ov=document.getElementById('overall');if(ov){const all=(ov.dataset.qids||'').split(',').filter(Boolean);const ok=all.filter(i=>prog[i]===2).length,wk=all.filter(i=>prog[i]===1).length;ov.querySelector('.stat').textContent=Math.round(100*ok/all.length)+'%';ov.querySelector('.detail').textContent=ok+' secure, '+wk+' to revisit, '+(all.length-ok-wk)+' not attempted of '+all.length+' questions.';}
}
window.ES.paint=paint;
/* ---- tabs (subtopic pages): open the tab holding the linked question ---- */
document.querySelectorAll('.tabs').forEach(t=>{const bs=[...t.querySelectorAll('button')];const show=b=>{bs.forEach(x=>x.classList.toggle('on',x===b));document.querySelectorAll('.panel').forEach(p=>p.classList.toggle('on',p.id===b.dataset.p));if(window.ES.onFilter)window.ES.onFilter();};
  bs.forEach(b=>b.onclick=()=>show(b));let tgt=null;try{tgt=location.hash&&document.querySelector(location.hash);}catch(e){}
  const pn=tgt&&tgt.closest('.panel');if(pn){const b=bs.find(x=>x.dataset.p===pn.id);if(b){show(b);setTimeout(()=>tgt.scrollIntoView(),0);}}});
document.addEventListener('click',e=>{const b=e.target.closest('.st button[data-s]');if(!b)return;const q=b.closest('.q');const s=+b.dataset.s;
  if(q.dataset.rid){const r=q.dataset.rid;if(s===(prog[r]||0))delete prog[r];else prog[r]=s;SV('envsci.progress',prog);paint();return;}const cur=prog[q.dataset.qid]||0;if(s===cur||s===0)delete prog[q.dataset.qid];else prog[q.dataset.qid]=s;SV('envsci.progress',prog);window.ES.schedule(q.dataset.qid,prog[q.dataset.qid]||0);paint();if(window.ES.onFilter)window.ES.onFilter();});
document.addEventListener('click',e=>{const b=e.target.closest('.showms');if(!b)return;const box=b.closest('.q').querySelector('.msimg');if(!box)return;
  const im=box.querySelector('img[data-src]');if(im){im.src=im.dataset.src;im.removeAttribute('data-src');}
  box.hidden=!box.hidden;b.textContent=box.hidden?'Mark scheme':'Hide mark scheme';b.classList.toggle('on',!box.hidden);});
const rs=document.getElementById('resetProg');if(rs)rs.onclick=()=>{if(confirm('Clear all saved progress on this browser?')){prog={};SV('envsci.progress',prog);paint();}};
paint();
/* ---- spaced repetition: secure questions come back after 1, 3, 7, 14, 30 days ---- */
const IVL=[1,3,7,14,30];let srs=LS('envsci.srs')||{};
window.ES.srs=()=>srs;window.ES.isDue=id=>{const r=srs[id];return !r||!r.due||r.due<=Date.now();};
window.ES.schedule=(id,s)=>{if(s===2){const prev=srs[id]&&srs[id].ivl||0;const i=IVL[Math.min(IVL.indexOf(prev)+1,IVL.length-1)]||1;srs[id]={ivl:i,due:Date.now()+i*86400000};}else delete srs[id];SV('envsci.srs',srs);};
/* ---- write-first mode (opt-in): answer boxes first, mark scheme after reveal ---- */
let mode=LS('envsci.mode')||'read';
function applyMode(){document.body.classList.toggle('wmode',mode==='write');document.querySelectorAll('input.modeW').forEach(c=>c.checked=mode==='write');
  document.querySelectorAll('.q[data-qid]').forEach(setupW);}
/* answer boxes also appear when auto-mark mode (automark.js) is on; the reveal gate is write-first only */
function setupW(q){const w=mode==='write',am=LS('envsci.automark')===true;
  if(!w){q.classList.remove('revealed');q.querySelectorAll('.wctl').forEach(e=>e.remove());}
  if(!w&&!am){q.querySelectorAll('.wbox').forEach(e=>e.remove());return;}
  if(q.querySelector('.wbox,.bans')){if(w&&!q.classList.contains('revealed')&&!q.querySelector('.wctl')&&q.querySelector('.wbox'))addCtl(q);return;}
  const id=q.dataset.qid;const ans=LS('envsci.answers')||{};
  q.querySelectorAll('.part').forEach((part,i)=>{const w=document.createElement('div');w.className='wbox';const ta=document.createElement('textarea');ta.className='wa';ta.placeholder=mode==='write'?'Write your answer here before revealing the mark scheme...':'Write your answer here...';ta.value=ans[id+'.'+(i+1)]||'';
    ta.addEventListener('input',()=>{const a=LS('envsci.answers')||{};a[id+'.'+(i+1)]=ta.value;SV('envsci.answers',a);});w.appendChild(ta);part.after(w);});
  if(w)addCtl(q);}
function addCtl(q){
  const ctl=document.createElement('div');ctl.className='wbox wctl';ctl.innerHTML='<button type="button" class="btn reveal">Reveal mark scheme &amp; self-mark</button><span class="hint">Your answers are saved in this browser.</span>';
  const ms=q.querySelector('details.ms');if(ms)ms.before(ctl);
  ctl.querySelector('.reveal').onclick=()=>{q.classList.add('revealed');if(ms)ms.open=true;ctl.remove();buildSelfMark(q);};}
function buildSelfMark(q){if(q.querySelector('.sm'))return;const pm=(q.dataset.pm||'').split(',').map(Number);const max=pm.reduce((a,b)=>a+b,0);
  const sm=document.createElement('div');sm.className='sm wbox';sm.innerHTML='<b>Self-mark:</b> '+pm.map((m,i)=>'<label>Part '+(i+1)+' <input type="number" min="0" max="'+m+'" data-i="'+i+'"> / '+m+'</label>').join('')+'<button type="button" class="chip save">Save &amp; set status</button><span class="res"></span>';
  const ms=q.querySelector('details.ms');ms.appendChild(sm);
  sm.querySelector('.save').onclick=()=>{let t=0;sm.querySelectorAll('input').forEach(i=>t+=Math.min(+i.max,+i.value||0));const pc=t/max;const s=pc>=0.7?2:1;
    const id=q.dataset.qid;if(s===2)prog[id]=2;else prog[id]=1;SV('envsci.progress',prog);window.ES.schedule(id,s);paint();
    const r=sm.querySelector('.res');r.textContent=t+'/'+max+' ('+Math.round(pc*100)+'%) - marked '+(s===2?'secure':'needs work');r.className='res '+(s===2?'ok':'wk');if(window.ES.onFilter)window.ES.onFilter();};}
window.ES.applyMode=applyMode;
document.addEventListener('change',e=>{if(!e.target.matches('input.modeW'))return;mode=e.target.checked?'write':'read';SV('envsci.mode',mode);applyMode();});
applyMode();
/* ---- filter bar ---- */
const fb=document.querySelector('.filterbar');
if(fb){
  const qs=[...document.querySelectorAll('.q[data-qid]')];
  const txt=fb.querySelector('input[type=search]');const cnt=fb.querySelector('.cnt');
  function run(){const words=(txt.value||'').toLowerCase().split(/\s+/).filter(Boolean);
    const marks=[...fb.querySelectorAll('.chip.mk.on')].map(c=>c.dataset.v);const flags=[...fb.querySelectorAll('.chip.fl.on')].map(c=>c.dataset.v);
    const st=fb.querySelector('select.status').value;let shown=0;
    qs.forEach(el=>{let ok=true;const t=el.textContent.toLowerCase();
      if(words.length&&!words.every(w=>t.includes(w)))ok=false;
      if(marks.length&&!marks.includes(el.dataset.marks))ok=false;
      if(flags.length&&!flags.every(f=>(' '+el.dataset.flags+' ').includes(' '+f+' ')))ok=false;
      const s=prog[el.dataset.qid]||0;if(st==='todo'&&s!==0)ok=false;if(st==='work'&&s!==1)ok=false;if(st==='secure'&&s!==2)ok=false;if(st==='notsecure'&&s===2)ok=false;
      el.classList.toggle('hide',!ok);if(ok)shown++;});
    cnt.textContent='Showing '+shown+' of '+qs.length;
    document.querySelectorAll('h2.sec.set').forEach(h=>{let n=h.nextElementSibling,any=false;while(n&&!n.classList.contains('set')){if(n.classList.contains('q')&&!n.classList.contains('hide'))any=true;n=n.nextElementSibling;}h.style.display=any?'':'none';});}
  window.ES.onFilter=run;
  txt.addEventListener('input',run);fb.querySelectorAll('.chip').forEach(c=>c.onclick=()=>{c.classList.toggle('on');run();});fb.querySelector('select.status').onchange=run;
  const clr=fb.querySelector('.clear');if(clr)clr.onclick=()=>{txt.value='';fb.querySelectorAll('.chip').forEach(c=>c.classList.remove('on'));fb.querySelector('select.status').value='all';run();};
  run();}
/* ---- sticky offset = real header height (nav can wrap) ---- */
const hd=document.querySelector('header.top');const setH=()=>root.style.setProperty('--hdr',(getComputedStyle(hd).position==='sticky'?hd.offsetHeight:0)+'px');setH();window.addEventListener('resize',setH);
/* ---- copy link, back to top ---- */
document.addEventListener('click',e=>{const b=e.target.closest('[data-copy]');if(!b)return;const q=b.closest('.q');const url=location.href.split('#')[0]+'#'+q.id;
  (navigator.clipboard?navigator.clipboard.writeText(url):Promise.reject()).then(()=>{b.textContent='\u2713';setTimeout(()=>b.innerHTML='&#128279;',1200);}).catch(()=>prompt('Copy this link:',url));});
const tt=document.createElement('button');tt.id='totop';tt.title='Back to top';tt.innerHTML='&uarr;';tt.className='noprint';document.body.appendChild(tt);tt.onclick=()=>window.scrollTo({top:0,behavior:'smooth'});
window.addEventListener('scroll',()=>tt.classList.toggle('show',window.scrollY>600),{passive:true});
/* ---- print & reveal ---- */
document.querySelectorAll('[data-print]').forEach(b=>b.onclick=()=>{const ms=b.dataset.print==='ms';document.body.classList.toggle('print-ms',ms);document.querySelectorAll('details.ms').forEach(d=>d.open=ms);window.print();});
/* ---- tick off the marking points you made ---- */
document.addEventListener('click',e=>{const b=e.target.closest('button.mk');if(!b)return;
  const on=b.classList.toggle('on');b.setAttribute('aria-pressed',on?'true':'false');
  const mp=b.closest('.mspart');const all=[...mp.querySelectorAll('button.mk')];const hit=all.filter(x=>x.classList.contains('on'));
  const c=mp.querySelector('.tcount');
  if(c){c.textContent=hit.length?hit.length+' of '+all.length+' points ticked':'';c.classList.toggle('full',hit.length===all.length);}
  const aw=mp.querySelector('input.aw-in');
  if(aw&&all.every(x=>x.dataset.mk)){const t=hit.reduce((n,x)=>n+(+x.dataset.mk||0),0);
    aw.value=Math.min(+aw.max,t);aw.dispatchEvent(new Event('input',{bubbles:true}));}});
document.querySelectorAll('[data-reveal]').forEach(b=>b.onclick=()=>{const open=b.dataset.reveal==='1';document.querySelectorAll('details.ms').forEach(d=>d.open=open);b.dataset.reveal=open?'0':'1';b.textContent=open?'Hide all mark schemes':'Show all mark schemes';});
})();
"""

# Mock-paper page: exam timer + self-marking score (state saved per paper in localStorage)
PAPER_JS = r"""
(function(){
const file=document.body.dataset.paper,LS=window.ES.LS,SV=window.ES.SV;const TOTAL=%d;
let sc=LS('envsci.scores')||{};let mine=sc[file]||{parts:{},essay:{}};
const inputs=[...document.querySelectorAll('input.aw-in')];
function total(){let t=0;inputs.forEach(i=>{if(i.dataset.kind==='part')t+=+i.value||0;});const ev=Object.values(mine.essay).map(Number);if(ev.length)t+=Math.max(...ev,0);return t;}
function paintScore(){const t=total();const max=+document.body.dataset.max;document.getElementById('scoreN').textContent=t;document.getElementById('scorePct').textContent=Math.round(100*t/max)+'%%';}
inputs.forEach(i=>{const key=i.dataset.key;const stored=i.dataset.kind==='part'?mine.parts[key]:mine.essay[key];if(stored!==undefined)i.value=stored;
  i.addEventListener('input',()=>{let v=Math.max(0,Math.min(+i.max,+i.value||0));if(i.value!=='')i.value=v;if(i.dataset.kind==='part')mine.parts[key]=v;else mine.essay[key]=v;mine.total=total();mine.max=+document.body.dataset.max;mine.when=Date.now();sc[file]=mine;SV('envsci.scores',sc);paintScore();});});
paintScore();
document.getElementById('clearScore').onclick=()=>{if(!confirm('Clear the marks you entered for this paper?'))return;inputs.forEach(i=>i.value='');mine={parts:{},essay:{}};delete sc[file];SV('envsci.scores',sc);paintScore();};
/* timer */
let tm=(LS('envsci.timers')||{})[file]||{left:TOTAL,running:false,at:0};
const disp=document.getElementById('clock'),btn=document.getElementById('startBtn');
function left(){return tm.running?Math.max(0,tm.left-Math.floor((Date.now()-tm.at)/1000)):tm.left;}
function save(){const all=LS('envsci.timers')||{};all[file]=tm;SV('envsci.timers',all);}
function fmt(s){const h=Math.floor(s/3600),m=Math.floor(s%%3600/60),x=s%%60;return h+':'+String(m).padStart(2,'0')+':'+String(x).padStart(2,'0');}
function tick(){const l=left();disp.textContent=fmt(l);disp.classList.toggle('low',l<15*60);btn.textContent=tm.running?'Pause':(l===TOTAL?'Start exam':'Resume');if(tm.running&&l===0){tm.running=false;tm.left=0;save();alert('Time is up - pens down!');}}
btn.onclick=()=>{if(tm.running){tm.left=left();tm.running=false;}else{if(tm.left===0)return;tm.running=true;tm.at=Date.now();}save();tick();};
document.getElementById('resetBtn').onclick=()=>{tm={left:TOTAL,running:false,at:0};save();tick();};
tick();setInterval(tick,1000);
})();
"""

# papers.html: fill the "your score" column from localStorage
PAPERS_JS = r"""
(function(){const sc=window.ES.LS('envsci.scores')||{};document.querySelectorAll('td.yours').forEach(td=>{const s=sc[td.dataset.file];if(s&&s.total!==undefined){const p=Math.round(100*s.total/s.max);td.innerHTML='<b>'+s.total+'</b>/'+s.max+' <span style="color:var(--stone)">('+p+'%)</span>';}else td.innerHTML='<span style="color:var(--stone)">&ndash;</span>';});})();
"""


def page(title, body, root="", active="", extra_js="", body_attrs=""):
    nav = "".join(f'<a href="{root}{h}" class="{"on" if active == h else ""}">{t}</a>' for h, t in
                  [("index.html", "Topics"), ("notes.html", "Notes"), ("official.html", "Past papers"), ("papers.html", "Mock papers"),
                   ("builder.html", "Build a paper"), ("practice.html", "Practice"), ("planner.html", "Planner"), ("search.html", "Search")])
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">{FAVICON}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · AQA A Level Environmental Science</title><style>{CSS}</style>
<script>try{{if(localStorage.getItem('envsci.theme')==='"dark"')document.documentElement.dataset.theme='dark';}}catch(e){{}}</script><script src="/StanleyStudyingSection/account.js" defer></script></head><body {body_attrs}>
<header class="top"><div class="wrap"><a class="brand" href="{root}index.html">{LEAF}<span>Environmental Science · 7447</span></a>
<nav class="main">{nav}<button class="tbtn" id="themeBtn" type="button" title="Light / dark">&#9680;</button></nav></div></header>
{body}
<footer><div class="wrap">Revision site for AQA A Level Environmental Science (7447). Practice questions, mock papers and mark schemes on this site are original,
written to the AQA specification; every question cites the printed page numbers of {html.escape(BOOK)}. Real past papers and mark schemes are &copy; AQA and are linked
for private revision. Progress, scores and timers are saved only in this browser.
<div style="margin-top:8px"><a href="{root}index.html">Topics</a> &middot; <a href="{root}notes.html">Notes</a> &middot; <a href="{root}official.html">Past papers</a> &middot;
<a href="{root}pastq.html">Real questions by topic</a> &middot; <a href="{root}papers.html">Mock papers</a> &middot; <a href="{root}builder.html">Build a paper</a> &middot;
<a href="{root}essays.html">Essay bank</a> &middot; <a href="{root}practice.html">Practice modes</a> &middot; <a href="{root}planner.html">Planner</a> &middot; <a href="{root}search.html">Search</a></div>
<div style="margin-top:8px">Created by Haden Stanley</div></div></footer>
<script>{JS}</script>{extra_js}<script src="{root}automark.js" defer></script></body></html>"""


def hero(title, sub, crumbs=None, cls="", pills=None, extra=""):
    """Chemistry-site hero: the big one on the home page only (cls="big"), a small one everywhere else."""
    c = ""
    if crumbs:
        c = '<div class="crumbs">' + " / ".join(f'<a href="{h}">{html.escape(t)}</a>' for h, t in crumbs if h) + "</div>"
    p = "".join(f'<span class="pill">{x}</span>' for x in (pills or []))
    size = "" if "big" in cls else "small"
    return f'<section class="hero {size}"><div class="wrap">{c}<h1>{title}</h1><p>{sub}</p>{p}{extra}</div></section>'


def progress_bar(ids):
    return f'<div class="prog" data-qids="{",".join(ids)}"><div class="bar"><div class="ok"></div><div class="wk"></div></div><span class="pl"></span></div>'


def fmt(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"&amp;(#?\w+);", r"&\1;", s)
    for tag in ("b", "i", "sub", "sup", "u"):
        s = s.replace(f"&lt;{tag}&gt;", f"<{tag}>").replace(f"&lt;/{tag}&gt;", f"</{tag}>")
    s = s.replace("&lt;br/&gt;", "<br>")
    s = re.sub(r"_(\d+)", r"<sub>\1</sub>", s)
    s = re.sub(r"\^(-?\d+)", r"<sup>\1</sup>", s)
    return s


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", html.unescape(fmt(s)))


# ---------- charts as inline SVG ----------
GRID_MINOR, GRID_MAJOR, AXIS = "#d6e0d7", "#a7b9aa", "#38463c"


def _wrap(label, width_px, size=11.0):
    """Split a long category label over two lines so neighbouring labels stop colliding."""
    fit = max(6, int(width_px / (size * 0.52)))
    if len(label) <= fit:
        return [label]
    words, lines, cur = label.split(" "), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > fit:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    if cur:
        lines.append(cur)
    if len(lines) > 2:                       # never more than two lines; squeeze the rest in
        lines = [lines[0], " ".join(lines[1:])]
    return lines


def _ticklabel(v, step):
    """Axis numbers printed to the precision of the step, with no 1e-16 arithmetic artefacts."""
    dec = max(0, -int(math.floor(math.log10(step))) + (1 if step < 1 else 0)) if step > 0 else 0
    v = round(v, dec + 2)
    if abs(v) < step * 1e-6:
        v = 0.0
    txt = f"{v:.{min(dec, 6)}f}"
    return txt.rstrip("0").rstrip(".") if "." in txt else txt


def svg_chart(ch: Chart, caption):
    """A chart drawn on graph paper: gridlines on round numbers, with finer squares between
    them, so a value can be read off the grid instead of guessed."""
    W, H = 600, 348
    ml, mr, mt, mb = 66, 18, 18, 58
    pw, ph = W - ml - mr, H - mt - mb
    labels = list(ch.series.keys())
    cols = ["#22302a", "#2f5f73", "#8b5e3c", "#7fb069"]
    out = [f'<div class="cap">{html.escape(caption)}</div>',
           f'<svg class="chart" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="Arial" font-size="11">',
           f'<rect x="{ml}" y="{mt}" width="{pw}" height="{ph}" fill="#fff"/>']
    grid, axes = [], []

    def rule(x1, y1, x2, y2, major):
        grid.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" '
                    f'stroke="{GRID_MAJOR if major else GRID_MINOR}" stroke-width="{1 if major else 0.6}"/>')

    if ch.kind == "bar":
        cats = ch.categories or [str(x) for x, _ in ch.series[labels[0]]]
        vals = [v for k in labels for _, v in ch.series[k]]
        lo = ch.y_min if ch.y_min is not None else min(0, min(vals))
        hi = ch.y_max if ch.y_max is not None else max(vals)
        ymin, ymax, ystep, ny = _nice_axis(lo, hi)
        my = _minor_count(ystep, ph, ny)
        ng, ns = len(cats), len(labels)
        gw = pw / ng
        bw = gw * 0.72 / ns

        def ypix(v):
            return mt + ph - (v - ymin) / (ymax - ymin) * ph

        cell = ph / (ny * my)                 # square paper: the verticals match the horizontals
        for i in range(ny * my + 1):
            y = mt + ph - ph * i / (ny * my)
            rule(ml, y, ml + pw, y, i % my == 0)
        x = ml + cell
        while x < ml + pw - 0.5:
            rule(x, mt, x, mt + ph, False)
            x += cell
        for gi in range(1, ng):
            rule(ml + gi * gw, mt, ml + gi * gw, mt + ph, True)
        out += grid
        for gi, cat in enumerate(cats):
            for si, k in enumerate(labels):
                v = ch.series[k][gi][1]
                x = ml + gi * gw + gw * 0.14 + si * bw
                out.append(f'<rect x="{x:.1f}" y="{ypix(v):.1f}" width="{bw:.1f}" height="{abs(ypix(ymin)-ypix(v)):.1f}" '
                           f'fill="{cols[(si+1)%4] if ns>1 else "#3f6b4a"}" stroke="{AXIS}" stroke-width="0.6"/>')
            lines = _wrap(plain(cat), gw - 6)
            cx = ml + gi * gw + gw / 2
            tsp = "".join(f'<tspan x="{cx:.1f}" dy="{0 if i == 0 else 12}">{html.escape(t)}</tspan>' for i, t in enumerate(lines))
            out.append(f'<text y="{mt+ph+16}" text-anchor="middle" font-size="{10.5 if len(lines) < 2 else 9.8}">{tsp}</text>')
        for i in range(ny + 1):
            v = ymin + ystep * i
            y = ypix(v)
            axes.append(f'<line x1="{ml-5}" y1="{y:.1f}" x2="{ml}" y2="{y:.1f}" stroke="{AXIS}"/>'
                        f'<text x="{ml-9}" y="{y+4:.1f}" text-anchor="end">{_ticklabel(v, ystep)}</text>')
    else:
        xs = [x for k in labels for x, _ in ch.series[k]]
        ys = [y for k in labels for _, y in ch.series[k]]
        xmin, xmax, xstep, nx = _nice_axis(min(xs), max(xs))
        lo = ch.y_min if ch.y_min is not None else min(ys)
        hi = ch.y_max if ch.y_max is not None else max(ys)
        ymin, ymax, ystep, ny = _nice_axis(lo, hi)
        mx, my = _minor_count(xstep, pw, nx), _minor_count(ystep, ph, ny)

        def xpix(v):
            return ml + (v - xmin) / (xmax - xmin) * pw

        def ypix(v):
            return mt + ph - (v - ymin) / (ymax - ymin) * ph

        for i in range(ny * my + 1):
            y = mt + ph - ph * i / (ny * my)
            rule(ml, y, ml + pw, y, i % my == 0)
        for i in range(nx * mx + 1):
            x = ml + pw * i / (nx * mx)
            rule(x, mt, x, mt + ph, i % mx == 0)
        out += grid
        if ymin < 0 < ymax:                       # the zero line reads as an axis, not a gridline
            out.append(f'<line x1="{ml}" y1="{ypix(0):.2f}" x2="{ml+pw}" y2="{ypix(0):.2f}" stroke="{AXIS}" stroke-width="1.2"/>')
        for si, k in enumerate(labels):
            pts = " ".join(f"{xpix(x):.1f},{ypix(y):.1f}" for x, y in ch.series[k])
            out.append(f'<polyline points="{pts}" fill="none" stroke="{cols[si%4]}" stroke-width="2"/>')
            for x, y in ch.series[k]:
                out.append(f'<circle cx="{xpix(x):.1f}" cy="{ypix(y):.1f}" r="2.8" fill="{cols[si%4]}" stroke="#fff" stroke-width="0.8"/>')
        for i in range(nx + 1):
            v = xmin + xstep * i
            x = xpix(v)
            axes.append(f'<line x1="{x:.1f}" y1="{mt+ph}" x2="{x:.1f}" y2="{mt+ph+5}" stroke="{AXIS}"/>'
                        f'<text x="{x:.1f}" y="{mt+ph+17}" text-anchor="middle">{_ticklabel(v, xstep)}</text>')
        for i in range(ny + 1):
            v = ymin + ystep * i
            y = ypix(v)
            axes.append(f'<line x1="{ml-5}" y1="{y:.1f}" x2="{ml}" y2="{y:.1f}" stroke="{AXIS}"/>'
                        f'<text x="{ml-9}" y="{y+4:.1f}" text-anchor="end">{_ticklabel(v, ystep)}</text>')
    out += axes
    out.append(f'<rect x="{ml}" y="{mt}" width="{pw}" height="{ph}" fill="none" stroke="{AXIS}" stroke-width="1.3"/>')
    out.append(f'<text x="{ml+pw/2}" y="{H-8}" text-anchor="middle" font-weight="bold">{html.escape(plain(ch.x_label))}</text>')
    out.append(f'<text transform="translate(15,{mt+ph/2}) rotate(-90)" text-anchor="middle" font-weight="bold">{html.escape(plain(ch.y_label))}</text>')
    if len(labels) > 1:
        bx, by = ml + 12, mt + 10
        wide = 26 + 6 * max(len(plain(k)) for k in labels)
        out.append(f'<rect x="{bx-7}" y="{by-7}" width="{wide}" height="{8 + 15 * len(labels)}" '
                   f'fill="#ffffff" fill-opacity="0.9" stroke="{GRID_MAJOR}"/>')
        for si, k in enumerate(labels):
            out.append(f'<rect x="{bx}" y="{by+si*15}" width="10" height="10" fill="{cols[si%4] if ch.kind=="line" else cols[(si+1)%4]}"/>'
                       f'<text x="{bx+15}" y="{by+9+si*15}">{html.escape(plain(k))}</text>')
    out.append("</svg>")
    return "\n".join(out)


def html_table(t: QTable, caption):
    s = [f'<div class="cap">{html.escape(caption)}</div><table class="data"><tr>' + "".join(f"<th>{fmt(h)}</th>" for h in t.header) + "</tr>"]
    for r in t.rows:
        s.append("<tr>" + "".join(f"<td>{fmt(str(c))}</td>" for c in r) + "</tr>")
    s.append("</table>")
    return "".join(s)


def q_flags(q):
    """Question-type tags used by the filter bar and search."""
    f = []
    if any(p.calc for p in q.parts): f.append("calc")
    if q.figures or any(p.table for p in q.parts): f.append("data")
    if q.has_extended: f.append("ext")
    if any(p.mcq for p in q.parts): f.append("mcq")
    if any(p.table for p in q.parts): f.append("table")
    return f


def exemplar_html(ex, essay=False):
    """Model answers (Level 3 / weaker) with annotated differences, shown inside the mark scheme."""
    if not ex:
        return ""
    low = f'<div class="exa low"><div class="exh">Weaker answer &middot; {html.escape(ex["low_level"])}</div>{ex["low"]}</div>' if ex.get("low") else ""
    return (f'<details class="ex"><summary>Model answers: what a {html.escape(ex["top_level"].split(" (")[0])} answer looks like</summary><div class="exwrap">'
            f'<div class="exa top"><div class="exh">Model answer &middot; {html.escape(ex["top_level"])}</div>{ex["top"]}</div>{low}</div>'
            '<div class="exn"><b>What makes the difference</b><ul>' + "".join(f"<li>{n}</li>" for n in ex["notes"]) + "</ul></div></details>")


def point_html(pt, tick=True):
    """One marking point: the mark it earns, the point itself, then its detail and alternatives."""
    mk = pt["marks"]
    if not tick or mk == "":
        badge = '<span class="mk">&bull;</span>'
    else:
        val = mk if mk.isdigit() else ""
        badge = (f'<button type="button" class="mk" data-mk="{val}" aria-pressed="false"'
                 f' title="Tick this if you made the point">{html.escape(mk)}</button>')
    main = (f'<b class="plab">{fmt(pt["label"])}:</b> ' if pt["label"] else "") + fmt(pt["main"])
    inner = [f'<p class="pm">{main}</p>']
    if pt["detail"]:
        inner.append('<ul class="pd">' + "".join(f"<li>{fmt(d)}</li>" for d in pt["detail"]) + "</ul>")
    for a in pt["alts"]:
        inner.append(f'<p class="pa"><span class="ortag">or</span>{fmt(a)}</p>')
    return f'<li>{badge}<div class="pb">' + "".join(inner) + "</div></li>"


def points_html(points, tick=True):
    return '<ol class="pts">' + "".join(point_html(pt, tick) for pt in points) + "</ol>"


def tolerance_html(sch):
    """'Also accept' / 'Do not credit' - the width of answer an examiner would allow."""
    out = []
    if sch["accept"]:
        out.append('<div class="tol ac"><b>Also accept</b><ul>' + "".join(f"<li>{fmt(a)}</li>" for a in sch["accept"]) + "</ul></div>")
    if sch["reject"]:
        out.append('<div class="tol rj"><b>Do not credit</b><ul>' + "".join(f"<li>{fmt(a)}</li>" for a in sch["reject"]) + "</ul></div>")
    return "".join(out)


def ind_html(items):
    """Indicative content for levels-of-response questions, split the same way as marking points."""
    from .marking import indicative
    return '<ol class="pts">' + "".join(point_html(pt, tick=False) for pt in indicative(items)) + "</ol>"


MS_HELP = ('<details class="mshelp noprint"><summary>How to read these mark schemes</summary><ul>'
           '<li>The green chip in each heading says how the marks are shared out - how many points you need, '
           'and whether there is a choice.</li>'
           '<li>Each row is worth the mark shown on its left. The first line is the point an examiner looks for; '
           'the indented lines are detail or a second route to the same mark.</li>'
           '<li><b>Click a mark</b> to tick off a point you made - the counter in the heading keeps your total.</li>'
           '<li><b>Also accept</b> lists other wordings and answers that earn the same mark; '
           '<b>Do not credit</b> lists the answers that look right and score nothing.</li></ul></details>')


def levels_table(levels):
    rows = "".join(f'<tr><td><b>{html.escape(lv) if lv else "&nbsp;"}</b></td><td class="r">{html.escape(rng)}</td><td>{html.escape(desc)}</td></tr>' for lv, rng, desc in levels)
    return f'<table class="levels"><tr><th>Level</th><th>Marks</th><th>What the answer must show</th></tr>{rows}</table>'


FLAG_NAMES = {"calc": "Calculation", "data": "Data / figure", "ext": "9-mark extended", "mcq": "Multiple choice", "table": "Complete a table"}
STATUS_BTNS = '<span class="st noprint"><button type="button" class="lnk" data-copy title="Copy a link to this question">&#128279;</button><button type="button" data-s="1" title="Attempted but needs more work">Needs work</button><button type="button" data-s="2" title="Confident with this question">Secure</button></span>'


def html_question(qn, q, marking=False):
    """One question card.  marking=True adds 'marks awarded' inputs (mock-paper self-marking)."""
    idx = subtopic_index()
    fig, tab = [0], [0]
    out = [f'<div class="q" id="{q.id}" data-qid="{q.id}" data-marks="{q.marks}" data-pm="{",".join(str(p.marks) for p in q.parts)}" data-flags="{" ".join(q_flags(q))}">'
           f'<div class="qh"><div><span class="num">Question {qn}</span> <span class="meta">{q.marks} marks &middot; Genn pp. {html.escape(q.pages)} &middot; {q.id}</span></div>'
           f'<div class="right">{STATUS_BTNS}</div></div>'
           f'<div class="qtags"><a class="tagt" href="../subtopic/{q.topic}.html">{html.escape(q.spec)} {html.escape(idx[q.topic]["name"])}</a>'
           + "".join(f'<span class="tagt">{FLAG_NAMES[f]}</span>' for f in q_flags(q)) + '</div>']
    if q.intro:
        out.append(f"<p>{fmt(q.intro)}</p>")
    for f in q.figures:
        if isinstance(f, QTable):
            tab[0] += 1; out.append(html_table(f, f.caption or f"Table {tab[0]}"))
        else:
            fig[0] += 1; out.append(svg_chart(f, f.caption or f"Figure {fig[0]}"))
    single = len(q.parts) == 1 and not q.intro and not q.figures
    for i, p in enumerate(q.parts, 1):
        lab = f"{qn:02d}" if single else f"{qn:02d}.{i}"
        out.append(f'<div class="part"><span class="pn">{lab}</span><div class="pbody"><span class="marks">[{p.marks} mark{"s" if p.marks != 1 else ""}]</span>{fmt(p.text)}')
        if p.table:
            tab[0] += 1; out.append(html_table(p.table, p.table.caption or f"Table {tab[0]}"))
        if p.labels:   # the things the part asks about, one answer slot each in the PDF
            out.append('<ul class="plabels">' + "".join(f"<li>{fmt(l)}</li>" for l in p.labels) + "</ul>")
        if p.mcq:
            out.append('<ul class="mcq">' + "".join(f"<li>{chr(65+k)}&nbsp; {fmt(o)}</li>" for k, o in enumerate(p.mcq)) + "</ul>")
        out.append("</div></div>")
    out.append('<details class="ms"><summary>Mark scheme</summary>')
    for i, p in enumerate(q.parts, 1):
        lab = f"{qn:02d}" if single else f"{qn:02d}.{i}"
        sch = scheme(p)
        out.append(f'<div class="mspart"><div class="msh"><b>{lab}</b><span class="mtot">{p.marks} mark{"s" if p.marks != 1 else ""}</span>'
                   + (f'<span class="mtag">{sch["tag"]}</span>' if sch["tag"] else "") + '<span class="tcount"></span></div>')
        if sch["rule"]:
            out.append(f'<p class="mrule">{fmt(sch["rule"])}</p>')
        if p.level:
            out.append(levels_table(LEVELS_9) + '<div class="lvl"><b>Indicative content</b> &mdash; a guide to placing the mark, not a checklist:</div>')
            out.append(points_html(sch["points"], tick=False))
        elif p.mcq:
            pt = dict(sch["points"][0]) if sch["points"] else None
            if pt:
                pt["label"] = pt["label"] or ""
                out.append(points_html([pt]))
        else:
            out.append(points_html(sch["points"]))
        out.append(tolerance_html(sch))
        if p.level:
            out.append(exemplar_html(EXEMPLARS.get(q.id)))
        if marking:
            out.append(f'<div class="aw"><label>Marks awarded <input class="aw-in" type="number" min="0" max="{p.marks}" step="1" data-kind="part" data-key="{q.id}.{i}"></label> / {p.marks}</div>')
        out.append("</div>")
    out.append(f'<div class="src">Source: {html.escape(BOOK)}, pp. {html.escape(q.pages)}; AQA spec {html.escape(q.spec)}.</div></details></div>')
    return "\n".join(out)


def filter_bar(show_status=True):
    chips = "".join(f'<button type="button" class="chip mk" data-v="{m}">{m} marks</button>' for m in (5, 10, 15))
    chips += "".join(f'<button type="button" class="chip fl" data-v="{k}">{v}</button>' for k, v in FLAG_NAMES.items())
    status = ('<select class="status" title="Filter by your progress"><option value="all">All progress</option><option value="todo">Not attempted</option>'
              '<option value="work">Needs work</option><option value="secure">Secure</option><option value="notsecure">Not yet secure</option></select>')
    return (f'<div class="filterbar noprint"><input type="search" placeholder="Filter questions by keyword (e.g. albedo, quota, Simpson)">{chips}{status}'
            '<button type="button" class="chip clear">Clear</button><label class="modew" title="Type your answer before the mark scheme can be opened"><input type="checkbox" class="modeW"> Write-first mode</label><label class="modew" title="Have Claude (AI) mark your typed answers against the mark scheme, using your own Anthropic API key"><input type="checkbox" class="modeA"> Auto-mark (AI)</label><span class="cnt"></span>'
            '<button type="button" class="chip" data-reveal="1">Show all mark schemes</button>'
            '<button type="button" class="chip" data-print="qp" title="Print the questions only">Print</button><button type="button" class="chip" data-print="ms" title="Print questions with mark schemes">Print + MS</button></div>' + MS_HELP)


def sub_links(slug, sets, root=""):
    links = [f'<a class="nt" href="{root}notes/{slug}.html">Notes</a>', f'<a href="{root}subtopic/{slug}.html">Questions</a>']
    for k in range(1, len(sets) + 1):
        links.append(f'<a href="{root}pdf/topic/{slug}-set{k}-QP.pdf">Set {k} QP</a><a href="{root}pdf/topic/{slug}-set{k}-MS.pdf">Set {k} MS</a>')
    return '<span class="links">' + "".join(links) + "</span>"


def topic_ids(t, sets_by_sub):
    return [q.id for slug, *_ in t["subtopics"] for s in sets_by_sub.get(slug, []) for q in s]


def mod_n(t):
    """Colour index for a specification topic: 3.1 -> 1 ... 3.7 -> 7, like the chemistry site's module colours."""
    return int(t["spec"].split(".")[1])


def short_spec(spec):
    return re.split(r"[-,– ]", spec)[0]


def topic_head(t, pnos, root=""):
    papers = "".join(f'<span class="ppill p{p}">P{p}</span>' for p in pnos)
    return (f'<div class="modhead mod-{mod_n(t)}"><span class="tag">{t["spec"]}</span><h2><a href="{root}topic/{t["slug"]}.html">{html.escape(t["name"])}</a></h2>'
            f'<span class="pp">{papers} {len(t["subtopics"])} subtopics</span></div>')


def topics_in_order():
    """Each specification topic once, with the papers that examine it (research methods is on both)."""
    out = {}
    for pno, paper in PAPERS.items():
        for t in paper["topics"]:
            out.setdefault(t["slug"], (t, []))[1].append(pno)
    return list(out.values())


# ---------- pages ----------
def index_page(sets_by_sub, counts):
    all_ids = sorted({q.id for sets in sets_by_sub.values() for s in sets for q in s})
    real = official_counts()
    oldn = old_total()
    pills = [f"{counts['questions']} practice questions", f"{sum(len(v) for v in OFFICIAL_INDEX.values())} real AQA questions"]
    if oldn:
        pills.append(f"{oldn} old-spec questions")
    pills += [f"{counts['papers']} mock papers", f"{counts['subtopics']} subtopics with notes"]
    body = [hero("AQA A Level Environmental Science",
                 f"Every subtopic in the 7447 specification with original practice questions and mark schemes, revision notes, every real AQA question sorted by topic, "
                 f"and full mock papers built to the exact structure of Papers 1 and 2. Every question is referenced to the page of the approved textbook ({html.escape(BOOK)}).",
                 cls="big", pills=pills)]
    body.append('<main><div class="wrap"><div class="grid g3">')
    for pno, paper in PAPERS.items():
        names = ", ".join(t["name"] for t in paper["topics"])
        body.append(f'<div class="card"><span class="ppill p{pno}">{paper["name"]}</span><h3 style="margin-top:6px">{paper["code"]}</h3>'
                    f'<p>120 marks · 3 hours<br>{html.escape(names)}</p><a class="btn sm" href="papers.html">Mock papers</a> '
                    f'<a class="btn ghost sm" href="official.html#p{pno}">Past papers</a></div>')
    body.append(f'<div class="card" id="overall" data-qids="{",".join(all_ids)}"><span class="ppill" style="background:var(--accent)">Your progress</span>'
                '<div class="stat" style="margin-top:6px">0%</div><p class="detail"></p><a class="btn sm" href="quickfire.html">Quick-fire</a> '
                '<a class="btn ghost sm" href="planner.html">Planner</a> <button type="button" class="btn ghost sm" id="resetProg">Reset</button></div></div>')
    body.append('<div class="note" style="margin-top:16px"><b>How to use it</b>: mark each question <b>Needs work</b> or <b>Secure</b> as you go; the bars below, the topic pages, '
                'the planner and Quick-fire all use these marks. <a href="builder.html">Build your own paper</a> from any topics, or read the '
                '<a href="notes.html">revision notes</a>. Everything is stored in this browser only.</div>')
    for t, pnos in topics_in_order():
        rows = []
        for slug, name, spec, pages in t["subtopics"]:
            sids = [q.id for st in sets_by_sub.get(slug, []) for q in st]
            rows.append(f'<a class="trow mod-{mod_n(t)}" href="subtopic/{slug}.html"><span class="code">{short_spec(spec)}</span>'
                        f'<div><div class="nm">{html.escape(name)}</div><div class="meta">{len(sids)} questions · {real.get(slug, 0)} real AQA · Genn pp. {pages}</div>'
                        f'{progress_bar(sids)}</div></a>')
        body.append(topic_head(t, pnos) + f'<div class="tlist">{"".join(rows)}</div>')
    body.append("</div></main>")
    return page("Topics", "\n".join(body), active="index.html")


def topic_hub_page(t, pnos, sets_by_sub):
    """One page per spec topic (Pollution, Energy resources ...) listing its subtopics."""
    papers = " and ".join(PAPERS[p]["name"] for p in pnos)
    ids = topic_ids(t, sets_by_sub)
    real = official_counts()
    pages_all = ", ".join(sorted({pg for _, _, _, pg in t["subtopics"]}, key=lambda s: int(re.match(r"\d+", s).group())))
    body = [hero(f'{t["spec"]} {html.escape(t["name"])}', f"Examined in {papers}. {len(t['subtopics'])} subtopics, {len(ids)} practice questions.",
                 crumbs=[("../index.html", "Topics")], pills=[PAPERS[p]["name"] for p in pnos] + [f"Genn pp. {pages_all}"])]
    body.append(f'<main><div class="wrap"><div class="card mod mod-{mod_n(t)}"><b>Subtopics in this section</b><p style="margin:6px 0 0">'
                + " · ".join(html.escape(n) for _, n, *_ in t["subtopics"]) + "</p>"
                + f'<div style="margin-top:10px">{progress_bar(ids)}</div></div>')
    body.append(f'<p class="small" style="margin-top:12px">Printable question sets and mark schemes are listed with each subtopic · '
                f'<a href="../quickfire.html?topic={t["slug"]}">Quick-fire this topic</a> · <a href="../pastq.html#{t["slug"]}">Real AQA questions on this topic</a></p>')
    rows = []
    for slug, name, spec, pages in t["subtopics"]:
        sets = sets_by_sub.get(slug, [])
        sids = [q.id for st in sets for q in st]
        rows.append(f'<div class="trow mod-{mod_n(t)}"><span class="code">{short_spec(spec)}</span><div><a class="nm" href="../subtopic/{slug}.html">{html.escape(name)}</a>'
                    f'<div class="meta">Spec {spec} · Genn pp. {pages} · {len(sids)} questions in {len(sets)} set{"s" if len(sets) != 1 else ""} · {real.get(slug, 0)} real AQA</div>'
                    f'{progress_bar(sids)}{sub_links(slug, sets, root="../")}</div></div>')
    body.append(topic_head(t, pnos, "../") + f'<div class="tlist one">{"".join(rows)}</div>')
    body.append("</div></main>")
    return page(t["name"], "\n".join(body), root="../", active="index.html")


def subtopic_page(slug, sets):
    idx = subtopic_index()[slug]
    ids = [q.id for s in sets for q in s]
    t = next(t for p in PAPERS.values() for t in p["topics"] if t["slug"] == idx["topic_slug"])
    body = [hero(f'{short_spec(idx["spec"])} {html.escape(idx["name"])}', f'{html.escape(idx["topic"])} · AQA spec {html.escape(idx["spec"])} · {html.escape(BOOK)}, pp. {html.escape(idx["pages"])}',
                 crumbs=[("../index.html", "Topics"), (f"../topic/{idx['topic_slug']}.html", idx["topic"])],
                 pills=[f"Spec {t['spec']}"] + ["Paper " + str(p) for p in idx["papers"]] + [f"Genn pp. {html.escape(idx['pages'])}"])]
    body.append('<main><div class="wrap">')
    note = NOTES_ALL.get(slug)
    if note:
        body.append(f'<div class="card mod mod-{mod_n(t)}"><b>What this subtopic covers</b><div style="margin:6px 0 0;color:var(--muted)">{note["summary"]}</div></div>')
    pr = " · ".join(f'<a href="../pdf/topic/{slug}-set{k}-QP.pdf">Set {k} question paper (PDF)</a> · <a href="../pdf/topic/{slug}-set{k}-MS.pdf">Set {k} mark scheme (PDF)</a>' for k in range(1, len(sets) + 1))
    body.append(f'<p class="small noprint" style="margin-top:12px">Printable: {pr} · <a href="../notes/{slug}.html">Revision notes</a> · <a href="../quickfire.html?sub={slug}">Quick-fire this subtopic</a></p>')
    body.append(f'<div style="margin-top:12px">{progress_bar(ids)}</div>')
    real = official_rows(slug, open_=True)
    body.append(f'<div class="tabs noprint"><button type="button" data-p="tq" class="on">Practice questions<span class="n">{len(ids)}</span></button>'
                f'<button type="button" data-p="tp">Real AQA questions<span class="n">{len(real)}</span></button>'
                f'<button type="button" data-p="ts">Question sets<span class="n">{len(sets)}</span></button></div>')
    body.append('<div class="panel on" id="tq">' + filter_bar())
    qn = 0
    for k, s in enumerate(sets, 1):
        body.append(f'<h2 class="sec set">Set {k}</h2>')
        for q in s:
            qn += 1
            body.append(html_question(qn, q))
    body.append("</div>")
    body.append('<div class="panel" id="tp">' + ('<p class="small muted">Every question AQA has set on this subtopic, newest first, as it appears on the paper; press Mark scheme under a question to see how it was marked. '
                'Questions from the older Environmental Studies papers that still fit the specification are marked <span class="oldtag">old spec</span>.</p><div class="real">' + "".join(real) + "</div>"
                if real else '<p class="muted">AQA has not examined this subtopic directly in the papers indexed.</p>') + "</div>")
    body.append('<div class="panel" id="ts"><table class="list"><tr><th>Set</th><th>Questions</th><th>Marks</th><th>Question paper</th><th>Mark scheme</th></tr>')
    for k, s in enumerate(sets, 1):
        body.append(f'<tr><td><b>Set {k}</b></td><td>{len(s)}</td><td>{sum(q.marks for q in s)}</td><td><a href="../pdf/topic/{slug}-set{k}-QP.pdf">Download QP (PDF)</a></td><td><a href="../pdf/topic/{slug}-set{k}-MS.pdf">Download MS (PDF)</a></td></tr>')
    body.append("</table></div>")
    body.append("</div></main>")
    return page(idx["name"], "\n".join(body), root="../", active="index.html")


def papers_page(generated):
    """Both papers side by side - 40 sets each, so stacking them meant a long scroll to reach Paper 2."""
    idx = subtopic_index()
    body = [hero("Generated mock papers", "Full-length papers in exact AQA 7447 format: 10 questions (5, 10 or 15 marks; 95 marks) plus one 25-mark essay chosen from two. Each set is assembled from the topic bank, so topics recur across sets deliberately to consolidate memory. Open a paper online for a 3-hour exam timer and a self-marking scorecard; your scores appear in the table.")]
    body.append('<main><div class="wrap"><div class="papers2">')
    for pno in (1, 2):
        body.append(f'<section class="pcol"><div class="paper-head"><span class="tag p{pno}">{PAPERS[pno]["name"]}</span>'
                    f'<span class="assessed">{html.escape(PAPERS[pno]["assessed"])}</span></div>'
                    '<table class="list compact"><tr><th>Set</th><th>Question paper &amp; mark scheme</th><th>Score</th></tr>')
        for g in generated:
            if g["paper"] != pno:
                continue
            tl = "; ".join(f'Q{i} {html.escape(idx[q.topic]["name"])} ({q.marks})' for i, q in enumerate(g["questions"], 1))
            es = " / ".join(html.escape(e.title) for e in g["essays"]) if g["essays"] else ""
            body.append(f'<tr><td><b>{g["set"]:02d}</b></td><td>'
                        f'<a href="paper/{g["file"]}.html" class="sit">Sit online</a> &middot; '
                        f'<a href="pdf/papers/{g["file"]}-QP.pdf">QP</a> &middot; '
                        f'<a href="pdf/papers/{g["file"]}-MS.pdf">MS</a>'
                        f'<details class="tcov"><summary>Topics covered</summary><div>{tl}'
                        + (f'<br><i>Essay: {es}</i>' if es else "") + '</div></details></td>'
                        f'<td class="yours" data-file="{g["file"]}"></td></tr>')
        body.append("</table></section>")
    body.append("</div></div></main>")
    return page("Mock papers", "\n".join(body), active="papers.html", extra_js=f"<script>{PAPERS_JS}</script>")


def paper_online_page(g):
    pno = g["paper"]
    total = sum(q.marks for q in g["questions"]) + (25 if g["essays"] else 0)
    body = [hero(f'{PAPERS[pno]["name"]} &mdash; Generated Set {g["set"]:02d}', f'{total} marks &middot; 3 hours &middot; <a style="color:#fff" href="../pdf/papers/{g["file"]}-QP.pdf">Question paper PDF</a> &middot; <a style="color:#fff" href="../pdf/papers/{g["file"]}-MS.pdf">Mark scheme PDF</a>',
                 crumbs=[("../papers.html", "Mock papers"), (None, f"Set {g['set']:02d}")], cls=f"p{pno} small")]
    body.append('<main><div class="wrap">')
    body.append('<div class="tools noprint"><span class="time" id="clock">3:00:00</span><button type="button" class="primary" id="startBtn">Start exam</button><button type="button" id="resetBtn">Reset timer</button>'
                f'<span class="score">Score <b id="scoreN">0</b>/{total} <span class="pct" id="scorePct">0%</span></span><button type="button" id="clearScore">Clear marks</button>'
                '<button type="button" data-reveal="1">Show all mark schemes</button><button type="button" data-print="qp">Print</button><button type="button" data-print="ms">Print + MS</button>'
                '<label class="modew"><input type="checkbox" class="modeW"> Write-first mode</label><label class="modew" title="Have Claude (AI) mark your typed answers against the mark scheme, using your own Anthropic API key"><input type="checkbox" class="modeA"> Auto-mark (AI)</label>'
                '<span class="kbd">Tick the marking points you made, or type the marks straight in; the score is saved for this paper.</span></div>' + MS_HELP)
    body.append('<div class="jump noprint">' + "".join(f'<a href="#{q.id}">Q{i} &middot; {q.marks}</a>' for i, q in enumerate(g["questions"], 1)) + (f'<a href="#essay">Q{len(g["questions"]) + 1} &middot; essay</a>' if g["essays"] else "") + "</div>")
    for i, q in enumerate(g["questions"], 1):
        body.append(html_question(i, q, marking=True))
    if g["essays"]:
        n = len(g["questions"]) + 1
        body.append(f'<div class="q" id="essay"><div class="qh"><div><span class="num">Question {n} &ndash; Essay (answer ONE)</span> <span class="meta">25 marks</span></div></div>')
        for k, e in enumerate(g["essays"], 1):
            body.append(f'<div class="part"><span class="pn">{n:02d}.{k}</span><div class="pbody"><span class="marks">[25 marks]</span>{fmt(e.title)}</div></div>')
            body.append('<details class="ms"><summary>Indicative content</summary>' + levels_table(LEVELS_25) + '<div class="lvl"><b>Indicative content</b> &mdash; students are not expected to cover all of these:</div>' + ind_html(e.indicative) +
                        f'<p class="mnote">Credit any relevant, accurate material, including points that are not listed here. Reward a clear line of argument and a supported conclusion.</p>' + exemplar_html(ESSAY_EXEMPLARS.get(e.id), essay=True) + f'<div class="aw"><label>Marks awarded <input class="aw-in" type="number" min="0" max="25" step="1" data-kind="essay" data-key="{e.id}"></label> / 25 (only the higher of the two essays counts)</div><div class="src">Source: {html.escape(BOOK)}, pp. {html.escape(e.pages)}; spec {html.escape(e.spec)}.</div></details>')
        body.append("</div>")
    body.append("</div></main>")
    return page(f"Generated Set {g['set']:02d}", "\n".join(body), root="../", active="papers.html", extra_js=f"<script>{PAPER_JS % EXAM_SECONDS}</script>",
                body_attrs=f'data-paper="{g["file"]}" data-max="{total}"')


def essays_page(essays):
    body = [hero("Essay bank", "25-mark essay titles in the style of Question 11. Essays are marked with levels of response (L5 21&ndash;25 down to L1 1&ndash;5) and reward synoptic links across the specification.")]
    body.append('<main><div class="wrap">')
    for pno in (1, 2):
        body.append(f'<div class="paper-head"><span class="tag p{pno}">{PAPERS[pno]["name"]}</span><span class="assessed">{html.escape(PAPERS[pno]["assessed"])}</span></div>')
        for e in [x for x in essays if x.paper == pno]:
            body.append(f'<div class="q"><div class="qh"><div><span class="num">{fmt(e.title)}</span></div><div class="right"><span class="meta">25 marks &middot; spec {html.escape(e.spec)} &middot; Genn pp. {html.escape(e.pages)} &middot; {e.id}</span></div></div>'
                        '<details class="ms"><summary>Mark scheme and indicative content</summary>' + levels_table(LEVELS_25) + '<div class="lvl"><b>Indicative content</b> &mdash; students are not expected to cover all of these:</div>' + ind_html(e.indicative) + '<p class="mnote">Credit any relevant, accurate material, including points that are not listed here. Reward a clear line of argument and a supported conclusion.</p>' + exemplar_html(ESSAY_EXEMPLARS.get(e.id), essay=True) + "</details></div>")
    body.append("</div></main>")
    return page("Essay bank", "\n".join(body), active="practice.html")


def official_page(files):
    """Chemistry-site layout: one table per paper, a row per series with its documents."""
    body = [hero("Real AQA past papers", "Every published AQA 7447 question paper and mark scheme, plus the specimen papers. Sit them under timed conditions "
                 "(3 hours, 120 marks) and mark with the official mark scheme; every question is also filed by subtopic on "
                 '<a style="color:#fff" href="pastq.html">Real questions by topic</a>. &copy; AQA.')]
    body.append('<main><div class="wrap">')
    if not files:
        body.append('<p class="note">No official papers found yet. Copy AQA PDFs into <code>official-papers/</code> and rebuild.</p>')
    by = {}
    for f in files:
        by.setdefault(f["paper"], {}).setdefault(f["series"], {})[f["kind"].replace("Specimen ", "").capitalize()] = f["name"]
    nq = {fname: len(v) for fname, v in OFFICIAL_INDEX.items()}
    skey = lambda s: ("00" if s == "SPECIMEN" else s[-2:], {"JUN": 1, "NOV": 2}.get(s[:3], 0))
    for pname in sorted(by):
        pno = int(re.search(r"\d", pname).group())
        info = PAPERS.get(pno, {})
        rows = []
        for ser in sorted(by[pname], key=skey, reverse=True):
            docs = by[pname][ser]
            label = "Specimen papers" if ser == "SPECIMEN" else {"JUN": "June 20", "NOV": "November 20"}.get(ser[:3], "") + ser[3:]
            links = " · ".join(f'<a href="official/{html.escape(docs[k])}" target="_blank">{k}</a>' for k in ("Question paper", "Mark scheme") if k in docs)
            n = nq.get(docs.get("Question paper", ""), 0)
            rows.append(f'<tr><td><b>{label}</b></td><td>{links}</td><td class="small muted">{n} questions filed by topic</td></tr>')
        body.append(f'<h2 class="sec" id="p{pno}"><span class="ppill p{pno}">{html.escape(pname)}</span> {info.get("code", "")} {html.escape(info.get("assessed", ""))}</h2>'
                    f'<table class="list"><tr><th>Series</th><th>Documents</th><th>Indexed</th></tr>{"".join(rows)}</table>')
    if OLD_FILES:
        body.append(f'<h2 class="sec" id="old">Older specification papers</h2><p class="note">AQA Environmental Studies (2440), examined until 2017. '
                    f'{old_total()} of their questions still test the 7447 specification; they are filed under the current subtopics '
                    '(marked <span class="oldtag">old spec</span>) and can go into a built paper. AQA no longer hosts these papers, so the links open '
                    'the Internet Archive copies of AQA\'s own files.</p>')
        body.append('<table class="list"><tr><th>Series</th><th>Unit</th><th>On-spec questions</th><th>Question paper</th><th>Mark scheme</th></tr>')
        units = {"ENVS1": "The Living Environment", "ENVS2": "The Physical Environment", "ENVS3": "Energy Resources and Environmental Pollution",
                 "ENVS4": "Biological Resources and Sustainability"}
        for fname, of in sorted(OLD_FILES.items(), key=lambda kv: (-int(kv[1]["series"][3:]), kv[1]["series"][:3] != "JUN", kv[1]["unit"])):
            ms = f'<a href="{html.escape(of["ms"])}" target="_blank" rel="noopener">Mark scheme</a>' if of["ms"] else ""
            body.append(f'<tr><td><b>{_old_series(of["series"])}</b></td><td>{of["unit"]} {units.get(of["unit"], "")}</td><td>{len(OLD_INDEX[fname])}</td>'
                        f'<td><a href="{html.escape(of["qp"])}" target="_blank" rel="noopener">Question paper</a></td><td>{ms}</td></tr>')
        body.append("</table>")
    body.append("</div></main>")
    return page("Past papers", "\n".join(body), active="official.html")


# ---------- question data file (used by quick-fire and search) ----------
def qdata_js(sets_by_sub):
    idx = subtopic_index()
    rows = []
    for slug, sets in sets_by_sub.items():
        info = idx[slug]
        qn = 0
        for s in sets:
            for q in s:
                qn += 1
                text = " ".join([q.intro] + [p.text for p in q.parts] + [m for p in q.parts for m in p.ms])
                snippet = strip_tags(q.intro or q.parts[0].text)
                rows.append({"id": q.id, "sub": slug, "subname": info["name"], "topic": info["topic"], "tslug": info["topic_slug"], "papers": info["papers"],
                             "marks": q.marks, "flags": q_flags(q), "spec": q.spec, "pages": q.pages, "url": f"subtopic/{slug}.html#{q.id}",
                             "snippet": snippet[:180], "text": strip_tags(text).lower(), "html": html_question(qn, q)})
    # a relative link inside html_question points to ../subtopic/...; quick-fire lives at the site root
    for r in rows:
        r["html"] = r["html"].replace('href="../subtopic/', 'href="subtopic/')
    topics = [{"slug": t["slug"], "name": t["name"], "paper": pno} for pno, paper in PAPERS.items() for t in paper["topics"]]
    return ("window.QBANK=" + json.dumps(rows, ensure_ascii=False) +
            ";\nwindow.QTOPICS=" + json.dumps(topics, ensure_ascii=False) +
            ";\nwindow.QTREE=" + json.dumps(spec_tree(), ensure_ascii=False) +
            ";\nwindow.QOFFICIAL=" + json.dumps(official_data(), ensure_ascii=False) + ";\n")


def spec_tree():
    """The specification topics and their subtopics, de-duplicated (research is in both papers)."""
    out, seen = [], set()
    for pno, paper in PAPERS.items():
        for t in paper["topics"]:
            if t["slug"] in seen:
                for o in out:          # research methods is sat on both papers
                    if o["slug"] == t["slug"] and pno not in o["papers"]:
                        o["papers"].append(pno)
                continue
            seen.add(t["slug"])
            out.append({"slug": t["slug"], "name": t["name"], "spec": t["spec"], "papers": [pno],
                        "subs": [{"slug": sl, "name": nm, "spec": sp} for sl, nm, sp, _pg in t["subtopics"]]})
    return out


def official_data():
    """Every question in the published AQA papers, as data the paper builder can select from."""
    idx = subtopic_index()
    out = []
    for fname, entries in OFFICIAL_INDEX.items():
        ms = _ms_for(fname, OFFICIAL_FILES) or ""
        for qn, page, marks, sub, title in entries:
            if sub not in idx:
                continue
            out.append({"f": fname, "ms": ms, "qn": qn, "pg": page, "marks": marks, "sub": sub,
                        "subname": idx[sub]["name"], "tslug": idx[sub]["topic_slug"], "paper": int(fname[8]),
                        "series": _series_label(fname), "title": title, "essay": 1 if qn == 11 else 0,
                        **_crop_fields(_crop_id(fname, qn))})
    for fname, entries in OLD_INDEX.items():
        of = OLD_FILES[fname]
        for qn, page, marks, sub, title, ms_page, essay in entries:
            if sub not in idx:
                continue
            out.append({"f": fname, "u": f'{of["qp"]}#page={page}', "mu": f'{of["ms"]}#page={ms_page}' if of["ms"] else "",
                        "qn": qn, "pg": page, "marks": marks, "sub": sub, "subname": idx[sub]["name"], "tslug": idx[sub]["topic_slug"],
                        "paper": idx[sub]["papers"][0], "unit": of["unit"], "old": 1,
                        "series": _old_series(of["series"]) + " (old spec " + of["unit"] + ")", "title": title, "essay": essay,
                        **_crop_fields(f'L-{of["unit"]}-{of["series"]}-{qn:02d}')})
    return out


def _crop_fields(rid):
    """The crop images of a real question (and its mark scheme), so the paper builder can show it open on the page."""
    it = CROPS.get(rid) or {}
    out = {"rid": rid}
    if it.get("img"):
        out["img"] = it["img"]
        CROPS_USED.add(it["img"])
    if it.get("ms_img"):
        out["mi"] = it["ms_img"]
        CROPS_USED.add(it["ms_img"])
    return out


QUICKFIRE_JS = r"""
(function(){
const bank=window.QBANK,prog=window.ES.prog;const $=s=>document.querySelector(s);
const paperSel=$('#qfPaper'),topicSel=$('#qfTopic'),marksSel=$('#qfMarks'),skip=$('#qfSkip'),host=$('#qfHost'),stat=$('#qfStat');
const params=new URLSearchParams(location.search);
window.QTOPICS.forEach(t=>{const o=document.createElement('option');o.value=t.slug;o.textContent='Paper '+t.paper+' \u00b7 '+t.name;topicSel.appendChild(o);});
if(params.get('topic'))topicSel.value=params.get('topic');
if(params.get('sub')){const o=document.createElement('option');o.value='__sub';o.textContent='Selected subtopic only';topicSel.appendChild(o);topicSel.value='__sub';topicSel.disabled=true;}
let seen=[],cur=null,n=0;
const subParam=params.get('sub');
const dueOnly=params.get('due')==='1';
function pool(){const p=prog();return bank.filter(q=>(paperSel.value==='any'||q.papers.includes(+paperSel.value))&&(topicSel.value==='any'||topicSel.value==='__sub'||topicSel.value==='__due'||q.tslug===topicSel.value)&&(!subParam||q.sub===subParam)&&(marksSel.value==='any'||q.marks===+marksSel.value)
  &&!(skip.checked&&p[q.id]===2&&!window.ES.isDue(q.id))&&(!dueOnly||(p[q.id]===1||(p[q.id]===2&&window.ES.isDue(q.id)))));}
function next(){const p=pool();if(!p.length){host.innerHTML='<p class="empty">No questions match these filters (or you have marked them all secure - untick "skip secure").</p>';return;}
  let c=p.filter(q=>!seen.includes(q.id));if(!c.length){seen=[];c=p;}
  /* questions marked "needs work" are three times as likely to come up as untried ones */
  const pr=prog();const w=c.map(q=>pr[q.id]===1?3:(pr[q.id]===2?2:1));let r=Math.random()*w.reduce((a,b)=>a+b,0);cur=c[c.length-1];for(let i=0;i<c.length;i++){r-=w[i];if(r<0){cur=c[i];break;}}
  seen.push(cur.id);n++;
  host.innerHTML=cur.html;window.ES.paint();window.ES.applyMode();stat.textContent='Question '+n+' this session \u00b7 '+p.length+' in the pool';window.scrollTo({top:host.offsetTop-90,behavior:'smooth'});}
$('#qfNext').onclick=next;[paperSel,topicSel,marksSel,skip].forEach(e=>e.onchange=()=>{seen=[];stat.textContent=pool().length+' questions in the pool';});
document.addEventListener('keydown',e=>{if(e.target.matches('input,select,textarea'))return;if(e.key==='n'||e.key==='N'||e.key===' '){e.preventDefault();next();}
  if(e.key==='m'||e.key==='M'){const d=host.querySelector('details.ms');if(d)d.open=!d.open;}
  if(e.key==='1'||e.key==='2'){const b=host.querySelector('.st button[data-s="'+e.key+'"]');if(b)b.click();}});
stat.textContent=pool().length+' questions in the pool';
if(params.get('topic')||params.get('sub')||dueOnly)next();
if(dueOnly){const o=document.createElement('option');o.value='__due';o.textContent='Due for review only';topicSel.appendChild(o);topicSel.value='__due';topicSel.disabled=true;}
})();
"""

SEARCH_JS = r"""
(function(){
const bank=window.QBANK,$=s=>document.querySelector(s);const box=$('#sq'),out=$('#results'),paperSel=$('#sPaper'),marksSel=$('#sMarks'),flagSel=$('#sFlag');
const params=new URLSearchParams(location.search);if(params.get('q'))box.value=params.get('q');
function esc(s){return s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));}
function hl(s,words){let e=esc(s);words.forEach(w=>{e=e.replace(new RegExp('('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig'),'<mark>$1</mark>');});return e;}
function run(){const words=box.value.toLowerCase().split(/\s+/).filter(Boolean);
  const res=bank.filter(q=>(paperSel.value==='any'||q.papers.includes(+paperSel.value))&&(marksSel.value==='any'||q.marks===+marksSel.value)&&(flagSel.value==='any'||q.flags.includes(flagSel.value))&&words.every(w=>q.text.includes(w)));
  if(!words.length&&paperSel.value==='any'&&marksSel.value==='any'&&flagSel.value==='any'){out.innerHTML='<p class="empty">Type a keyword (e.g. <i>eutrophication</i>, <i>albedo</i>, <i>Lincoln index</i>) to search every question and mark scheme.</p>';return;}
  if(!res.length){out.innerHTML='<p class="empty">Nothing found.</p>';return;}
  const p=window.ES.prog();
  out.innerHTML='<p class="kbd">'+res.length+' question'+(res.length===1?'':'s')+' found</p>'+res.slice(0,150).map(q=>{const s=p[q.id]===2?' \u00b7 <span style="color:var(--ok)">secure</span>':p[q.id]===1?' \u00b7 <span style="color:var(--warn)">needs work</span>':'';
    return '<a class="res" href="'+q.url+'"><div class="t">'+esc(q.subname)+' <span style="color:var(--stone);font-weight:400">('+q.id+', '+q.marks+' marks)</span></div><div class="m">Paper '+q.papers.join(' & ')+' \u00b7 '+esc(q.topic)+' \u00b7 spec '+esc(q.spec)+' \u00b7 Genn pp. '+esc(q.pages)+s+'</div><div class="s">'+hl(q.snippet,words)+'</div></a>';}).join('');}
box.addEventListener('input',run);[paperSel,marksSel,flagSel].forEach(e=>e.onchange=run);run();box.focus();
})();
"""


def quickfire_page():
    body = [hero("Quick-fire practice", "One random question at a time from the whole bank. Filter by paper, topic or mark size, reveal the mark scheme, then mark yourself <b>Needs work</b> or <b>Secure</b> - questions you have marked secure can be skipped so you spend time where it counts.")]
    body.append('<main><div class="wrap"><div class="qf-controls">'
                '<label>Paper <select id="qfPaper"><option value="any">Both papers</option><option value="1">Paper 1</option><option value="2">Paper 2</option></select></label>'
                '<label>Topic <select id="qfTopic"><option value="any">All topics</option></select></label>'
                '<label>Marks <select id="qfMarks"><option value="any">Any</option><option value="5">5</option><option value="10">10</option><option value="15">15</option></select></label>'
                '<label><input type="checkbox" id="qfSkip" checked> Skip secure questions until they are due for review</label><label class="modew"><input type="checkbox" class="modeW"> Write-first mode</label><label class="modew" title="Have Claude (AI) mark your typed answers against the mark scheme, using your own Anthropic API key"><input type="checkbox" class="modeA"> Auto-mark (AI)</label>'
                '<button type="button" class="btn" id="qfNext">Next question &rarr;</button><span class="kbd" id="qfStat"></span></div>'
                '<p class="kbd">Shortcuts: <kbd>N</kbd> or <kbd>space</kbd> next question &middot; <kbd>M</kbd> toggle mark scheme &middot; <kbd>1</kbd> needs work &middot; <kbd>2</kbd> secure</p>'
                '<div id="qfHost"><p class="empty">Press <b>Next question</b> to begin.</p></div></div></main>')
    return page("Quick-fire", "\n".join(body), active="practice.html", extra_js=f'<script src="qdata.js"></script><script>{QUICKFIRE_JS}</script>')


def search_page():
    body = [hero("Search the question bank", "Search every question, figure and mark scheme by keyword. Results link straight to the question on its subtopic page.")]
    body.append('<main><div class="wrap"><div class="qf-controls"><input type="search" id="sq" placeholder="e.g. Simpson, catalytic converter, tipping point" style="flex:1 1 320px">'
                '<label>Paper <select id="sPaper"><option value="any">Both</option><option value="1">Paper 1</option><option value="2">Paper 2</option></select></label>'
                '<label>Marks <select id="sMarks"><option value="any">Any</option><option value="5">5</option><option value="10">10</option><option value="15">15</option></select></label>'
                '<label>Type <select id="sFlag"><option value="any">Any</option>' + "".join(f'<option value="{k}">{v}</option>' for k, v in FLAG_NAMES.items()) + '</select></label></div>'
                '<div id="results"></div></div></main>')
    return page("Search", "\n".join(body), active="search.html", extra_js=f'<script src="qdata.js"></script><script>{SEARCH_JS}</script>')


# ---------- real AQA past-paper questions by topic ----------
def _series_label(name):
    m = re.search(r"-(JUN|NOV)(\d\d)", name)
    if m:
        return ("June " if m.group(1) == "JUN" else "November ") + "20" + m.group(2)
    return "Specimen"


def _ms_for(qp_name, official):
    """Find the mark-scheme file for a question paper (same paper number and series)."""
    m = re.match(r"AQA-(7447\d)-(?:QP-(\w{5})|SQP)", qp_name)
    if not m:
        return None
    code, series = m.group(1), m.group(2)
    for f in official:
        n = f["name"].upper()
        if series and re.match(rf"AQA-{code}-(W-)?MS-{series}", n):
            return f["name"]
        if not series and n.startswith(f"AQA-{code}-SMS"):
            return f["name"]
    return None


OFFICIAL_FILES = []   # set by build.py before pages are rendered


# Crops of every real question and its mark scheme (tools/past.py --crops, tools/legacy.py --crops), shown open on
# the subtopic pages.  build.py copies past/img/ to site/past/.
def _crop_items():
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = {}
    for name in ("past.json", "legacy_raw.json"):
        try:
            with open(os.path.join(here, "data", name), encoding="utf-8") as f:
                for rec in json.load(f):
                    for it in rec["items"]:
                        out[it["id"]] = it
        except (OSError, ValueError):
            pass
    return out


CROPS = _crop_items()
CROPS_USED = set()   # the crop images the pages refer to; build.py copies just these to site/past/


def _crop_id(fname, qn):
    """The crop id of a question: 1-JUN22-03 for AQA-74471-QP-JUN22.PDF Q3, 2-SPEC-11 for the specimen."""
    m = re.match(r"AQA-7447([12])-(?:QP-([A-Z]{3}\d\d)|SQP)", fname, re.I)
    return f"{m.group(1)}-{(m.group(2) or 'SPEC').upper()}-{qn:02d}" if m else None


def real_card(rid, cls, head, kind, marks, title, links, root="../"):
    it = CROPS.get(rid) or {}
    CROPS_USED.update(it[k] for k in ("img", "ms_img") if it.get(k))
    img = f'<div class="crop"><img src="{root}past/{it["img"]}" alt="{html.escape(head)}, {kind}" loading="lazy"></div>' if it.get("img") else ""
    msb = '<button type="button" class="btn sm showms">Mark scheme</button>' if it.get("ms_img") else ""
    msimg = f'<div class="msimg crop" hidden><img data-src="{root}past/{it["ms_img"]}" alt="Mark scheme for {html.escape(head)}, {kind}"></div>' if it.get("ms_img") else ""
    return (f'<article class="q past {cls}" id="R-{rid}" data-rid="R-{rid}">'
            f'<div class="qh"><div><span class="num">{head}</span> <span class="meta">{kind} &middot; {marks} marks</span></div><div class="right">{STATUS_BTNS}</div></div>'
            f'<div class="ptitle">{html.escape(title)}</div>{img}<div class="acts">{msb}{links}</div>{msimg}</article>')


def official_rows(slug, root="../", open_=False):
    """Real AQA questions on a subtopic, newest first: open cards (question and mark scheme crops) when open_,
    otherwise compact link rows (notes pages and the all-topics list)."""
    idx = subtopic_index()
    rows = []
    for fname, entries in OFFICIAL_INDEX.items():
        pno = fname[8]
        ms = _ms_for(fname, OFFICIAL_FILES)
        for qn, page, marks, sub, title in entries:
            if sub != slug:
                continue
            kind = ("Essay (Question 11)" if qn == 11 else f"Question {qn}") if open_ else ("Essay" if qn == 11 else f"Q{qn}")
            bt = ' class="btn ghost sm" target="_blank"' if open_ else ""
            links = f'<a{bt} href="{root}official/{fname}#page={page}">{"Question paper p." if open_ else "Question (p."}{page}{"" if open_ else ")"}</a>'
            if ms:
                links += f' <a{bt} href="{root}official/{ms}">{"Mark scheme PDF" if open_ else "Mark scheme"}</a>'
            if open_:
                rows.append((fname, qn, real_card(_crop_id(fname, qn) or f"{pno}-{qn}", f"p{pno}", f"{_series_label(fname)} &middot; Paper {pno}", kind, marks, title, links, root)))
            else:
                rows.append((fname, qn, f'<div class="row p{pno}"><span class="ser">{_series_label(fname)} &middot; Paper {pno}</span><span class="qn">{kind} &middot; {marks} marks</span><span class="t">{html.escape(title)}</span>{links}</div>'))
    def key(r):
        m = re.search(r"-(JUN|NOV)(\d\d)", r[0])
        return ((int(m.group(2)), 1 if m.group(1) == "JUN" else 2) if m else (0, 0), r[1])
    rows.sort(key=key, reverse=True)
    old = []
    for fname, entries in OLD_INDEX.items():
        of = OLD_FILES[fname]
        for qn, page, marks, sub, title, ms_page, essay in entries:
            if sub != slug:
                continue
            bt = ' class="btn ghost sm"' if open_ else ""
            links = f'<a{bt} href="{html.escape(of["qp"])}#page={page}" target="_blank" rel="noopener">{"Question paper p." if open_ else "Question (p."}{page}{"" if open_ else ")"}</a>'
            if of["ms"]:
                links += f' <a{bt} href="{html.escape(of["ms"])}#page={ms_page}" target="_blank" rel="noopener">{"Mark scheme PDF" if open_ else "Mark scheme"}</a>'
            kind = ("Essay" if essay else (f"Question {qn}" if open_ else f"Q{qn}"))
            ser = f'{_old_series(of["series"])} &middot; {of["unit"]} <span class="oldtag">old spec</span>'
            old.append(((int(of["series"][3:]), of["series"][:3] == "JUN", of["unit"], qn),
                        real_card(f'L-{of["unit"]}-{of["series"]}-{qn:02d}', "old", ser, kind, marks, title, links, root) if open_ else
                        f'<div class="row old"><span class="ser">{ser}</span><span class="qn">{kind} &middot; {marks} marks</span><span class="t">{html.escape(title)}</span>{links}</div>'))
    old.sort(key=lambda r: r[0], reverse=True)
    return [r[2] for r in rows] + [r[1] for r in old]


def _old_series(s):
    return {"JAN": "January", "JUN": "June"}.get(s[:3], s[:3]) + " 20" + s[3:]


def old_total():
    return sum(len(v) for v in OLD_INDEX.values())


def official_counts():
    c = {}
    for entries in OFFICIAL_INDEX.values():
        for qn, page, marks, sub, title in entries:
            c[sub] = c.get(sub, 0) + 1
    for entries in OLD_INDEX.values():
        for e in entries:
            c[e[3]] = c.get(e[3], 0) + 1
    return c


BUILDER_JS = r"""
(function(){
const LS=window.ES.LS,SV=window.ES.SV;const $=s=>document.querySelector(s);
const TREE=window.QTREE,BANK=window.QBANK,REAL=window.QOFFICIAL;
const cfg=Object.assign({subs:[],marks:70,mix:50,essay:false,old:true},LS('envsci.builder')||{});
const picker=$('#bPick');

/* ---- topic / subtopic picker ---- */
const realCount={};REAL.forEach(r=>realCount[r.sub]=(realCount[r.sub]||0)+1);
const oldCount={};REAL.forEach(r=>{if(r.old)oldCount[r.sub]=(oldCount[r.sub]||0)+1;});
const genCount={};BANK.forEach(q=>genCount[q.sub]=(genCount[q.sub]||0)+1);
TREE.forEach(t=>{
  const card=document.createElement('div');card.className='tcard';
  card.innerHTML='<label class="th"><input type="checkbox" data-topic="'+t.slug+'"> <b>'+t.spec+'</b> '+t.name+
    ' <span class="pn">Paper '+t.papers.join(' &amp; ')+'</span></label><div class="subs"></div>';
  const box=card.querySelector('.subs');
  t.subs.forEach(sb=>{
    const g=genCount[sb.slug]||0,r=realCount[sb.slug]||0;
    const l=document.createElement('label');l.className='sub';
    l.innerHTML='<input type="checkbox" data-sub="'+sb.slug+'"> '+sb.name+
      ' <span class="cnt">'+sb.spec+' &middot; '+g+' generated &middot; '+r+' real'+(oldCount[sb.slug]?' ('+oldCount[sb.slug]+' old spec)':'')+'</span>';
    box.appendChild(l);
  });
  picker.appendChild(card);
});
const subBoxes=[...picker.querySelectorAll('[data-sub]')],topBoxes=[...picker.querySelectorAll('[data-topic]')];
function subsOf(slug){const t=TREE.find(x=>x.slug===slug);return t?t.subs.map(s=>s.slug):[];}
function syncTopics(){topBoxes.forEach(tb=>{const ss=subsOf(tb.dataset.topic).map(sl=>subBoxes.find(b=>b.dataset.sub===sl));
  const on=ss.filter(b=>b.checked).length;tb.checked=on===ss.length;tb.indeterminate=on>0&&on<ss.length;});}
topBoxes.forEach(tb=>tb.onchange=()=>{subsOf(tb.dataset.topic).forEach(sl=>{const b=subBoxes.find(x=>x.dataset.sub===sl);if(b)b.checked=tb.checked;});save();paint();});
subBoxes.forEach(b=>b.onchange=()=>{syncTopics();save();paint();});
$('#bAll').onclick=()=>{subBoxes.forEach(b=>b.checked=true);syncTopics();save();paint();};
$('#bNone').onclick=()=>{subBoxes.forEach(b=>b.checked=false);syncTopics();save();paint();};

/* ---- controls ---- */
const marksIn=$('#bMarks'),mixIn=$('#bMix'),essayIn=$('#bEssay'),oldIn=$('#bOld');
marksIn.value=cfg.marks;mixIn.value=cfg.mix;essayIn.checked=!!cfg.essay;oldIn.checked=cfg.old!==false;
const realOk=q=>(essayIn.checked||!q.essay)&&(oldIn.checked||!q.old);
cfg.subs.forEach(sl=>{const b=subBoxes.find(x=>x.dataset.sub===sl);if(b)b.checked=true;});
syncTopics();
function chosen(){return subBoxes.filter(b=>b.checked).map(b=>b.dataset.sub);}
function save(){cfg.subs=chosen();cfg.marks=+marksIn.value||70;cfg.mix=+mixIn.value;cfg.essay=essayIn.checked;cfg.old=oldIn.checked;SV('envsci.builder',cfg);}
[marksIn,mixIn,essayIn,oldIn].forEach(el=>el.addEventListener('input',()=>{save();paint();}));
function paint(){
  const subs=chosen();const g=BANK.filter(q=>subs.includes(q.sub)),r=REAL.filter(q=>subs.includes(q.sub)&&realOk(q));
  const gm=g.reduce((a,q)=>a+q.marks,0),rm=r.reduce((a,q)=>a+q.marks,0);
  $('#bAvail').innerHTML=subs.length?('<b>'+subs.length+'</b> subtopic'+(subs.length===1?'':'s')+' selected &middot; '+
     g.length+' generated questions ('+gm+' marks) &middot; '+r.length+' real AQA questions ('+rm+' marks) to choose from')
    :'<span class="warn">Choose at least one topic or subtopic above.</span>';
  const t=+marksIn.value||0;$('#bTime').textContent=t?Math.round(t*1.5)+' min at exam pace':'';
  $('#bMixL').textContent=mixIn.value+'% real / '+(100-mixIn.value)+'% generated';
  $('#bGo').disabled=!subs.length;
}

/* ---- choosing questions to hit a mark target ---- */
function shuffle(a){for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function selectTo(pool,target){
  if(!pool.length||target<=0)return [];
  let best=null;
  for(let attempt=0;attempt<400;attempt++){
    const cand=shuffle(pool.slice()),out=[],used={};let got=0;
    for(const q of cand){
      if(got>=target)break;
      if(q.marks>target-got)continue;
      if(used[q.sub]&&Object.keys(used).length<new Set(cand.map(x=>x.sub)).size)continue;
      out.push(q);used[q.sub]=1;got+=q.marks;
    }
    for(const q of cand){                       /* second pass: allow a repeated subtopic */
      if(got>=target)break;
      if(out.includes(q)||q.marks>target-got)continue;
      out.push(q);got+=q.marks;
    }
    const score=[Math.abs(target-got),out.length-Object.keys(used).length];
    if(!best||score[0]<best.score[0]||(score[0]===best.score[0]&&score[1]<best.score[1]))best={out:out,got:got,score:score};
    if(best.score[0]===0&&best.score[1]===0)break;
  }
  return best.out;
}

/* ---- build ---- */
function build(){
  save();
  const subs=chosen();if(!subs.length)return;
  const target=Math.max(5,+marksIn.value||70);
  const realPool=REAL.filter(q=>subs.includes(q.sub)&&realOk(q));
  const genPool=BANK.filter(q=>subs.includes(q.sub)&&(essayIn.checked||q.marks<25));
  let tReal=Math.round(target*(+mixIn.value)/100/5)*5;
  let tGen=target-tReal;
  let A=selectTo(realPool,tReal),B=selectTo(genPool,tGen);
  const aM=A.reduce((a,q)=>a+q.marks,0);
  if(aM<tReal){B=selectTo(genPool,target-aM);}      /* not enough real questions: top up from the bank */
  const bM=B.reduce((a,q)=>a+q.marks,0);
  if(bM<target-aM){A=selectTo(realPool,target-bM);} /* and the other way round */
  render(A,B,target,subs);
}
function titleFor(subs){
  const tops=TREE.filter(t=>t.subs.some(s=>subs.includes(s.slug)));
  const whole=tops.filter(t=>t.subs.every(s=>subs.includes(s.slug)));
  if(whole.length===tops.length&&tops.length)return tops.map(t=>t.spec+' '+t.name).join(' + ');
  const names=[];TREE.forEach(t=>t.subs.forEach(s=>{if(subs.includes(s.slug))names.push(s.name);}));
  return names.length<=3?names.join(' + '):names.length+' subtopics from '+tops.map(t=>t.spec).join(', ');
}
function partMarks(mp){const m=/(\d+)\s*mark/.exec(mp.querySelector('.mtot').textContent);return m?+m[1]:0;}
function num2(n){return String(n).padStart(2,'0');}
function boxNum(t){return '<span class="qbox">'+[...String(t)].map(c=>c==='.'?'<span class="dot">.</span>':'<span>'+c+'</span>').join('')+'</span>';}
function answerLines(marks,kind){
  let n=kind==='essay'?30:(kind==='level'?16:Math.max(2,marks*2));
  if(kind==='calc')n=Math.max(3,marks+2);
  let h='<div class="alines">';for(let i=0;i<n;i++)h+='<div class="aline"></div>';return h+'</div>';
}

/* ---- printable question paper / mark scheme (browser "Save as PDF") ---- */
let PAPER=null;
function cover(kind,tot,subs,A,B){
  const mins=Math.round(tot*1.5);
  return '<div class="pcover"><div class="pc-top">A-level</div><h1>ENVIRONMENTAL SCIENCE</h1>'+
    '<div class="pc-sub">'+(kind==='ms'?'Mark scheme':'Question paper')+' &middot; built from the specification topics below</div>'+
    '<div class="pc-topics">'+titleFor(subs)+'</div>'+
    '<table class="pc-info"><tr><th>Time allowed</th><td>'+mins+' minutes (exam pace of 1.5 minutes per mark)</td></tr>'+
    '<tr><th>Maximum mark</th><td>'+tot+'</td></tr>'+
    '<tr><th>Section A</th><td>Questions 01 to '+num2(A.length)+' &middot; '+A.reduce((a,q)=>a+q.marks,0)+' marks &middot; questions from the published AQA papers</td></tr>'+
    '<tr><th>Section B</th><td>Question'+(B.length===1?' ':'s ')+num2(A.length+1)+(B.length>1?' to '+num2(A.length+B.length):'')+' &middot; '+
      B.reduce((a,q)=>a+q.marks,0)+' marks &middot; practice questions written to the specification</td></tr></table>'+
    (kind==='ms'?'<div class="pc-note"><b>Mark schemes</b> for Section A are AQA\'s own, reproduced from the published mark schemes. Section B schemes are printed in full below.</div>'
                :'<div class="pc-note"><b>Instructions:</b> answer all questions in the spaces provided. Show your working in calculations. The marks for each question are shown in brackets.<br>'+
                 '<b>Section A</b> questions are reproduced from the published AQA papers.</div>')+
    '<div class="pc-name"><span>Name</span><span>Date</span></div></div>';
}
function sectionAPrint(kind,A,start){
  if(!A.length)return '';
  let h='<h2 class="psec">Section A &middot; Questions from the published AQA papers</h2>';
  A.forEach((q,i)=>{
    const n=num2(i+1);
    h+='<div class="pq"><div class="pqh">'+boxNum(n)+'<div class="pqt"><b>'+q.series+' &middot; Paper '+q.paper+' &middot; '+
       (q.essay?'Essay':'Question '+q.qn)+'</b><br>'+q.title+' <i>('+q.subname+')</i><br>'+
       (q.img?'':'<span class="popen">Open <b>'+q.f+'</b> at page '+q.pg+'</span>')+
       (kind==='ms'&&q.ms&&!q.mi?'<br><span class="popen">Mark scheme: <b>'+q.ms+'</b></span>':'')+
       '</div><div class="pmk">['+q.marks+' marks]</div></div>'+
       (kind==='ms'?(q.mi?'<div class="pimg"><img src="past/'+q.mi+'" alt=""></div>':'')
                   :(q.img?'<div class="pimg"><img src="past/'+q.img+'" alt=""></div>':'')+answerLines(q.marks,q.essay?'essay':''))+'</div>';
  });
  return h;
}
function sectionBPrint(kind,B,start){
  if(!B.length)return '';
  let h='<h2 class="psec">Section B &middot; Practice questions</h2>';
  const cards=[...document.querySelectorAll('#bOut .bsec .q:not(.past)')];
  B.forEach((q,i)=>{
    const card=cards[i];if(!card)return;
    const n=num2(start+i+1);
    const clone=card.cloneNode(true);
    clone.querySelectorAll('.st,.aw,.mshelp,.qh .meta,.bans').forEach(e=>e.remove());
    const ms=clone.querySelector('details.ms');
    let msHtml='';
    if(ms){msHtml=ms.innerHTML.replace(/<summary[\s\S]*?<\/summary>/,'');ms.remove();}
    if(kind==='ms'){
      h+='<div class="pq pms"><div class="pqh">'+boxNum(n)+'<div class="pqt"><b>'+
         (clone.querySelector('.qh .num')?clone.querySelector('.qh .num').textContent.replace(/^Question\s*/,'Question '):'Question '+n)+
         '</b></div><div class="pmk">['+q.marks+' marks]</div></div><div class="pmsb">'+msHtml+'</div></div>';
      return;
    }
    const intro=[...clone.children].filter(e=>e.tagName==='P'||e.classList.contains('cap')||e.tagName==='TABLE'||e.tagName==='SVG'||e.classList.contains('chart'));
    let body='';intro.forEach(e=>body+=e.outerHTML);
    let parts='';
    clone.querySelectorAll('.part').forEach(p=>{
      const lab=p.querySelector('.pn')?p.querySelector('.pn').textContent:'';
      const mk=p.querySelector('.marks')?p.querySelector('.marks').textContent:'';
      const mm=/(\d+)/.exec(mk);const marks=mm?+mm[1]:2;
      const c=p.cloneNode(true);c.querySelectorAll('.pn,.marks').forEach(e=>e.remove());
      const kindP=/calculate/i.test(c.textContent)?'calc':(marks===9?'level':'');
      parts+='<div class="ppart"><div class="pqh">'+boxNum(lab)+'<div class="pqt">'+c.innerHTML+'</div>'+
             '<div class="pmk">['+marks+' mark'+(marks===1?'':'s')+']</div></div>'+answerLines(marks,kindP)+'</div>';
    });
    /* a question with no stem starts straight at 0n.1, as the real papers do */
    h+='<div class="pq">'+(body.trim()?'<div class="pqh pqtop">'+boxNum(n)+'<div class="pqt">'+body+'</div></div>':'')+parts+'</div>';
  });
  return h;
}
function exportPaper(kind){
  if(!PAPER)return;
  const {A,B,tot,subs}=PAPER;
  document.getElementById('bPrint')&&document.getElementById('bPrint').remove();
  const d=document.createElement('div');d.id='bPrint';d.className='pdfdoc';
  d.innerHTML='<div class="pdfbar noprint"><b>'+(kind==='ms'?'Mark scheme':'Question paper')+' preview</b>'+
    '<span>Choose <i>Save as PDF</i> as the printer, and turn off headers and footers for a clean paper.</span>'+
    '<button type="button" class="primary" id="bDoPrint">Save as PDF</button><button type="button" id="bBack">Back to the builder</button></div>'+
    cover(kind,tot,subs,A,B)+sectionAPrint(kind,A,0)+sectionBPrint(kind,B,A.length)+
    '<div class="pend">END OF '+(kind==='ms'?'MARK SCHEME':'QUESTIONS')+'</div>';
  document.body.appendChild(d);
  document.body.classList.add('pdfmode');
  window.scrollTo(0,0);
  const done=()=>{document.body.classList.remove('pdfmode');const e=document.getElementById('bPrint');if(e)e.remove();window.removeEventListener('afterprint',done);};
  d.querySelector('#bBack').onclick=done;
  d.querySelector('#bDoPrint').onclick=()=>window.print();
  window.addEventListener('afterprint',done);
  setTimeout(()=>window.print(),80);
}
function render(A,B,target,subs){
  const aM=A.reduce((a,q)=>a+q.marks,0),bM=B.reduce((a,q)=>a+q.marks,0),tot=aM+bM;
  const out=$('#bOut');out.innerHTML='';
  const head=document.createElement('div');head.className='bpaper-head';
  head.innerHTML='<h2>'+titleFor(subs)+'</h2><p class="meta"><b>'+tot+' marks</b> &middot; suggested time '+Math.round(tot*1.5)+
    ' minutes &middot; Section A '+aM+' marks from real AQA papers, Section B '+bM+' marks from the practice bank'+
    (tot!==target?' <span class="warn">(asked for '+target+'; '+tot+' is the closest the selected topics allow)</span>':'')+
    '</p><div class="tools noprint"><span class="time" id="bClock">0:00:00</span><button type="button" class="primary" id="bStart">Start</button>'+
    '<button type="button" id="bReset">Reset timer</button><span class="score">Score <b id="bScoreN">0</b>/'+tot+
    ' <span class="pct" id="bScoreP">0%</span></span><button type="button" data-reveal="1">Show all mark schemes</button>'+
    '<label class="modew" title="Have Claude (AI) mark your typed answers against the mark scheme, using your own Anthropic API key"><input type="checkbox" class="modeA"> Auto-mark (AI)</label>'+
    '<button type="button" class="primary" id="bPdfQ">Question paper (PDF)</button>'+
    '<button type="button" id="bPdfM">Mark scheme (PDF)</button></div>';
  out.appendChild(head);

  const secA=document.createElement('section');secA.className='bsec';
  secA.innerHTML='<h3>Section A &middot; Real AQA questions <span class="m">'+aM+' marks</span></h3>'+
    (A.length?'<p class="sub">Straight from the published papers, shown open so you can answer them here. Type your answer in the box under each question, '+
               'open its mark scheme when you are done, then enter the marks you award yourself. The official PDFs are linked if you would rather see the whole paper.</p>'
             :'<p class="sub empty">No real AQA questions have been set on the subtopics you chose, so the whole paper is from the practice bank.</p>');
  const rl=document.createElement('div');rl.className='real';
  const ans=LS('envsci.answers')||{};
  A.forEach((q,i)=>{
    const d=document.createElement('article');d.className='q past '+(q.old?'old':'p'+q.paper);d.dataset.rid='R-'+q.rid;
    const qp=q.u||'official/'+q.f+'#page='+q.pg,mp=q.mu||(q.ms?'official/'+q.ms:'');
    const kind=q.essay?'Essay':'Question '+q.qn;
    d.innerHTML='<div class="qh"><div><span class="num">Question '+boxNum(num2(i+1))+'</span> <span class="meta">'+q.series+(q.old?'':' &middot; Paper '+q.paper)+
        ' &middot; '+kind+' &middot; '+q.marks+' marks</span></div></div>'+
      '<div class="ptitle">'+(q.title&&q.title!==q.sub?q.title+' <i>('+q.subname+')</i>':q.subname)+'</div>'+
      (q.img?'<div class="crop"><img src="past/'+q.img+'" alt="'+q.series+', '+kind+'" loading="lazy"></div>'
            :'<p class="sub">This question is not available as an image yet - open it in the question paper below.</p>')+
      '<div class="bans"><textarea class="wa bwa" placeholder="Write your answer here, then open the mark scheme to check it..."></textarea></div>'+
      '<div class="acts">'+(q.mi?'<button type="button" class="btn sm showms">Mark scheme</button>':'')+
      '<a class="btn ghost sm" href="'+qp+'" target="_blank" rel="noopener">Question paper PDF (p.'+q.pg+')</a>'+
      (mp?'<a class="btn ghost sm" href="'+mp+'" target="_blank" rel="noopener">Mark scheme PDF</a>':'')+
      '<label class="aw">Marks awarded <input class="bscore" type="number" min="0" max="'+q.marks+'" step="1"> / '+q.marks+'</label></div>'+
      (q.mi?'<div class="msimg crop" hidden><img data-src="past/'+q.mi+'" alt="Mark scheme for '+q.series+', '+kind+'"></div>':'');
    const ta=d.querySelector('textarea'),k='R-'+q.rid;ta.value=ans[k]||'';
    ta.addEventListener('input',()=>{const a=LS('envsci.answers')||{};a[k]=ta.value;SV('envsci.answers',a);});
    rl.appendChild(d);
  });
  if(A.length)secA.appendChild(rl);
  out.appendChild(secA);

  const secB=document.createElement('section');secB.className='bsec';
  secB.innerHTML='<h3>Section B &middot; Practice questions <span class="m">'+bM+' marks</span></h3>'+
    (B.length?'<p class="sub">Written to the specification from the textbook, with full mark schemes. Answer each part in its box, then open the mark scheme and enter the marks you award yourself.</p>'
             :'<p class="sub empty">You asked for real AQA questions only, so this section is empty. Move the mix slider left to add practice questions with mark schemes.</p>');
  out.appendChild(secB);
  B.forEach((q,i)=>{
    const w=document.createElement('div');w.innerHTML=q.html;const card=w.firstElementChild;
    const nn=num2(A.length+i+1);   /* numbering runs on from Section A, as on a real paper */
    const num=card.querySelector('.num');if(num)num.innerHTML='Question '+boxNum(nn);
    card.querySelectorAll('.pn,.mspart .msh b').forEach(el=>el.textContent=el.textContent.replace(/^\d+/,nn));
    const lnk=card.querySelector('[data-copy]');if(lnk)lnk.remove();
    card.dataset.status=(window.ES.prog()[q.id]||0);
    card.querySelectorAll('.mspart').forEach(mp=>{
      const n=partMarks(mp);if(!n)return;
      const aw=document.createElement('div');aw.className='aw';
      aw.innerHTML='<label>Marks awarded <input class="aw-in bscore" type="number" min="0" max="'+n+'" step="1"></label> / '+n;
      mp.appendChild(aw);
    });
    secB.appendChild(card);
    if(!document.body.classList.contains('wmode'))card.querySelectorAll('.part').forEach((part,j)=>{
      const w=document.createElement('div');w.className='bans';const t=document.createElement('textarea');t.className='wa bwa';
      t.placeholder='Write your answer here...';const k=q.id+'.'+(j+1);t.value=ans[k]||'';
      t.addEventListener('input',()=>{const a=LS('envsci.answers')||{};a[k]=t.value;SV('envsci.answers',a);});
      w.appendChild(t);part.after(w);});
  });
  if(window.ES.applyMode)window.ES.applyMode();

  /* score */
  const sN=document.getElementById('bScoreN'),sP=document.getElementById('bScoreP');
  function total(){let t=0;out.querySelectorAll('.bscore').forEach(i=>t+=Math.max(0,Math.min(+i.max,+i.value||0)));return t;}
  out.addEventListener('input',e=>{if(!e.target.classList.contains('bscore'))return;
    sN.textContent=total();sP.textContent=tot?Math.round(100*total()/tot)+'%':'0%';});

  /* PDF export: the browser's own "Save as PDF" on a paper laid out like a real one */
  PAPER={A:A,B:B,tot:tot,subs:subs};
  document.getElementById('bPdfQ').onclick=()=>exportPaper('qp');
  document.getElementById('bPdfM').onclick=()=>exportPaper('ms');
  head.querySelectorAll('[data-reveal]').forEach(b=>b.onclick=()=>{const open=b.dataset.reveal==='1';
    out.querySelectorAll('details.ms').forEach(d=>d.open=open);
    out.querySelectorAll('.q.past').forEach(p=>{const box=p.querySelector('.msimg'),sb=p.querySelector('.showms');if(!box)return;
      const im=box.querySelector('img[data-src]');if(im&&open){im.src=im.dataset.src;im.removeAttribute('data-src');}
      box.hidden=!open;if(sb){sb.textContent=open?'Hide mark scheme':'Mark scheme';sb.classList.toggle('on',open);}});
    b.dataset.reveal=open?'0':'1';
    b.textContent=open?'Hide all mark schemes':'Show all mark schemes';});

  /* timer */
  let secs=Math.round(tot*1.5)*60,running=false,at=0;
  const disp=document.getElementById('bClock'),btn=document.getElementById('bStart');
  const left=()=>running?Math.max(0,secs-Math.floor((Date.now()-at)/1000)):secs;
  const fmt=s=>Math.floor(s/3600)+':'+String(Math.floor(s%3600/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');
  function tick(){const l=left();disp.textContent=fmt(l);disp.classList.toggle('low',l<5*60);
    btn.textContent=running?'Pause':(l===Math.round(tot*1.5)*60?'Start':'Resume');if(running&&l===0){running=false;secs=0;}}
  btn.onclick=()=>{if(running){secs=left();running=false;}else{if(secs===0)return;running=true;at=Date.now();}tick();};
  document.getElementById('bReset').onclick=()=>{secs=Math.round(tot*1.5)*60;running=false;tick();};
  tick();setInterval(tick,1000);
  if(window.ES.paint)window.ES.paint();
  out.scrollIntoView({behavior:'smooth',block:'start'});
}
$('#bGo').onclick=build;
paint();
})();
"""


def builder_page():
    body = [hero("Build your own paper", "Pick the topics you want to revise, set a mark total, and get a paper made for you: "
                 "<b>Section A</b> of real questions from the published AQA papers and <b>Section B</b> of practice questions with "
                 "full mark schemes. Nothing is fixed - shuffle it as often as you like, and your choices are remembered in this browser.")]
    body.append('<main><div class="wrap">')
    body.append('<div class="bctl noprint"><div class="brow"><div class="bfield"><label for="bMarks">Total marks</label>'
                '<input type="number" id="bMarks" min="5" max="200" step="5" value="70">'
                '<div class="presets">' + "".join(f'<button type="button" class="chip" data-m="{m}">{m}</button>' for m in (25, 40, 55, 70, 95)) +
                '</div><span class="hint" id="bTime"></span></div>'
                '<div class="bfield"><label for="bMix">Mix of questions</label>'
                '<input type="range" id="bMix" min="0" max="100" step="25" value="50">'
                '<span class="hint" id="bMixL"></span></div>'
                '<div class="bfield"><label>Options</label>'
                '<label class="opt"><input type="checkbox" id="bEssay"> Allow 25-mark essays</label>'
                '<label class="opt" title="Questions from the old AQA Environmental Studies papers (ENVS1-4, 2010-2016) that still fit the 7447 specification">'
                '<input type="checkbox" id="bOld" checked> Include old-spec papers</label>'
                '<button type="button" class="btn primary" id="bGo">Build the paper</button></div></div>'
                '<div class="bavail" id="bAvail"></div></div>')
    body.append('<div class="bpick noprint"><div class="bphead"><h2 class="sec" style="margin:0">Choose your topics</h2>'
                '<span><button type="button" class="chip" id="bAll">Select all</button> '
                '<button type="button" class="chip" id="bNone">Clear</button></span></div><div id="bPick" class="tgrid"></div></div>')
    body.append('<div id="bOut" class="bout"></div>')
    body.append("</div></main>")
    extra = ('<script src="qdata.js"></script><script>'
             "document.querySelectorAll('.presets .chip').forEach(b=>b.onclick=()=>{const i=document.getElementById('bMarks');"
             "i.value=b.dataset.m;i.dispatchEvent(new Event('input',{bubbles:true}));});"
             + BUILDER_JS + "</script>")
    return page("Build your own paper", "\n".join(body), active="builder.html", extra_js=extra)


def pastq_page():
    idx = subtopic_index()
    counts = official_counts()
    total = sum(len(v) for v in OFFICIAL_INDEX.values())
    oldn = old_total()
    body = [hero("Real AQA questions by topic", f"Every question from the {len(OFFICIAL_INDEX)} published AQA 7447 papers ({total} questions and essay titles), sorted by specification topic. Each link opens the official paper at the right page; the mark scheme link opens AQA's mark scheme for that paper. Use it to see how a topic is really examined, then compare with the practice sets." +
                 (f" Below the current questions on each subtopic are {oldn} questions from the older AQA Environmental Studies papers (ENVS1-4, 2010-2016) that still fit the specification, marked <span class=\"oldtag\">old spec</span>." if oldn else ""))]
    body.append('<main><div class="wrap">')
    body.append('<div class="jump noprint">' + "".join(f'<a href="#{t["slug"]}">{html.escape(t["name"])}</a>' for pno, paper in PAPERS.items() for t in paper["topics"] if not (pno == 2 and t["slug"] == "research")) + "</div>")
    seen = set()
    for pno, paper in PAPERS.items():
        for t in paper["topics"]:
            if t["slug"] in seen:
                continue
            seen.add(t["slug"])
            body.append(f'<h2 class="sec" id="{t["slug"]}">{html.escape(t["name"])}</h2>')
            for slug, name, spec, pages in t["subtopics"]:
                rows = official_rows(slug, root="")
                body.append(f'<h3 style="margin:16px 0 4px;color:var(--head)"><a href="subtopic/{slug}.html" style="text-decoration:none;color:inherit">{html.escape(name)}</a> <span style="font-size:.85rem;color:var(--stone);font-weight:400">spec {spec} &middot; {len(rows)} question{"s" if len(rows) != 1 else ""}</span></h3>')
                body.append('<div class="real">' + ("".join(rows) if rows else '<div class="row empty">Not yet examined in a published paper - a likely candidate for future series.</div>') + "</div>")
    body.append("</div></main>")
    return page("Real AQA questions by topic", "\n".join(body), active="official.html")


# ---------- revision planner ----------
PLANNER_JS = r"""
(function(){
const LS=window.ES.LS,SV=window.ES.SV,prog=window.ES.prog();const subs=window.PSUBS;
/* exam countdown */
const dIn=document.getElementById('examDate'),out=document.getElementById('countdown');
const saved=LS('envsci.examdate');if(saved)dIn.value=saved;
function cd(){if(!dIn.value){out.textContent='Set your first exam date to see the countdown.';return;}const d=Math.ceil((new Date(dIn.value)-new Date())/86400000);
  out.innerHTML=d<0?'Exam date has passed.':'<span class="big">'+d+'</span> day'+(d===1?'':'s')+' to go'+(d>0?' &middot; about '+Math.max(1,Math.round(d/7))+' week'+(Math.round(d/7)===1?'':'s'):'');}
dIn.onchange=()=>{SV('envsci.examdate',dIn.value);cd();};cd();
/* due for review */
const allIds=subs.flatMap(s=>s.ids);const due=allIds.filter(i=>prog[i]===2&&window.ES.isDue(i)).length,work=allIds.filter(i=>prog[i]===1).length;
document.getElementById('due').innerHTML=(due+work)?'<span class="big">'+(due+work)+'</span> to review today: '+work+' marked needs work, '+due+' secure questions due for a spaced review. <a class="btn" href="quickfire.html?due=1">Review now</a>':'<span class="big">0</span> due today - nothing is waiting for review.';
/* weakest subtopics */
const rows=subs.map(s=>{const ok=s.ids.filter(i=>prog[i]===2).length,wk=s.ids.filter(i=>prog[i]===1).length;return {...s,ok,wk,pct:s.ids.length?ok/s.ids.length:0};});
rows.sort((a,b)=>a.pct-b.pct||b.real-a.real);
document.getElementById('weak').innerHTML=rows.map(s=>'<tr><td><a href="subtopic/'+s.slug+'.html">'+s.name+'</a><br><span style="font-size:.8rem;color:var(--stone)">'+s.topic+' &middot; Paper '+s.papers.join(' & ')+'</span></td>'+
  '<td><div class="bar"><div class="ok" style="width:'+(100*s.ok/s.ids.length)+'%"></div><div class="wk" style="width:'+(100*s.wk/s.ids.length)+'%"></div></div><span style="font-size:.8rem;color:var(--stone)">'+s.ok+'/'+s.ids.length+' secure'+(s.wk?', '+s.wk+' to revisit':'')+'</span></td>'+
  '<td>'+s.real+'</td><td><a class="btn ghost" style="padding:4px 10px;font-size:.82rem" href="quickfire.html?sub='+s.slug+'">Practise</a></td></tr>').join('');
/* mock scores */
const sc=LS('envsci.scores')||{};const keys=Object.keys(sc).filter(k=>sc[k].total!==undefined).sort((a,b)=>(sc[b].when||0)-(sc[a].when||0));
const mock=document.getElementById('mocks');
if(!keys.length)mock.innerHTML='<p class="empty">No mock papers marked yet - open a paper from <a href="papers.html">Mock papers</a>, sit it with the timer and enter your marks.</p>';
else{const avg=p=>{const k=keys.filter(x=>x.startsWith('P'+p));return k.length?Math.round(100*k.reduce((a,x)=>a+sc[x].total/sc[x].max,0)/k.length):null;};
  mock.innerHTML='<p><b>Average:</b> Paper 1 '+(avg(1)===null?'&ndash;':avg(1)+'%')+' &middot; Paper 2 '+(avg(2)===null?'&ndash;':avg(2)+'%')+'</p><table class="list"><tr><th>Paper</th><th>Score</th><th>When</th></tr>'+
  keys.map(k=>{const s=sc[k];const pc=Math.round(100*s.total/s.max);return '<tr><td><a href="paper/'+k+'.html">'+k.replace('P','Paper ').replace('-Set',' - Set ')+'</a></td><td><b>'+s.total+'</b>/'+s.max+' ('+pc+'%)</td><td>'+(s.when?new Date(s.when).toLocaleDateString():'')+'</td></tr>';}).join('')+'</table>';}
/* suggestions */
const sug=document.getElementById('sug');const weakest=rows.filter(s=>s.pct<0.5).slice(0,3);
sug.innerHTML='<ol>'+(weakest.length?weakest.map(s=>'<li>Work through <a href="subtopic/'+s.slug+'.html">'+s.name+'</a>'+(s.real?' - examined '+s.real+' time'+(s.real===1?'':'s')+' in real papers':'')+'.</li>').join(''):'<li>Every subtopic is at least half secure - sit a full timed mock next.</li>')+
  '<li>Do a 15-minute <a href="quickfire.html">Quick-fire</a> session; questions you marked <i>needs work</i> come up three times as often.</li><li>Sit one full <a href="papers.html">mock paper</a> a week under timed conditions and enter your marks.</li></ol>';
})();
"""


def planner_page(sets_by_sub, counts_real):
    idx = subtopic_index()
    subs = [{"slug": slug, "name": idx[slug]["name"], "topic": idx[slug]["topic"], "papers": idx[slug]["papers"], "ids": [q.id for s in sets for q in s], "real": counts_real.get(slug, 0)}
            for slug, sets in sets_by_sub.items()]
    body = [hero("Revision planner", "Your weakest subtopics first, how often each has come up in real AQA papers, your mock-paper scores and a countdown to the exam. Everything here is built from the progress you mark on the site.")]
    body.append('<main><div class="wrap plan"><div class="grid3">'
                '<div class="card"><h3>Exam countdown</h3><p><label>First exam date <input type="date" id="examDate"></label></p><p id="countdown"></p></div>'
                '<div class="card"><h3>Spaced review</h3><p id="due"></p><p class="due">Secure questions come back after 1, 3, 7, 14 and 30 days; get them right each time and the gap grows.</p></div>'
                '<div class="card"><h3>What to do next</h3><div id="sug"></div></div></div>')
    body.append('<h2 class="sec">Subtopics, weakest first</h2><table class="list"><tr><th>Subtopic</th><th>Your progress</th><th>Times in real papers</th><th></th></tr><tbody id="weak"></tbody></table>')
    body.append('<h2 class="sec">Mock-paper scores</h2><div id="mocks"></div>')
    body.append("</div></main>")
    return page("Revision planner", "\n".join(body), active="planner.html", extra_js="<script>window.PSUBS=" + json.dumps(subs) + ";" + PLANNER_JS + "</script>")


# ---------- practice hub ----------
def practice_page(counts):
    modes = [
        ("&#9889;", "Quick-fire", "quickfire.html", "One random question at a time from the whole bank, filtered by paper, topic or marks. Questions you mark <i>needs work</i> come up three times as often, and secure questions return after 1, 3, 7, 14 and 30 days."),
        ("&#9998;", "Write-first mode", "quickfire.html", "Tick <b>Write-first mode</b> on any question page (quick-fire, subtopic pages, mock papers). Answer boxes appear under every part and the mark scheme stays hidden until you reveal it; then you self-mark against the point-by-point scheme and your status is set automatically."),
        ("&#128203;", "Definitions drill", "terms.html", f"Question 1 of every real paper is a 5-mark table of terms and definitions. Flashcards and a timed table test on {counts['terms']} key terms from every subtopic, with spaced repetition."),
        ("&#128290;", "Calculations", "calc.html", "Fresh numbers every time: percentage change, standard form, Lincoln index, energy ratios, Simpson's index, residence time, USLE, half-lives, decibels and more, each with worked solutions."),
        ("&#128214;", "Model answers", "essays.html", "Every 9-mark question has a Level 3 model answer beside a weaker one, with notes on what makes the difference - open <i>Model answers</i> inside its mark scheme. Two full Level 5 essays are in the essay bank."),
        ("&#128218;", "Revision notes", "notes.html", "Full notes for all 43 subtopics under the textbook's own headings with page references, redrawn diagrams, key numbers and a list of how each topic has been examined."),
        ("&#127891;", "Real questions by topic", "pastq.html", "All 132 questions from the published AQA papers indexed by subtopic, each linking to the official paper and mark scheme."),
        ("&#9986;", "Build your own paper", "builder.html", "Pick any combination of topics and a mark total and get a paper made for you, in two sections: real questions from the published AQA papers, and practice questions with full mark schemes. Shuffle it as often as you like."),
        ("&#9203;", "Timed mock papers", "papers.html", f"{counts['papers']} generated papers in exact AQA format with a 3-hour timer and a self-marking scorecard."),
    ]
    body = [hero("Practice modes", "Different ways to use the same question bank. Read-and-check is the default everywhere; the modes below are there when you want retrieval practice, drills or timed conditions.")]
    body.append('<main><div class="wrap">' + "".join(f'<a class="modecard" href="{h}" style="text-decoration:none;color:inherit"><div class="mi">{i}</div><div><h3>{t}</h3><p>{d}</p></div></a>' for i, t, h, d in modes) + "</div></main>")
    return page("Practice modes", "\n".join(body), active="practice.html")


# ---------- definitions drill ----------
TERMS_JS = r"""
(function(){
const T=window.TERMS,LS=window.ES.LS,SV=window.ES.SV,$=s=>document.querySelector(s);
const paperSel=$('#tPaper'),topicSel=$('#tTopic'),host=$('#tHost'),stat=$('#tStat');
window.QTOPICS.forEach(t=>{const o=document.createElement('option');o.value=t.slug;o.textContent='Paper '+t.paper+' \u00b7 '+t.name;topicSel.appendChild(o);});
const params=new URLSearchParams(location.search);if(params.get('topic'))topicSel.value=params.get('topic');
let box=LS('envsci.terms')||{};   /* key -> {lvl 0-4, due} */
const IVL=[0,1,3,7,14];
function pool(){return T.filter(t=>(paperSel.value==='any'||t.papers.includes(+paperSel.value))&&(topicSel.value==='any'||t.tslug===topicSel.value));}
function dueList(p){const now=Date.now();return p.filter(t=>{const b=box[t.key];return !b||b.due<=now;});}
function norm(s){return s.toLowerCase().replace(/\(.*?\)/g,'').replace(/[^a-z0-9 ]/g,' ').replace(/\s+/g,' ').trim();}
function match(typed,term){const a=norm(typed),b=norm(term);if(!a)return false;if(a===b)return true;const alts=term.split('/').map(norm);if(alts.some(x=>x&&x===a))return true;
  const kw=b.split(' ').filter(w=>w.length>3);return kw.length>0&&kw.every(w=>a.includes(w.slice(0,Math.max(4,w.length-2))));}
let mode='cards',cur=null,n=0,right=0,test=[];
function grade(t,ok){const b=box[t.key]||{lvl:0};b.lvl=ok?Math.min(4,b.lvl+1):0;b.due=Date.now()+IVL[b.lvl]*86400000;box[t.key]=b;SV('envsci.terms',box);}
function card(){const p=pool();let c=dueList(p);if(!c.length)c=p;if(!c.length){host.innerHTML='<p class="empty">No terms match.</p>';return;}
  cur=c[Math.floor(Math.random()*c.length)];n++;
  host.innerHTML='<div class="drill"><div class="src">'+cur.subname+' \u00b7 Paper '+cur.papers.join(' & ')+' \u00b7 Genn pp. '+cur.pages+'</div><div class="term">'+cur.term+'</div><div class="def" id="def" hidden>'+cur.def+'</div>'+
    '<div class="btns"><button type="button" class="btn" id="show">Show definition</button><span id="grade" hidden><button type="button" class="btn ghost" id="again">Again</button> <button type="button" class="btn" id="got">Got it</button></span></div></div>';
  $('#show').onclick=()=>{$('#def').hidden=false;$('#show').hidden=true;$('#grade').hidden=false;};
  $('#again').onclick=()=>{grade(cur,false);card();};$('#got').onclick=()=>{grade(cur,true);right++;card();};
  stat.textContent=n+' seen this session \u00b7 '+dueList(p).length+' due of '+p.length;}
function table(){const p=pool();if(p.length<5){host.innerHTML='<p class="empty">Not enough terms in this filter.</p>';return;}
  test=[...p].sort(()=>Math.random()-0.5).slice(0,5);
  host.innerHTML='<div class="drill"><p><b>Complete the table</b> - write the term that matches each definition (5 marks, as in Question 1 of the real papers).</p><table class="list">'+
    test.map((t,i)=>'<tr><td style="width:60%">'+t.def+'</td><td><input class="ans" data-i="'+i+'" placeholder="Term"></td></tr>').join('')+'</table><div class="btns"><button type="button" class="btn" id="check">Check answers</button></div><div id="tres"></div></div>';
  $('#check').onclick=()=>{let sc=0;host.querySelectorAll('input.ans').forEach(inp=>{const t=test[+inp.dataset.i];const ok=match(inp.value,t.term);if(ok)sc++;grade(t,ok);inp.style.borderColor=ok?'var(--ok)':'var(--bad)';inp.insertAdjacentHTML('afterend','<div class="fb '+(ok?'ok':'bad')+'">'+(ok?'\u2713 ':'\u2717 ')+t.term+'</div>');});
    $('#tres').innerHTML='<p class="fb '+(sc>=4?'ok':'bad')+'">'+sc+' / 5</p><button type="button" class="btn" id="again2">Another table</button>';$('#again2').onclick=table;$('#check').disabled=true;};}
document.querySelectorAll('[data-tmode]').forEach(b=>b.onclick=()=>{mode=b.dataset.tmode;document.querySelectorAll('[data-tmode]').forEach(x=>x.classList.toggle('on',x===b));mode==='cards'?card():table();});
[paperSel,topicSel].forEach(e=>e.onchange=()=>{mode==='cards'?card():table();});
document.addEventListener('keydown',e=>{if(mode!=='cards'||e.target.matches('input,textarea'))return;if(e.key===' '){e.preventDefault();const s=$('#show');if(s&&!s.hidden)s.click();}if(e.key==='1'){const a=$('#again');if(a&&!$('#grade').hidden)a.click();}if(e.key==='2'){const g=$('#got');if(g&&!$('#grade').hidden)g.click();}});
card();
})();
"""


def terms_page():
    idx = subtopic_index()
    rows = []
    for slug, items in TERMS.items():
        info = idx[slug]
        for term, d in items:
            rows.append({"key": f"{slug}|{term}", "term": term, "def": d, "sub": slug, "subname": info["name"], "tslug": info["topic_slug"], "papers": info["papers"], "pages": info["pages"]})
    topics = [{"slug": t["slug"], "name": t["name"], "paper": pno} for pno, paper in PAPERS.items() for t in paper["topics"]]
    body = [hero("Definitions drill", f"{len(rows)} key terms from every subtopic, defined from the textbook. Flashcards use spaced repetition (a term you get right comes back after 1, 3, 7 then 14 days); the table test copies Question 1 of the real papers.")]
    body.append('<main><div class="wrap"><div class="qf-controls">'
                '<button type="button" class="chip on" data-tmode="cards">Flashcards</button><button type="button" class="chip" data-tmode="table">Table test (5 marks)</button>'
                '<label>Paper <select id="tPaper"><option value="any">Both</option><option value="1">Paper 1</option><option value="2">Paper 2</option></select></label>'
                '<label>Topic <select id="tTopic"><option value="any">All topics</option></select></label><span class="kbd" id="tStat"></span></div>'
                '<p class="kbd">Flashcards: <kbd>space</kbd> show definition &middot; <kbd>1</kbd> again &middot; <kbd>2</kbd> got it</p><div id="tHost"></div></div></main>')
    return page("Definitions drill", "\n".join(body), active="practice.html",
                extra_js="<script>window.TERMS=" + json.dumps(rows, ensure_ascii=False) + ";window.QTOPICS=" + json.dumps(topics) + ";" + TERMS_JS + "</script>")


def terms_count():
    return sum(len(v) for v in TERMS.values())


# ---------- calculations drill ----------
CALC_JS = r"""
(function(){
const $=s=>document.querySelector(s);const R=(a,b)=>a+Math.random()*(b-a);const ri=(a,b)=>Math.floor(R(a,b+1));const r1=x=>Math.round(x*10)/10,r2=x=>Math.round(x*100)/100,sf3=x=>+x.toPrecision(3);
const G={
 pct:{name:'Percentage change',pages:'89-103',make(){const a=ri(280,330),b=a+ri(60,140);return {q:'Atmospheric CO<sub>2</sub> concentration rose from '+a+' ppm to '+b+' ppm. Calculate the percentage increase. Give your answer to one decimal place.',unit:'%',ans:r1((b-a)/a*100),tol:0.15,work:'Increase = '+b+' - '+a+' = '+(b-a)+' ppm\n% increase = '+(b-a)+' / '+a+' x 100 = '+r1((b-a)/a*100)+'%'};}},
 pctdec:{name:'Percentage decrease',pages:'275-277',make(){const a=ri(12,20),b=r1(R(1.5,4));return {q:'Mean blood lead concentration in children fell from '+a+' &micro;g dl<sup>-1</sup> to '+b+' &micro;g dl<sup>-1</sup> after lead was removed from petrol. Calculate the percentage decrease.',unit:'%',ans:r1((a-b)/a*100),tol:0.15,work:'Decrease = '+a+' - '+b+' = '+r1(a-b)+'\n% decrease = '+r1(a-b)+' / '+a+' x 100 = '+r1((a-b)/a*100)+'%'};}},
 sf:{name:'Standard form',pages:'148-151',make(){const gt=ri(600,900);return {q:'The atmosphere holds about '+gt+' Gt (gigatonnes) of carbon. 1 Gt = 10<sup>9</sup> tonnes. Give this mass in tonnes in standard form (enter as e.g. 7.5e11).',unit:'tonnes',ans:gt*1e9,tol:0.005,work:gt+' x 10^9 = '+(gt/100).toFixed(2)+' x 10^11 tonnes = '+sf3(gt*1e9).toExponential(2)};}},
 lincoln:{name:'Lincoln index',pages:'401-402',make(){const m=ri(20,60),c=ri(25,70),r=ri(4,Math.min(m,c)-2);return {q:'In a mark-release-recapture study '+m+' woodlice were caught, marked and released. Later '+c+' were caught, of which '+r+' were marked. Estimate the population size.',unit:'',ans:Math.round(m*c/r),tol:0.02,work:'N = (M x C) / R = ('+m+' x '+c+') / '+r+' = '+r1(m*c/r)+' \u2248 '+Math.round(m*c/r)};}},
 eratio:{name:'Energy ratio',pages:'325-326',make(){const inp=ri(8,40),out=r1(inp*R(0.2,4));return {q:'A farming system uses '+inp+' GJ ha<sup>-1</sup> of energy inputs and produces '+out+' GJ ha<sup>-1</sup> of food energy. Calculate the energy ratio to two decimal places.',unit:'',ans:r2(out/inp),tol:0.02,work:'Energy ratio = output / input = '+out+' / '+inp+' = '+r2(out/inp)+(out/inp<1?'\nLess than 1: more energy is put in than comes out (typical of intensive livestock systems)':'')};}},
 fcr:{name:'Food conversion ratio',pages:'326',make(){const feed=ri(40,200),gain=r1(feed/R(1.2,8));return {q:'Farmed fish were fed '+feed+' kg of feed and gained '+gain+' kg in mass. Calculate the food conversion ratio to one decimal place.',unit:'',ans:r1(feed/gain),tol:0.03,work:'FCR = feed mass / mass gained = '+feed+' / '+gain+' = '+r1(feed/gain)+'\n(the lower the FCR, the better the conversion)'};}},
 simpson:{name:"Simpson's index of diversity",pages:'402',make(){const ns=[ri(20,50),ri(10,40),ri(5,30),ri(2,20)];const N=ns.reduce((a,b)=>a+b,0);const sum=ns.reduce((a,n)=>a+n*(n-1),0);const D=N*(N-1)/sum;return {q:'A quadrat survey found four species with '+ns.join(', ')+' individuals (total N = '+N+'). Using D = N(N-1) / &Sigma;n(n-1), calculate Simpson\'s index of diversity to two decimal places.',unit:'',ans:r2(D),tol:0.02,work:'\u03a3n(n-1) = '+ns.map(n=>n+'x'+(n-1)).join(' + ')+' = '+sum+'\nN(N-1) = '+N+' x '+(N-1)+' = '+N*(N-1)+'\nD = '+N*(N-1)+' / '+sum+' = '+r2(D)};}},
 res:{name:'Residence time',pages:'116-117',make(){const vol=ri(8,20)*1000,flow=ri(300,600);return {q:'A lake holds '+vol+' x 10<sup>6</sup> m<sup>3</sup> of water and the river flowing out of it carries '+flow+' x 10<sup>6</sup> m<sup>3</sup> per year. Calculate the mean residence time of water in the lake to one decimal place.',unit:'years',ans:r1(vol/flow),tol:0.03,work:'Residence time = volume / flow rate = '+vol+' / '+flow+' = '+r1(vol/flow)+' years'};}},
 usle:{name:'Universal Soil Loss Equation',pages:'162-164',make(){const Rf=ri(80,300),K=r2(R(0.1,0.5)),LS_=r1(R(0.5,3)),C=r2(R(0.05,0.6)),P=[1,0.5,0.25][ri(0,2)];const A=Rf*K*LS_*C*P;return {q:'Use the USLE, A = R x K x LS x C x P, with R = '+Rf+', K = '+K+', LS = '+LS_+', C = '+C+' and P = '+P+'. Calculate the predicted soil loss A to one decimal place.',unit:'t ha<sup>-1</sup> yr<sup>-1</sup>',ans:r1(A),tol:0.03,work:'A = '+Rf+' x '+K+' x '+LS_+' x '+C+' x '+P+' = '+r1(A)+' t/ha/yr'+(P<1?'\n(P below 1 shows that contour ploughing / terracing reduces the loss)':'')};}},
 edens:{name:'Energy density',pages:'175-177',make(){const mass=ri(2,12),e=ri(60,500);return {q:'A '+mass+' kg sample of biomass fuel releases '+e+' MJ when burnt. Calculate its energy density in MJ kg<sup>-1</sup> to one decimal place.',unit:'MJ kg<sup>-1</sup>',ans:r1(e/mass),tol:0.03,work:'Energy density = energy / mass = '+e+' / '+mass+' = '+r1(e/mass)+' MJ/kg'};}},
 half:{name:'Radioactive half-life',pages:'296-299',make(){const n=ri(2,5),hl=[8,30,5.3,28][ri(0,3)],start=ri(200,900);return {q:'A sample contains '+start+' Bq of an isotope with a half-life of '+hl+' years. What activity remains after '+(n*hl)+' years?',unit:'Bq',ans:r1(start/Math.pow(2,n)),tol:0.03,work:(n*hl)+' / '+hl+' = '+n+' half-lives\nRemaining = '+start+' / 2^'+n+' = '+start+' / '+Math.pow(2,n)+' = '+r1(start/Math.pow(2,n))+' Bq'};}},
 db:{name:'Decibel scale',pages:'286-288',make(){const d=[10,20,30][ri(0,2)];const a=ri(50,80);return {q:'Road noise at a house is '+(a+d)+' dB. An acoustic barrier reduces it to '+a+' dB. By what factor has the sound intensity been reduced? (Every 10 dB is a factor of 10.)',unit:'times',ans:Math.pow(10,d/10),tol:0.01,work:'Reduction = '+d+' dB = '+(d/10)+' x 10 dB\nIntensity factor = 10^'+(d/10)+' = '+Math.pow(10,d/10)};}},
 eff:{name:'Efficiency',pages:'178-179',make(){const inp=ri(200,900),out=Math.round(inp*R(0.3,0.6));return {q:'A power station uses fuel with an energy content of '+inp+' MJ to generate '+out+' MJ of electricity. Calculate its efficiency to one decimal place.',unit:'%',ans:r1(out/inp*100),tol:0.15,work:'Efficiency = useful output / input x 100 = '+out+' / '+inp+' x 100 = '+r1(out/inp*100)+'%'};}},
 ap:{name:'Area : perimeter ratio',pages:'41-42',make(){const w=ri(40,120),h=ri(40,120);const ap=(w*h)/(2*(w+h));return {q:'A rectangular nature reserve is '+w+' m by '+h+' m. Calculate its area : perimeter ratio to one decimal place (as a value : 1).',unit:': 1',ans:r1(ap),tol:0.03,work:'Area = '+w+' x '+h+' = '+w*h+' m\u00b2\nPerimeter = 2 x ('+w+' + '+h+') = '+2*(w+h)+' m\nRatio = '+w*h+' / '+2*(w+h)+' = '+r1(ap)+' : 1\n(a larger ratio means less edge effect)'};}},
 growth:{name:'Population growth rate',pages:'78-80',make(){const b=ri(18,45),d=ri(5,20),pop=ri(2,9)*1000;return {q:'A population of '+pop+' has a birth rate of '+b+' per 1000 per year and a death rate of '+d+' per 1000 per year. Calculate the population after one year.',unit:'',ans:Math.round(pop*(1+(b-d)/1000)),tol:0.005,work:'Growth rate = '+b+' - '+d+' = '+(b-d)+' per 1000 = '+((b-d)/10)+'%\nIncrease = '+pop+' x '+(b-d)+'/1000 = '+pop*(b-d)/1000+'\nPopulation = '+Math.round(pop*(1+(b-d)/1000))};}},
 mean:{name:'Mean and standard deviation check',pages:'420',make(){const v=[ri(10,30),ri(10,30),ri(10,30),ri(10,30),ri(10,30)];const m=v.reduce((a,b)=>a+b,0)/5;return {q:'Five quadrats gave counts of '+v.join(', ')+'. Calculate the mean to one decimal place.',unit:'',ans:r1(m),tol:0.03,work:'Mean = ('+v.join(' + ')+') / 5 = '+v.reduce((a,b)=>a+b,0)+' / 5 = '+r1(m)};}},
};
const keys=Object.keys(G);const sel=$('#cType');keys.forEach(k=>{const o=document.createElement('option');o.value=k;o.textContent=G[k].name;sel.appendChild(o);});
const host=$('#cHost'),stat=$('#cStat');let cur=null,n=0,right=0,answered=0;let hist=window.ES.LS('envsci.calc')||{};
function next(){const k=sel.value==='any'?keys[Math.floor(Math.random()*keys.length)]:sel.value;cur=G[k].make();cur.k=k;n++;
  host.innerHTML='<div class="drill"><div class="src">'+G[k].name+' \u00b7 Genn pp. '+G[k].pages+'</div><p class="def">'+cur.q+'</p><div class="btns"><input class="ans" id="cAns" placeholder="Your answer" autocomplete="off"> <span>'+cur.unit+'</span></div><div class="btns"><button type="button" class="btn" id="cCheck">Check</button><button type="button" class="btn ghost" id="cShow">Show working</button><button type="button" class="btn ghost" id="cNext">Next &rarr;</button></div><div id="cFb"></div></div>';
  $('#cAns').focus();$('#cCheck').onclick=check;$('#cShow').onclick=()=>show(false);$('#cNext').onclick=next;$('#cAns').addEventListener('keydown',e=>{if(e.key==='Enter')check();});
  stat.textContent=right+' / '+answered+' correct this session';}
function show(ok){const fb=$('#cFb');fb.innerHTML=(ok===true?'<div class="fb ok">\u2713 Correct: '+cur.ans+' '+cur.unit+'</div>':ok===false?'<div class="fb bad">\u2717 Answer: '+cur.ans+' '+cur.unit+'</div>':'')+'<div class="work">'+cur.work+'</div>';}
function check(){const v=parseFloat(($('#cAns').value||'').replace(/,/g,'').replace(/x ?10\^/i,'e'));if(isNaN(v)){$('#cFb').innerHTML='<div class="fb bad">Enter a number</div>';return;}
  const ok=Math.abs(v-cur.ans)<=Math.max(Math.abs(cur.ans)*cur.tol,0.051);if(ok)right++;answered++;const h=hist[cur.k]||{n:0,ok:0};h.n++;if(ok)h.ok++;hist[cur.k]=h;window.ES.SV('envsci.calc',hist);show(ok);$('#cCheck').disabled=true;stat.textContent=right+' / '+answered+' correct this session';
  $('#cHist').innerHTML=keys.filter(k=>hist[k]).map(k=>G[k].name+': '+hist[k].ok+'/'+hist[k].n).join(' \u00b7 ');}
sel.onchange=next;$('#cHist').innerHTML=keys.filter(k=>hist[k]).map(k=>G[k].name+': '+hist[k].ok+'/'+hist[k].n).join(' \u00b7 ');next();
})();
"""


def calc_page():
    body = [hero("Calculations", "The real papers are heavier on maths than most students expect. Every question here is generated with fresh numbers, so you can practise the method until the working is automatic. Answers are checked with a small tolerance; each shows the worked solution and the textbook pages the method comes from.")]
    body.append('<main><div class="wrap"><div class="qf-controls"><label>Type <select id="cType"><option value="any">Random mix</option></select></label><span class="kbd" id="cStat"></span></div>'
                '<p class="kbd">Type the answer and press <kbd>Enter</kbd>. Standard form can be entered as 7.5e11.</p><div id="cHost"></div><p class="kbd" id="cHist"></p></div></main>')
    return page("Calculations", "\n".join(body), active="practice.html", extra_js=f"<script>{CALC_JS}</script>")


# ---------- revision notes ----------
NOTES_ALL = {}   # filled by build.py from bank/notes_*.py


def notes_page(slug, note, sets):
    idx = subtopic_index()[slug]
    pno = idx["papers"][0]
    cls = f"p{pno}" if len(idx["papers"]) == 1 else ""
    nq = sum(len(s) for s in sets)
    real = official_counts().get(slug, 0)
    body = [hero(html.escape(idx["name"]), f'Revision notes &middot; {html.escape(idx["topic"])} &middot; AQA spec {html.escape(idx["spec"])} &middot; {html.escape(BOOK)}, pp. {html.escape(idx["pages"])}',
                 crumbs=[("../index.html", "Topics"), (f"../topic/{idx['topic_slug']}.html", idx["topic"]), ("../notes.html", "Notes"), (None, idx["name"])], cls=cls + " small",
                 pills=[" and ".join("Paper " + str(p) for p in idx["papers"]), f"{len(note['sections'])} sections", f"{len(note.get('diagrams', []))} diagram{'s' if len(note.get('diagrams', [])) != 1 else ''}"])]
    body.append('<main><div class="wrap notes">')
    body.append(f'<div class="summary">{note["summary"]}</div>')
    body.append('<div class="nlinks noprint">' + f'<a class="btn" href="../subtopic/{slug}.html">Practice questions ({nq})</a> <a class="btn ghost" href="../quickfire.html?sub={slug}">Quick-fire</a> '
                f'<a class="btn ghost" href="../terms.html?topic={idx["topic_slug"]}">Definitions drill</a> <a class="btn ghost" href="../pastq.html#{idx["topic_slug"]}">Real AQA questions ({real})</a> <button type="button" class="btn ghost" data-print="qp">Print notes</button></div>')
    body.append('<div class="toc noprint"><b>Contents:</b> ' + " ".join(f'<a href="#s{i}">{html.escape(h)}</a>' for i, (h, pg, _) in enumerate(note["sections"], 1)) +
                (' <a href="#deeper">Going deeper</a>' if note.get("deeper") else "") +
                (' <a href="#diagrams">Diagrams</a>' if note.get("diagrams") else "") + ' <a href="#numbers">Key numbers</a> <a href="#exam">How it is examined</a></div>')
    for i, (h, pg, content) in enumerate(note["sections"], 1):
        body.append(f'<h2 id="s{i}">{html.escape(h)} <span class="pg">Genn pp. {html.escape(pg)}</span></h2>{content}')
    if note.get("deeper"):
        body.append('<h2 id="deeper">Going deeper</h2><p class="deepintro">The mechanisms behind the summary above - these are what separate a Level 3 answer from a list of terms.</p>')
        for h, content in note["deeper"]:
            body.append(f'<details class="deep"><summary>{html.escape(h)}</summary><div class="deepb">{content}</div></details>')
    if note.get("diagrams"):
        body.append('<h2 id="diagrams">Diagrams</h2>')
        for d in note["diagrams"]:
            body.append(diagrams.render(d, svg_chart))
    if note.get("numbers"):
        body.append('<div class="nums" id="numbers"><h3>Key numbers and facts to remember</h3><ul>' + "".join(f"<li>{n}</li>" for n in note["numbers"]) + "</ul></div>")
    body.append('<div class="examh" id="exam"><h3>How this subtopic is examined</h3><ul>' + "".join(f"<li>{e}</li>" for e in note.get("exam", [])) + "</ul>")
    rows = official_rows(slug)
    if rows:
        body.append(f'<p><b>Real AQA questions on this subtopic ({len(rows)}):</b></p><div class="real">' + "".join(rows) + "</div>")
    body.append("</div>")
    body.append(f'<p class="note">These notes are written from {html.escape(BOOK)} - the page numbers on each heading are where to read the original. Diagrams are redrawn, not copied. AQA question references show where the topic has come up in real papers.</p>')
    body.append("</div></main>")
    return page(f"Notes: {idx['name']}", "\n".join(body), root="../", active="notes.html")


def notes_index_page(sets_by_sub):
    idx = subtopic_index()
    counts = official_counts()
    body = [hero("Revision notes", f"Everything you need to know for each subtopic, organised under the textbook's own headings with the page numbers to read alongside, plus diagrams, key numbers and how each topic is examined. {len(NOTES_ALL)} subtopics.")]
    body.append('<main><div class="wrap">')
    seen = set()
    for pno, paper in PAPERS.items():
        for t in paper["topics"]:
            if t["slug"] in seen:
                continue
            seen.add(t["slug"])
            body.append(f'<h2 class="sec">{html.escape(t["name"])} <span style="font-size:.85rem;color:var(--stone);font-weight:400">spec {t["spec"]} &middot; {"Paper " + str(pno) if t["slug"] != "research" else "both papers"}</span></h2><div class="notes-grid">')
            for slug, name, spec, pages in t["subtopics"]:
                n = NOTES_ALL.get(slug)
                if not n:
                    continue
                body.append(f'<a class="ncard" href="notes/{slug}.html"><b>{html.escape(name)}</b><span>Genn pp. {pages} &middot; {len(n["sections"])} sections &middot; {len(n.get("diagrams", []))} diagrams &middot; examined {counts.get(slug, 0)} times</span></a>')
            body.append("</div>")
    body.append("</div></main>")
    return page("Revision notes", "\n".join(body), active="notes.html")
