from ui import uri


def css() -> str:
    mk = lambda n: f"-webkit-mask-image:{uri(n)};mask-image:{uri(n)};-webkit-mask-size:contain;mask-size:contain;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat"
    return """<style>
@import url('https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=DM+Sans:wght@400;500;600;700&display=swap');
:root{--bg:#0E0E12;--panel:#17171E;--panel2:#1F1F28;--line:#2A2A35;--tx:#F3F3F6;--mut:#A4A4B4;--gold:#F5B335;--gold2:#FFD27A;
--ok:#4CC38A;--ok-bg:rgba(76,195,138,.14);--wr:#F5B335;--wr-bg:rgba(245,179,53,.14);--bad:#FF6B5E;--bad-bg:rgba(255,107,94,.14);--cy:#5CC8FF;
--disp:'Barlow Condensed','Arial Narrow',system-ui,sans-serif;--body:'DM Sans',system-ui,sans-serif}
html,body,.stApp,[data-testid="stAppViewContainer"],[data-testid="stMain"]{background:var(--bg)!important;color:var(--tx);font-family:var(--body)}
header[data-testid="stHeader"],[data-testid="stToolbar"],[data-testid="stDecoration"],footer,#MainMenu,section[data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"]{display:none!important}
[data-testid="stMain"] .block-container,[data-testid="stMainBlockContainer"]{max-width:1240px;margin:0 auto;padding:0 28px 64px!important}
[data-testid="stMarkdown"],[data-testid="stMarkdownContainer"]{margin-bottom:0!important}
[data-testid="stVerticalBlock"]{gap:1rem}
p{margin:0}
h1,h2,h3,h4{font-family:var(--disp)!important;letter-spacing:.01em;padding:0!important;margin:0}
.sec-h h3{font-size:34px!important;font-weight:700!important}.panel h3,.ringkas h3,.step h4{font-weight:700!important}
.ic{flex:none;display:inline-block;vertical-align:middle}
[data-testid="stMain"] [data-testid="stButton"],[data-testid="stMain"] [data-testid="stElementContainer"]:has([data-testid="stButton"]){width:100%}

/* header & menu */
.st-key-hdr{position:sticky;top:0;z-index:60;background:rgba(14,14,18,.94);backdrop-filter:blur(8px);margin:0 -28px;padding:0 28px;border-bottom:1px solid var(--line);height:68px;display:flex;align-items:center;width:calc(100% + 56px)!important;max-width:none}
.st-key-hdr>[data-testid="stHorizontalBlock"]{width:100%;align-items:center;flex-wrap:nowrap}
.wm{font:700 34px var(--disp);letter-spacing:.14em;color:var(--gold);line-height:1}
.wm small{display:block;font:500 11.5px var(--body);letter-spacing:.04em;color:var(--mut);margin-top:2px}
.st-key-nav [data-testid="stWidgetLabel"]{display:none}
.st-key-nav [role="radiogroup"]{display:flex;justify-content:flex-end;gap:6px}
.st-key-nav [role="radiogroup"]>div{display:block}
.st-key-nav [data-testid="stRadioOption"]{padding:8px 14px;margin:0;border-radius:8px;cursor:pointer;transition:background .15s,color .15s;border-bottom:2px solid transparent;border-radius:6px 6px 0 0}
.st-key-nav [data-testid="stRadioOption"]>div>div:first-child{display:none!important}
.st-key-nav p{font:600 15.5px var(--body);color:var(--mut);white-space:nowrap}
.st-key-nav [data-testid="stRadioOption"]:hover p{color:var(--tx)}
.st-key-nav [data-testid="stRadioOption"]:has(input:checked){border-bottom-color:var(--gold)}
.st-key-nav [data-testid="stRadioOption"]:has(input:checked) p{color:var(--gold)}

/* judul halaman */
.pt-h{padding:40px 0 10px;text-align:center}
.pt-h h1{font:700 52px/1 var(--disp);letter-spacing:.01em}
.pt-h p{color:var(--mut);font-size:16px;margin:8px auto 0;max-width:640px}

/* hero film */
.feat{position:relative;border-radius:16px;overflow:hidden;min-height:420px;cursor:pointer;margin-top:26px;border:1px solid var(--line);animation:rise .45s ease both}

.feat .slide{position:absolute;inset:0;padding:36px 44px 56px;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;opacity:0;transform:scale(1.04);transition:opacity .9s ease,transform 1.6s ease;pointer-events:none}
.feat .slide.on{opacity:1;transform:none;z-index:1;pointer-events:auto}
.feat .slide::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,14,18,.92) 0%,rgba(14,14,18,.55) 55%,rgba(14,14,18,.15) 100%);pointer-events:none}
.feat .slide>*{position:relative;z-index:2}
.feat .dots{position:absolute;right:30px;bottom:26px;z-index:5;display:flex;gap:10px}
.feat .dots i{width:10px;height:10px;border-radius:99px;background:rgba(255,255,255,.35);cursor:pointer;transition:width .3s,background .3s;display:block}
.feat .dots i.on{width:30px;background:var(--gold)}
.st-key-hero [data-testid="stElementContainer"]:has(button){display:none}
.feat .lab{font:600 13px var(--body);letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
.feat h2{font:700 64px/1 var(--disp);margin:8px 0 10px;max-width:820px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.feat{user-select:none;-webkit-user-select:none}
.feat .meta{color:#D6D6E0;font-size:15px;display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.feat .big{margin-top:22px;display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.feat .big b{font:700 46px var(--disp);color:var(--gold2)}.feat .big span{color:#D6D6E0;font-size:15px}
.feat .go{display:inline-block;margin-top:16px;background:var(--gold);color:#1A1200;font-weight:700;padding:11px 22px;border-radius:8px;font-size:15px;width:fit-content}
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}

/* angka ringkas */
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border:1px solid var(--line);border-radius:14px;background:var(--panel);margin-top:2px}
.stat{padding:20px 24px;border-right:1px solid var(--line)}
.stat:last-child{border-right:0}
.stat b{font:700 40px/1 var(--disp);display:block;letter-spacing:.01em}
.stat span{color:var(--mut);font-size:13.5px;display:block;margin-top:6px}
.stat.cek b{color:var(--gold)}
[class*="st-key-klik_"]{position:relative}
[class*="st-key-klik_"] [data-testid="stElementContainer"]:has(button){position:absolute;inset:0;z-index:3;margin:0!important;width:100%!important}
[class*="st-key-klik_"] button{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:pointer;border-radius:14px}
[class*="st-key-klik_"]:has(button:focus-visible){outline:2px solid var(--gold);outline-offset:3px;border-radius:14px}

/* bagian */
.sec-h{display:flex;justify-content:space-between;align-items:baseline;margin:30px 0 2px}
.sec-h h3{font:700 32px var(--disp);letter-spacing:.02em}
.sec-h span{color:var(--mut);font-size:14px}

/* poster */
.poster{position:relative;aspect-ratio:3/4;border-radius:12px;overflow:hidden;display:flex;flex-direction:column;justify-content:flex-end;padding:14px;border:1px solid var(--line);transition:transform .2s,box-shadow .2s}
.poster::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 35%,rgba(8,8,12,.92) 100%)}
.poster>*{position:relative}
.poster .rk{position:absolute;top:8px;left:12px;font:700 56px/1 var(--disp);color:rgba(255,255,255,.88);text-shadow:0 2px 12px rgba(0,0,0,.4)}
.poster .ag{position:absolute;top:12px;right:12px;font:700 11.5px var(--body);padding:3px 7px;border-radius:5px;background:rgba(0,0,0,.45);color:#fff;border:1px solid rgba(255,255,255,.35)}
.poster .tt{font:700 25px/1.02 var(--disp);letter-spacing:.01em}
.poster .gn{font-size:12px;color:#CFCFDA;margin-top:4px}
.poster .tk{font:600 13.5px var(--body);color:var(--gold2);margin-top:7px}
[class*="st-key-klik_"]:hover .poster{transform:translateY(-4px);box-shadow:0 14px 30px rgba(0,0,0,.5);border-color:#44445A}
.poster.lg{aspect-ratio:3/4;padding:18px}
.poster.lg .tt{font-size:34px}

/* panel */
.panel{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:22px 24px}
.panel h3{font:700 28px var(--disp);letter-spacing:.02em}
.sub{color:var(--mut);font-size:14px}
.st-key-pn1,.st-key-pn2,.st-key-pn3,.st-key-pn4,.st-key-formcard{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:22px 24px}
.legend{display:flex;gap:20px;font-size:14px;color:#D6D6E0;margin:10px 0 8px;flex-wrap:wrap}
.legend i{display:inline-block;width:24px;border-top:3px solid #E8E8EE;vertical-align:middle;margin-right:8px}
.legend i.d{border-top:3px dashed var(--gold)}.legend i.c{border-top:3px dashed var(--cy)}
.cek-box{background:var(--wr-bg);border:1px solid rgba(245,179,53,.35);border-radius:14px;padding:20px 22px}
.cek-box b{font:700 26px var(--disp);color:var(--gold2);display:block}
.cek-box p{color:#E5D9BE;font-size:15px;margin-top:6px}
.link button{background:none!important;border:0!important;padding:0!important;min-height:0;color:var(--gold)!important;font-weight:700;justify-content:flex-start;height:auto}
.link button p{font-weight:700;font-size:15px;color:var(--gold)}
.link button:hover p{text-decoration:underline}
[class*="st-key-link_"] button{background:none!important;border:0!important;padding:0!important;min-height:0;justify-content:flex-start;height:auto;width:auto}
[class*="st-key-link_"] button p{font-weight:700;font-size:15px;color:var(--gold)}
[class*="st-key-link_"] button:hover p{text-decoration:underline}

/* grafik */
.chart{width:100%;height:auto;display:block}
.chart .gl{stroke:#2A2A35;stroke-width:1}.chart .gl.base{stroke:#3A3A48}
.chart .ty,.chart .tx{font:500 12.5px var(--body);fill:#A4A4B4}
.chart .fc{fill:rgba(245,179,53,.07)}.chart .vl{stroke:#7A6430;stroke-dasharray:3 3}
.chart .ln{stroke-width:2.8;stroke-linejoin:round;stroke-linecap:round;animation:fade .6s ease both}
.chart .ln.dash{stroke-dasharray:7 6}
.chart .pt{fill:#0E0E12;transition:r .12s}.chart .pt:hover{r:6}
@keyframes fade{from{opacity:0}to{opacity:1}}
.cw.sempit{display:none}.cw.always{display:block!important}

/* chip */
.chip{display:inline-block;font:600 12.5px var(--body);padding:4px 10px;border-radius:999px;background:var(--panel2);color:#D6D6E0;border:1px solid var(--line);margin:0 6px 6px 0}
.chip.Tinggi,.chip.Pertahankan{background:var(--ok-bg);color:var(--ok);border-color:transparent}
.chip.Sedang,.chip.Pantau{background:var(--wr-bg);color:var(--gold);border-color:transparent}
.chip.Rendah,.chip.Kurangi{background:var(--bad-bg);color:var(--bad);border-color:transparent}

/* per film */
.fh{display:grid;grid-template-columns:200px 1fr;gap:30px;align-items:start}
.fh h2{font:700 54px/1 var(--disp);margin-bottom:12px}
.fh .info{color:#D6D6E0;font-size:15.5px;line-height:1.7}
.fh .info b{color:var(--tx)}
.fh .no{margin-top:22px;display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.fh .no strong{font:700 52px/1 var(--disp);color:var(--gold2)}
.fh .no span{color:var(--mut);font-size:15px}
.fh .kem{margin-top:12px;font-size:15px;color:#D6D6E0}
table.tb{width:100%;border-collapse:collapse;font-size:15px}
table.tb th{border-bottom:1px solid var(--line)!important;text-align:left;font:600 12.5px var(--body);letter-spacing:.08em;text-transform:uppercase;color:var(--mut);padding:10px 12px;border-bottom:1px solid var(--line)}
table.tb td,table.tb th{border-left:0!important;border-right:0!important;border-top:0!important}
table.tb td{padding:13px 12px;border-bottom:1px solid #20202A!important}

table.tb td.n,table.tb th.n{text-align:right;font-weight:700}
table.tb td.k{color:var(--mut)}
table.tb .bar{height:4px;border-radius:3px;background:var(--gold);margin-top:6px;opacity:.85}

/* form */
[data-baseweb="select"]>div{background:var(--panel2)!important;border-color:var(--line)!important;border-radius:10px!important;min-height:46px}
[data-testid="stSelectbox"] label p,[data-testid="stWidgetLabel"] p{color:var(--mut);font-size:13px;font-weight:600}
.st-key-rngbox [data-testid="stWidgetLabel"]{display:none}
.st-key-rngbox [role="radiogroup"],.st-key-fmt [role="radiogroup"],.st-key-tabs [role="radiogroup"]{gap:10px;flex-wrap:wrap}
.st-key-rngbox [role="radiogroup"]>div,.st-key-fmt [role="radiogroup"]>div,.st-key-tabs [role="radiogroup"]>div{display:block}
.st-key-rngbox [data-testid="stRadioOption"],.st-key-fmt [data-testid="stRadioOption"],.st-key-tabs [data-testid="stRadioOption"]{background:var(--panel2);border:1px solid var(--line);border-radius:999px;padding:9px 18px;margin:0;cursor:pointer;transition:.15s}
.st-key-rngbox [data-testid="stRadioOption"]>div>div:first-child,.st-key-fmt [data-testid="stRadioOption"]>div>div:first-child,.st-key-tabs [data-testid="stRadioOption"]>div>div:first-child{display:none!important}
.st-key-rngbox p,.st-key-fmt p,.st-key-tabs p{font:600 14.5px var(--body);color:#D6D6E0}
.st-key-rngbox [data-testid="stRadioOption"]:hover,.st-key-fmt [data-testid="stRadioOption"]:hover,.st-key-tabs [data-testid="stRadioOption"]:hover{border-color:#5A5A70}
.st-key-rngbox [data-testid="stRadioOption"]:has(input:checked),.st-key-fmt [data-testid="stRadioOption"]:has(input:checked),.st-key-tabs [data-testid="stRadioOption"]:has(input:checked){background:var(--gold);border-color:var(--gold)}
.st-key-rngbox [data-testid="stRadioOption"]:has(input:checked) p,.st-key-fmt [data-testid="stRadioOption"]:has(input:checked) p,.st-key-tabs [data-testid="stRadioOption"]:has(input:checked) p{color:#1A1200}
.st-key-tabs [data-testid="stWidgetLabel"],.st-key-fmt [data-testid="stWidgetLabel"]{display:none}
.stButton button,[data-testid="stDownloadButton"] button{font-family:var(--body);font-weight:600;border-radius:9px;min-height:44px;transition:background .15s,border-color .15s,transform .1s}
.stButton button:active{transform:scale(.98)}
[data-testid="stCheckbox"] label{align-items:flex-start;gap:10px}
[class*="st-key-cb_"]{background:var(--panel2);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
[class*="st-key-cb_"] p{font-size:13.5px;color:var(--mut);line-height:1.5}
[class*="st-key-cb_"] strong{font-size:16px;color:var(--tx)}

/* saran */
.st-key-tabs{margin-top:4px}
.intro{border-radius:12px;padding:15px 20px;font-weight:600;font-size:15.5px}
.intro.Pertahankan{background:var(--ok-bg);color:var(--ok)}.intro.Pantau{background:var(--wr-bg);color:var(--gold)}.intro.Kurangi{background:var(--bad-bg);color:var(--bad)}
[class*="st-key-rekrow_"]{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:18px 22px;display:grid!important;grid-template-columns:78px 1fr auto;gap:0 20px;align-items:center;animation:rise .35s ease both}
[class*="st-key-rekrow_"]>[data-testid="stElementContainer"]:nth-child(1){grid-column:1}
[class*="st-key-rekrow_"]>[data-testid="stElementContainer"]:nth-child(2){grid-column:2}
[class*="st-key-rekrow_"]>[data-testid="stElementContainer"]:nth-child(3){grid-column:3}
.mini{aspect-ratio:3/4;border-radius:8px;border:1px solid var(--line);display:flex;align-items:flex-end;padding:7px;font:700 15px/1 var(--disp);position:relative;overflow:hidden}
.mini::before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 30%,rgba(8,8,12,.85))}
.mini span{position:relative}
.rek h4{font:700 30px/1.05 var(--disp);letter-spacing:.01em}
.rek .lok{font-size:13.5px;color:var(--mut);margin:3px 0 8px}
.rek p{color:#D6D6E0;font-size:15px;margin-bottom:8px}
[class*="st-key-td_"] button{background:transparent;border:1px solid #4A4A5E;color:var(--tx);white-space:nowrap;padding:0 18px}
[class*="st-key-td_"] button:hover{border-color:var(--gold);color:var(--gold)}
[class*="st-key-tdon_"] button{background:var(--ok-bg);border:1px solid transparent;color:var(--ok);white-space:nowrap;padding:0 18px}
[class*="st-key-more"] button{background:var(--panel2);border:1px solid var(--line);color:var(--tx)}

/* laporan */
.sec{font:700 28px var(--disp);letter-spacing:.02em;margin:22px 0 10px}.sec:first-child{margin-top:0}
.ringkas{background:linear-gradient(160deg,#2B2210,#17171E);border:1px solid rgba(245,179,53,.3);border-radius:14px;padding:22px 24px}
.ringkas h3{font:700 28px var(--disp);color:var(--gold2)}
.ringkas .m{font-weight:700;font-size:16px;margin:12px 0 6px}.ringkas p{color:#D6D6E0;font-size:14.5px;margin-bottom:12px}
.ringkas .err{background:var(--wr-bg);color:var(--gold);border-radius:9px;padding:11px 13px;font-weight:600;font-size:14.5px;margin-top:12px}
.st-key-ringbox{gap:.6rem}
.st-key-ringbox [data-testid="stDownloadButton"],.st-key-ringbox [data-testid="stDownloadButton"] button{width:100%}
.st-key-ringbox [data-testid="stDownloadButton"] button{background:var(--gold);border:0;color:#1A1200;min-height:50px;font-size:16px}
.st-key-ringbox [data-testid="stDownloadButton"] button p{color:#1A1200;font-weight:700}
.st-key-ringbox [data-testid="stDownloadButton"] button:hover{background:var(--gold2)}
.st-key-ringbox [data-testid="stDownloadButton"] button:disabled{background:#2A2A35}
.st-key-ringbox [data-testid="stDownloadButton"] button:disabled p{color:#77778A}

/* bantuan */
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.step{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:22px 24px}
.step b{font:700 54px/1 var(--disp);color:var(--gold)}
.step h4{font:700 28px var(--disp);margin:6px 0 6px}.step p{color:#D6D6E0;font-size:15px;line-height:1.55}
details.kamus{background:var(--panel2);border:1px solid var(--line);border-radius:12px;padding:15px 18px;margin-bottom:10px}
details.kamus summary{font-weight:700;font-size:16px;cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center}
details.kamus summary::-webkit-details-marker{display:none}
details.kamus summary::after{content:"";width:18px;height:18px;background:var(--mut);""" + mk("down") + """;transition:transform .2s}
details.kamus[open] summary::after{transform:rotate(180deg)}
details.kamus p{margin-top:10px;color:#D6D6E0;font-size:15px;line-height:1.6}

/* keadaan */
.state{background:var(--panel);border:1px solid var(--line);border-radius:14px;text-align:center;padding:44px 20px}
.state h3{font:700 36px var(--disp);margin-bottom:8px}.state p{color:var(--mut);font-size:16px}

/* footer & toast */
.foot{margin-top:46px;padding-top:18px;border-top:1px solid var(--line);color:var(--mut);font-size:13.5px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
.toastbox{position:fixed;right:24px;bottom:24px;z-index:9999;min-width:300px;max-width:380px;border-radius:12px;padding:14px 18px;background:#22222C;border:1px solid #3A3A4A;box-shadow:0 12px 34px rgba(0,0,0,.55);animation:tin .3s ease both,tout .4s ease 5s forwards;pointer-events:none}
.toastbox b{display:block;font:700 22px var(--disp);color:var(--gold2)}.toastbox span{font-size:14.5px;color:#D6D6E0}
@keyframes tin{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
@keyframes tout{to{opacity:0;visibility:hidden}}


.st-key-cepat{margin-top:6px}
.st-key-tabs{margin-bottom:4px}
/* gerak */
.chart{animation:wipe 1.1s cubic-bezier(.3,.7,.2,1) both}
@keyframes wipe{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}
.pt-h,.stats,.panel,.sec-h,.cek-box,.state,.steps,.st-key-pn1,.st-key-pn2,.st-key-pn3,.st-key-formcard,.ringkas{animation:rise .5s ease both}
.feat{animation:rise .6s ease both}
.feat .slide::before{z-index:1;content:"";position:absolute;inset:-20%;background:radial-gradient(circle at 80% 20%,rgba(245,179,53,.22),transparent 45%);animation:glow 9s ease-in-out infinite alternate;z-index:1;pointer-events:none}
@keyframes glow{from{transform:translate(0,0) scale(1)}to{transform:translate(-6%,8%) scale(1.15)}}
.feat .go{transition:transform .2s,box-shadow .2s}
.feat:hover .on .go{transform:translateX(6px);box-shadow:0 8px 24px rgba(245,179,53,.35)}
[class*="st-key-klik_p"]{animation:rise .55s ease both}
.st-key-posters [data-testid="stColumn"]:nth-child(1) [class*="st-key-klik_p"]{animation-delay:.05s}
.st-key-posters [data-testid="stColumn"]:nth-child(2) [class*="st-key-klik_p"]{animation-delay:.12s}
.st-key-posters [data-testid="stColumn"]:nth-child(3) [class*="st-key-klik_p"]{animation-delay:.19s}
.st-key-posters [data-testid="stColumn"]:nth-child(4) [class*="st-key-klik_p"]{animation-delay:.26s}
.st-key-posters [data-testid="stColumn"]:nth-child(5) [class*="st-key-klik_p"]{animation-delay:.33s}
.poster{transform-style:preserve-3d;will-change:transform}
.poster::after{content:"";position:absolute;inset:0;background:radial-gradient(circle at var(--mx,50%) var(--my,0%),rgba(255,255,255,.22),transparent 55%);opacity:0;transition:opacity .25s;pointer-events:none}
.poster:hover::after{opacity:1}
table.tb tbody tr{transition:background .15s}table.tb tbody tr:hover{background:rgba(245,179,53,.07)}
table.tb .bar{transform-origin:left;animation:grow .8s cubic-bezier(.3,.7,.2,1) both}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
[class*="st-key-rekrow_"]:hover{border-color:#44445A;transform:translateY(-2px);transition:transform .2s,border-color .2s}
.chip{transition:transform .15s}.chip:hover{transform:translateY(-1px)}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}

/* ponsel */
@media (max-width:900px){
 [data-testid="stMain"] .block-container,[data-testid="stMainBlockContainer"]{padding:0 16px 120px!important}
 .st-key-hdr{margin:0 -16px;padding:0 16px;height:58px;width:calc(100% + 32px)!important}
 .st-key-hdr{backdrop-filter:none!important;-webkit-backdrop-filter:none!important;background:var(--bg)}
 .st-key-hdr [data-testid="stColumn"]{min-width:0!important;width:auto!important;flex:0 0 auto!important}
 .sec-h span{display:none}
 .wm{font-size:28px}.wm small{display:none}
 .st-key-nav{position:fixed;left:0;right:0;bottom:0;z-index:100;background:rgba(14,14,18,.97);border-top:1px solid var(--line);padding:6px 4px calc(6px + env(safe-area-inset-bottom))}
 .st-key-nav,.st-key-nav>*,.st-key-nav [data-testid="stElementContainer"],.st-key-nav [data-testid="stRadio"],.st-key-nav [role="radiogroup"]{width:100%!important;max-width:none!important}
 .st-key-nav [role="radiogroup"]{display:grid!important;grid-template-columns:repeat(5,1fr);gap:0}
 .st-key-nav [role="radiogroup"]>div{flex:1 1 0!important;min-width:0}
 .st-key-nav [data-testid="stRadioOption"]>div{justify-content:center;width:100%}
 .st-key-nav [data-testid="stRadioOption"]{padding:11px 2px;justify-content:center;text-align:center;border-bottom:0;border-top:2px solid transparent;border-radius:0;width:100%}
 .st-key-nav [data-testid="stRadioOption"]:has(input:checked){border-top-color:var(--gold)}
 .st-key-nav p{font-size:11.5px;letter-spacing:-.01em}
 .st-key-nav [data-testid="stRadioOption"]{padding:11px 0!important}
 .pt-h{padding-top:22px}.pt-h h1{font-size:42px}
 .feat{min-height:460px}.feat h2{font-size:42px}.feat .slide{padding:24px 22px 54px}.feat .dots{right:20px;bottom:20px}.feat h2{font-size:44px}.feat .big b{font-size:38px}
 .stats{grid-template-columns:1fr 1fr}.stat{border-bottom:1px solid var(--line)}.stat:nth-child(2n){border-right:0}.stat:nth-last-child(-n+2){border-bottom:0}.stat b{font-size:34px}.stat{padding:16px 18px}
 .st-key-posters [data-testid="stHorizontalBlock"]{flex-wrap:wrap;gap:12px}
 .st-key-posters [data-testid="stColumn"]{min-width:calc(50% - 6px)!important;flex:1 1 calc(50% - 6px)!important;width:calc(50% - 6px)!important}
 .cw.lebar{display:none}.cw.sempit{display:block}
 .fh{grid-template-columns:1fr}.fh .poster{max-width:200px}.fh h2{font-size:42px}.fh .no strong{font-size:42px}
 [class*="st-key-rekrow_"]{grid-template-columns:64px 1fr;gap:0 14px}
 [class*="st-key-rekrow_"]>[data-testid="stElementContainer"]:nth-child(3){grid-column:1/-1;margin-top:10px}
 .steps{grid-template-columns:1fr}
 .toastbox{left:16px;right:16px;bottom:88px;max-width:none}
 .st-key-pn1,.st-key-pn2,.st-key-pn3,.st-key-pn4,.st-key-formcard,.panel{padding:18px}
}
</style>"""