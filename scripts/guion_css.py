# -*- coding: utf-8 -*-
"""Estilos del guion de sustentación (A4, una página por diapositiva)."""

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap');

:root{
  --paper:#fbfaf7; --ink:#141821; --ink2:#2b3140; --mut:#6d7280;
  --hair:#d8d2c4; --hair2:#b9b1a0; --brass:#986a20; --brass2:#c08a2e;
  --teal:#1f6f6b; --rose:#a3455a; --cue:#f2ede2; --key:#edf3f0;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#e8e4da;color:var(--ink);
  font-family:"Inter","Segoe UI",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.page{width:210mm;height:296.8mm;padding:14mm 17mm 11mm;background:var(--paper);
  position:relative;overflow:hidden;page-break-after:always;break-after:page;
  display:flex;flex-direction:column;margin:0 auto}
.page:last-child{page-break-after:auto;break-after:auto}
@media screen{.page{margin:18px auto;box-shadow:0 18px 50px -28px rgba(0,0,0,.45)}}
@media print{
  html,body{background:#fff}
  .page{margin:0;box-shadow:none}
  *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
@page{size:A4;margin:0}

/* ---------- estructura ---------- */
.ph{display:flex;justify-content:space-between;gap:10mm;border-bottom:1px solid var(--hair);
  padding-bottom:2.6mm;font-family:"JetBrains Mono",Consolas,monospace;font-size:6.8pt;
  letter-spacing:.13em;text-transform:uppercase;color:var(--mut)}
.ph span:last-child{text-align:right}
.pbody{flex:1;padding-top:6.5mm}
.smeta{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:2.2mm}
.snum,.stime{font-family:"JetBrains Mono",Consolas,monospace;font-size:7.2pt;
  letter-spacing:.12em;text-transform:uppercase}
.snum{color:var(--brass)}
.stime{color:var(--mut)}
h1.stitle{font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:28pt;
  line-height:1.02;letter-spacing:-.01em;margin:0 0 2.5mm;color:var(--ink)}
h1.stitle.long{font-size:24pt}
.who{font-family:"JetBrains Mono",Consolas,monospace;font-size:7.2pt;letter-spacing:.1em;
  text-transform:uppercase;color:var(--teal);margin-bottom:6.5mm;display:flex;
  align-items:center;gap:3mm}
.who:before{content:"";display:inline-block;width:7mm;height:1px;background:var(--teal)}

/* ---------- texto que se dice ---------- */
.say{border-top:1.6pt solid var(--ink);padding-top:4mm}
.lbl{font-family:"JetBrains Mono",Consolas,monospace;font-size:6.8pt;letter-spacing:.16em;
  text-transform:uppercase;color:var(--brass);margin-bottom:2.2mm}
.say p{font-size:11.1pt;line-height:1.56;margin:0 0 2.8mm;color:var(--ink2)}
.say p:last-child{margin-bottom:0}
.say b{color:var(--ink);font-weight:600}
.say em{font-style:italic;color:var(--ink)}
.cue{margin-top:6.5mm;background:var(--cue);border-left:3px solid var(--brass);
  padding:3.8mm 4.5mm 4mm}
.cue .lbl{color:var(--brass);margin-bottom:1.4mm}
.cue p{font-size:9.3pt;line-height:1.48;margin:0;color:#4a4337}
.cue b{color:#2e2a22;font-weight:600}
.key{margin-top:4.2mm;background:var(--key);border-left:3px solid var(--teal);
  padding:3.2mm 4.5mm;font-size:9.2pt;line-height:1.45;color:#23423e}
.key b{font-family:"JetBrains Mono",Consolas,monospace;font-size:6.6pt;letter-spacing:.14em;
  text-transform:uppercase;color:var(--teal);display:block;margin-bottom:1mm}
.pull{font-family:"Instrument Serif",Georgia,serif;font-size:21pt;line-height:1.15;
  color:var(--ink);margin:7mm 0 0;padding:1mm 0 1mm 5mm;border-left:1.6pt solid var(--brass)}
.next{margin-top:auto;border-top:1px solid var(--hair);padding-top:2.6mm;
  font-family:"JetBrains Mono",Consolas,monospace;font-size:7.4pt;letter-spacing:.04em;
  color:var(--mut)}
.next b{color:var(--brass);font-weight:500}
.pf{margin-top:2.4mm;display:flex;justify-content:space-between;
  font-family:"JetBrains Mono",Consolas,monospace;font-size:6.6pt;letter-spacing:.1em;
  color:var(--mut)}

/* ---------- portada ---------- */
.cover{background:#0c0f16;color:#f2eee4;padding:0}
.cover .inner{position:relative;z-index:2;padding:22mm 20mm 15mm;display:flex;
  flex-direction:column;height:100%}
.cover .kick{font-family:"JetBrains Mono",Consolas,monospace;font-size:7.2pt;
  letter-spacing:.18em;color:#c9a25c;text-transform:uppercase}
.cover h1{font-family:"Instrument Serif",Georgia,serif;font-weight:400;font-size:62pt;
  line-height:.95;margin:10mm 0 0;letter-spacing:-.02em}
.cover h1 em{color:#d8a548;font-style:italic}
.cover .sub{font-size:14pt;line-height:1.45;color:#c9c4b8;max-width:120mm;margin:8mm 0 0}
.cover .rule{width:32mm;height:2px;background:#d8a548;margin:12mm 0 0}
.cover .meta{display:flex;gap:16mm;margin-top:10mm}
.cover .meta span{display:block;font-family:"JetBrains Mono",Consolas,monospace;font-size:6.5pt;
  letter-spacing:.16em;color:#8b8a82;text-transform:uppercase;margin-bottom:1.5mm}
.cover .meta b{font-family:"Instrument Serif",Georgia,serif;font-size:22pt;font-weight:400;
  color:#f2eee4}
.cover .team{margin-top:auto;font-size:10pt;color:#d8d2c4;letter-spacing:.02em}
.cover .team b{color:#f2eee4;font-weight:500}
.cover .foot{border-top:1px solid rgba(255,255,255,.14);margin-top:6mm;padding-top:4mm;
  font-family:"JetBrains Mono",Consolas,monospace;font-size:6.8pt;line-height:1.7;
  color:#8b8a82;letter-spacing:.04em}
.cover .foot a{color:#c9c5b9;text-decoration:none;border-bottom:1px solid rgba(216,165,72,.35)}
.cover .tape{position:absolute;right:-10mm;bottom:34mm;display:flex;
  transform:rotate(-6deg);opacity:.55}
.cover .tape span{width:14mm;height:14mm;border:1px solid rgba(216,165,72,.55);
  display:flex;align-items:center;justify-content:center;
  font-family:"JetBrains Mono",Consolas,monospace;font-size:13pt;color:#c9a25c;
  background:rgba(216,165,72,.04)}
.cover .tape span.on{background:#d8a548;color:#0c0f16;border-color:#d8a548}

/* ---------- mapa ---------- */
.page-title{font-family:"Instrument Serif",Georgia,serif;font-size:34pt;line-height:1;
  margin:0 0 4mm;font-weight:400}
.page-title em{color:var(--brass)}
.lede{font-size:10.2pt;line-height:1.55;color:var(--ink2);max-width:162mm;margin:0 0 7mm}
table.map{width:100%;border-collapse:collapse;font-size:8.9pt}
table.map th{font-family:"JetBrains Mono",Consolas,monospace;font-size:6.5pt;
  letter-spacing:.13em;text-transform:uppercase;color:var(--mut);text-align:left;
  padding:0 2mm 2.2mm;border-bottom:1.2pt solid var(--ink)}
table.map td{padding:3mm 2mm;border-bottom:1px solid var(--hair);vertical-align:top;
  line-height:1.35}
table.map td:first-child{font-family:"JetBrains Mono",Consolas,monospace;font-size:7pt;
  letter-spacing:.06em;color:var(--brass)}
table.map td b{display:block;font-size:9.2pt;color:var(--ink)}
table.map td span{display:block;color:var(--mut);font-size:8pt;margin-top:.6mm}
.howto{display:grid;grid-template-columns:1fr 1fr 1fr;gap:4mm;margin-top:7mm}
.howto div{border-top:1px solid var(--hair2);padding-top:2.5mm;font-size:8.4pt;
  line-height:1.45;color:var(--ink2)}
.howto b{display:block;font-family:"JetBrains Mono",Consolas,monospace;font-size:6.5pt;
  letter-spacing:.15em;color:var(--brass);margin-bottom:1.2mm}
.callout{margin-top:6mm;background:var(--cue);border-left:3px solid var(--brass);
  padding:4mm 5mm;font-size:9.2pt;line-height:1.5;color:#4a4337}
.callout b{color:var(--ink)}

/* ---------- preguntas ---------- */
.qgroup{font-family:"JetBrains Mono",Consolas,monospace;font-size:6.8pt;letter-spacing:.15em;
  text-transform:uppercase;color:var(--brass);margin:5.5mm 0 1mm;padding-bottom:1.5mm;
  border-bottom:1px solid var(--hair2)}
.qa{padding:2.6mm 0 2.8mm;border-bottom:1px solid var(--hair)}
.qa b{display:block;font-size:10pt;line-height:1.3;color:var(--ink);margin-bottom:1.2mm}
.qa p{font-size:9.2pt;line-height:1.45;margin:0;color:var(--ink2)}

/* ---------- checklist ---------- */
.check{display:grid;grid-template-columns:1fr 1fr;gap:5mm 8mm;margin-top:4mm}
.check h2{font-family:"JetBrains Mono",Consolas,monospace;font-size:7pt;letter-spacing:.14em;
  text-transform:uppercase;color:var(--brass);margin:0 0 2mm}
.check ul{list-style:none;padding:0;margin:0}
.check li{font-size:9.1pt;line-height:1.4;padding:2.3mm 0 2.3mm 6.5mm;border-bottom:1px solid var(--hair);
  position:relative;color:var(--ink2)}
.check li:before{content:"";position:absolute;left:0;top:3.2mm;width:2.5mm;height:2.5mm;
  border:1px solid var(--hair2)}
.no li:before{content:"×";border:0;top:0.8mm;font-family:"JetBrains Mono",Consolas,monospace;
  font-size:12pt;color:var(--rose)}
.stats{display:flex;gap:4mm;margin-top:6mm}
.stats div{flex:1;border-top:1.5pt solid var(--ink);padding-top:2mm}
.stats b{display:block;font-family:"Instrument Serif",Georgia,serif;font-size:24pt;
  font-weight:400;line-height:1}
.stats span{font-family:"JetBrains Mono",Consolas,monospace;font-size:6.4pt;
  letter-spacing:.1em;color:var(--mut);text-transform:uppercase}
.pron{font-size:8.8pt;line-height:1.6;color:var(--mut);margin-top:4mm}
.pron b{color:var(--ink2);font-weight:500}
"""
