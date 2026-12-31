// Slide deck and editable social posts. Usage: node make_slides.js <folder with art pictures> <output folder>
const pptxgen = require('pptxgenjs'), path = require('path'), V = require('./values.json');
const [ART, OUT] = process.argv.slice(2); const hex = k => V.colors[k][0].slice(1); const a = f => path.join(ART, f);
const LOGO_R = 1313.89 / 254.40, ICON_R = 348.99 / 400;
const start = (w, h, title) => { const p = new pptxgen(); p.defineLayout({ name: 'MMP', width: w, height: h }); p.layout = 'MMP'; p.theme = { headFontFace: 'Syne', bodyFontFace: 'Plus Jakarta Sans' };
  p.title = title; p.company = 'Member Minder Pro, LLC'; p.author = 'Member Minder Pro, LLC'; return p; };

async function deck() {
  const p = start(13.333, 7.5, 'Member Minder Pro slide template'), C = p.SchemeColor;
  const on = d => ({ bg: d ? C.text2 : C.background1, head: d ? C.background1 : C.text2, text: d ? C.background1 : C.text1, card: d ? C.accent6 : C.background2, logo: d ? 'logo-white.png' : 'logo-color.png' });
  const ph = (name, type, x, y, w, h, o) => ({ placeholder: { options: { name, type, x, y, w, h, margin: 0, align: 'left', ...o }, text: o.prompt || '' } });
  const title = d => ph('title', 'title', .7, .6, 11.9, 1.25, { fontSize: 36, bold: true, valign: 'top', color: on(d).head, prompt: 'Slide title' });
  const body = (d, x, w, o = {}) => ph(o.name || 'body', 'body', x, 2.1, w, 4.3, { fontSize: 16, valign: 'top', color: on(d).text, prompt: 'Text', ...o });
  const foot = d => ({ image: { path: a(on(d).logo), x: .7, y: 6.78, w: 1.7, h: 1.7 / LOGO_R, altText: 'Member Minder Pro logo' } });
  const num = d => ({ x: 11.6, y: 6.78, w: 1.03, h: .33, fontSize: 11, align: 'right', color: on(d).text });
  const lay = (name, d, objects) => p.defineSlideMaster({ title: name, background: { color: on(d).bg }, objects: [...objects, foot(d)], slideNumber: num(d) });
  p.defineSlideMaster({ title: 'Title', background: { color: C.text2 }, objects: [
    { image: { path: a('art-blue.png'), x: 8.533, y: .9, w: 4.8, h: 6.6 } }, { image: { path: a('logo-white.png'), x: .7, y: .7, w: 3.6, h: 3.6 / LOGO_R, altText: 'Member Minder Pro logo' } },
    ph('title', 'title', .7, 2.35, 8.1, 2.5, { fontSize: 44, bold: true, valign: 'bottom', color: C.background1, prompt: 'Presentation title' }), ph('body', 'body', .7, 5.1, 7.4, 1.1, { fontSize: 20, valign: 'top', color: C.background2, prompt: 'Subtitle, speaker and date' })] });
  p.defineSlideMaster({ title: 'Section', background: { color: C.accent2 }, objects: [
    { image: { path: a('art-red.png'), x: 8.533, y: .9, w: 4.8, h: 6.6 } }, ph('title', 'title', .7, 2.6, 8.1, 2.0, { fontSize: 44, bold: true, valign: 'bottom', color: C.background1, prompt: 'Section title' }),
    ph('body', 'body', .7, 4.85, 7.4, 1.0, { fontSize: 20, valign: 'top', color: C.background1, prompt: 'One line about this section' }), { image: { path: a('logo-white.png'), x: .7, y: 6.78, w: 1.7, h: 1.7 / LOGO_R, altText: 'Member Minder Pro logo' } }], slideNumber: { x: 11.6, y: 6.78, w: 1.03, h: .33, fontSize: 11, align: 'right', color: C.background1 } });
  for (const d of [false, true]) { const s = d ? ' dark' : ' light';
    lay('Text' + s, d, [title(d), body(d, .7, 8.4)]);
    lay('Two columns' + s, d, [title(d), ...[.7, 6.8].map(x => ({ rect: { x, y: 2.1, w: 5.83, h: 4.2, fill: { color: on(d).card } } })), body(d, 1.05, 5.13, { y: 2.45, h: 3.5 }), body(d, 7.15, 5.13, { name: 'body2', y: 2.45, h: 3.5 })]);
    lay('Title only' + s, d, [title(d)]);
    lay('Chart' + s, d, [title(d), ph('chart', 'chart', .7, 2.1, 7.6, 4.3, { color: on(d).text, prompt: 'Chart' }), body(d, 8.8, 3.83)]);
    lay('Picture' + s, d, [title(d), body(d, .7, 4.1), ph('picture', 'pic', 5.3, 2.1, 7.33, 4.3, { color: on(d).text, fill: { color: on(d).card }, fontSize: 14, prompt: 'Add a real app screenshot with sample data' })]);
  }
  p.defineSlideMaster({ title: 'Closing', background: { color: C.text2 }, objects: [{ image: { path: a('art-blue.png'), x: 8.533, y: .9, w: 4.8, h: 6.6 } }, { image: { path: a('logo-white-full.png'), x: .7, y: .7, w: 3.6, h: 3.6 / (1049.2 / 260.02), altText: 'Member Minder Pro logo, Powering DACdb and iMembersDB' } },
    ph('title', 'title', .7, 2.6, 8.1, 2.0, { fontSize: 44, bold: true, valign: 'bottom', color: C.background1, prompt: 'Thank you' }), ph('body', 'body', .7, 4.85, 7.4, 1.3, { fontSize: 20, valign: 'top', color: C.background2, prompt: 'Name and contact details' })] });

  const add = (m, sec, t, b, extra) => { const s = p.addSlide({ masterName: m, sectionTitle: sec }); s.addText(t, { placeholder: 'title' }); if (b) s.addText(b, { placeholder: 'body' }); if (extra) extra(s); return s; };
  const list = xs => xs.map((t, i) => ({ text: t, options: { bullet: true, paraSpaceAfter: 10, breakLine: i < xs.length - 1 } }));
  const box = (s, x, y, w, h, color, name) => s.addShape(p.ShapeType.roundRect, { x, y, w, h, rectRadius: .12, fill: { color }, objectName: name });
  const txt = (s, t, x, y, w, h, o) => s.addText(t, { x, y, w, h, margin: 0, isTextBox: true, valign: 'top', ...o });
  p.addSection({ title: 'Opening' });
  add('Title', 'Opening', 'Presentation title in capitals', 'Member Minder Pro, LLC\nSpeaker name, month and year').addNotes('Write the company name in full the first time: Member Minder Pro, LLC. After that use Member Minder Pro, MMP or MMPro. The template turns titles into capitals for you.');
  add('Title only light', 'Opening', 'Three points to remember', null, s => {
    [['Say one thing', 'Give each slide one message, and put that message in the title.'], ['Keep it short', 'Aim for a few short lines. Put the detail in the notes or a handout.'], ['Show it', 'Use a chart, a real screenshot or a simple shape instead of more text.']].forEach(([h, b], i) => { const x = .7 + i * 4.06;
      box(s, x, 2.1, 3.78, 3.6, C.background2, `Card ${i + 1}`); s.addText(String(i + 1), { shape: p.ShapeType.ellipse, x: x + .35, y: 2.45, w: .7, h: .7, fill: { color: C.accent2 }, color: C.background1, bold: true, fontSize: 20, align: 'center', valign: 'middle', margin: 0, objectName: `Number ${i + 1}` });
      txt(s, h, x + .35, 3.4, 3.08, .45, { fontSize: 20, bold: true, color: C.text2, objectName: `Card ${i + 1} heading` }); txt(s, b, x + .35, 3.95, 3.08, 1.5, { fontSize: 15, color: C.text1, objectName: `Card ${i + 1} text` }); }); });
  p.addSection({ title: 'Light slides' });
  add('Section', 'Light slides', 'Section title', 'One line about what comes next');
  add('Text light', 'Light slides', 'A title that says the main point', list(['Start each line with the important word.', 'Keep a line to one idea, and a list to five lines or fewer.', 'Write iMembersDB with a capital DB, and DACdb Plus with a space.', 'Use brand red for one strong accent, never for a whole paragraph.']), s => { s.addImage({ path: a('icon-red.png'), x: 9.75, y: 2.5, w: 3.2 * ICON_R, h: 3.2, altText: 'Member Minder Pro symbol', objectName: 'Symbol' }); });
  add('Two columns light', 'Light slides', 'Compare two things side by side', [{ text: 'First option', options: { bold: true, fontSize: 20, color: C.text2, paraSpaceAfter: 10, breakLine: true } }, ...list(['What it does', 'Who it helps', 'What it needs'])], s => s.addText([{ text: 'Second option', options: { bold: true, fontSize: 20, color: C.text2, paraSpaceAfter: 10, breakLine: true } }, ...list(['What it does', 'Who it helps', 'What it needs'])], { placeholder: 'body2' }));
  const chart = (s, d) => s.addChart(p.charts.BAR, [{ name: 'Sample', labels: ['January', 'February', 'March', 'April'], values: [40, 52, 61, 74] }], { placeholder: 'chart', barDir: 'col', barGapWidthPct: 60, chartColors: [d ? C.accent1 : C.text2], showTitle: true, title: 'Sample data', titleFontFace: '+mn-lt', titleFontSize: 14, titleColor: on(d).text, showValue: true, dataLabelPosition: 'outEnd', dataLabelColor: on(d).text, dataLabelFontFace: '+mn-lt', dataLabelFontSize: 13,
    catAxisLabelColor: on(d).text, catAxisLabelFontFace: '+mn-lt', catAxisLabelFontSize: 12, valAxisLabelColor: on(d).text, valAxisLabelFontFace: '+mn-lt', valAxisLabelFontSize: 12, valAxisMinVal: 0, valGridLine: { color: hex(d ? 'blue-mid' : 'blue-light'), size: .75 }, catGridLine: { style: 'none' }, showLegend: false, altText: 'Column chart with sample data' });
  const say = d => [{ text: 'Say what the chart shows', options: { bold: true, fontSize: 20, color: on(d).head, paraSpaceAfter: 10, breakLine: true } }, { text: 'Replace the sample numbers with your own. Right-click the chart and choose Edit Data. Add the source and the date.' }];
  add('Chart light', 'Light slides', 'Give the result in the title', say(false), s => chart(s, false));
  add('Title only light', 'Light slides', 'Use a table for exact values', null, s => { const h = t => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.text2 } } });
    const line = { type: 'solid', pt: .75, color: hex('blue-light') }, no = { type: 'none' };
    s.addTable([[h('Item'), h('What it is'), h('Owner'), h('Date')], ...[1, 2, 3, 4].map(i => [`Item ${i}`, 'Short description', 'Name', 'Month 00'].map(t => ({ text: t, options: { border: [no, no, line, no] } })))], { x: .7, y: 2.1, w: 11.93, colW: [2.6, 5.13, 2.2, 2], rowH: .62, fontSize: 15, color: C.text1, valign: 'middle', margin: [0, .15, 0, .15], border: no, objectName: 'Table' }); });
  add('Picture light', 'Light slides', 'Show the product', [{ text: 'What people can do here', options: { bold: true, fontSize: 20, color: C.text2, paraSpaceAfter: 10, breakLine: true } }, { text: 'Use a real screenshot. It must hold sample data only, never real member names or details.' }]);
  p.addSection({ title: 'Dark slides' });
  add('Text dark', 'Dark slides', 'Dark slides for a dark room', list(['White is for titles and text.', 'Gold is for one highlight or a small label.', 'Never put brand red on brand blue. It cannot be read.', 'Use one theme through a section, light or dark.']), s => s.addImage({ path: a('icon-white.png'), x: 9.75, y: 2.5, w: 3.2 * ICON_R, h: 3.2, altText: 'Member Minder Pro symbol', objectName: 'Symbol' }));
  add('Title only dark', 'Dark slides', 'Make one number stand out', null, s => [['00%', 'What the number means'], ['000', 'What the number means'], ['0.0', 'What the number means']].forEach(([n, b], i) => { const x = .7 + i * 4.06; box(s, x, 2.1, 3.78, 2.9, C.accent6, `Card ${i + 1}`); txt(s, n, x + .35, 2.5, 3.08, 1.15, { fontSize: 60, bold: true, color: i ? C.background1 : C.accent3, objectName: `Number ${i + 1}` }); txt(s, b, x + .35, 3.9, 3.08, .8, { fontSize: 16, color: C.background1, objectName: `Meaning ${i + 1}` }); }));
  add('Chart dark', 'Dark slides', 'Give the result in the title', say(true), s => chart(s, true));
  add('Picture dark', 'Dark slides', 'Show the product', [{ text: 'What people can do here', options: { bold: true, fontSize: 20, color: C.background1, paraSpaceAfter: 10, breakLine: true } }, { text: 'Use a real screenshot. It must hold sample data only, never real member names or details.' }]);
  p.addSection({ title: 'Closing' });
  add('Closing', 'Closing', 'Thank you', 'Your name\nyour.name@example.com\nmemberminderpro.com');
  await p.writeFile({ fileName: path.join(OUT, 'mmp-slides.pptx') });
}

async function posts() { // 1080 x 1080 pixels when saved as a picture
  const S = 11.25, p = start(S, S, 'Member Minder Pro social posts'), C = p.SchemeColor, u = v => v / 96, M = u(88);
  const ph = (name, type, y, h, o) => ({ placeholder: { options: { name, type, x: o.x || M, y: u(y), w: o.w || S - 2 * M, h: u(h), margin: 0, align: 'left', valign: 'top', ...o }, text: o.prompt } });
  const logo = (f, y) => ({ image: { path: a(f), x: M, y: u(y), w: u(330), h: u(330) / LOGO_R, altText: 'Member Minder Pro logo' } });
  const art = f => ({ image: { path: a(f), x: S - 2.95, y: S - 4.6, w: 2.95, h: 4.6 } });
  const btn = (s, y) => s.addText('Learn more', { shape: p.ShapeType.roundRect, rectRadius: .09, x: M, y: u(y), w: 3.9, h: .72, fill: { color: C.accent3 }, color: hex('gold-dark'), fontSize: 22, bold: true, align: 'center', valign: 'middle', margin: 0, objectName: 'Button' });
  const lab = (c, y, x) => ph('label', 'body', y, 50, { fontSize: 25, bold: true, color: c, x: x || M, w: S - 2 * (x || M), prompt: 'Small label' });
  p.defineSlideMaster({ title: 'Announcement', background: { color: C.text2 }, objects: [art('art-blue.png'), logo('logo-white.png', 88), lab(C.accent3, 268), ph('title', 'title', 335, 285, { fontSize: 56, bold: true, color: C.background1, prompt: 'Your headline in two or three lines' }), ph('text', 'body', 645, 130, { fontSize: 27, color: C.background2, w: u(690), prompt: 'One or two short sentences' })] });
  p.defineSlideMaster({ title: 'Tip', background: { color: C.background2 }, objects: [{ rect: { x: M, y: u(230), w: S - 2 * M, h: u(762), fill: { color: C.background1 } } }, logo('logo-color.png', 72), lab(C.accent2, 305, u(152)), ph('title', 'title', 375, 270, { x: u(152), w: S - 2 * u(152), fontSize: 52, bold: true, color: C.text2, prompt: 'The tip as a short headline' }), ph('text', 'body', 670, 230, { x: u(152), w: S - 2 * u(152), fontSize: 28, color: C.text1, prompt: 'Explain the tip in three lines or fewer' })] });
  p.defineSlideMaster({ title: 'Event', background: { color: C.accent2 }, objects: [art('art-red.png'), logo('logo-white.png', 88), lab(C.background1, 268), ph('title', 'title', 335, 200, { fontSize: 56, bold: true, color: C.background1, prompt: 'Event name' }), ph('date', 'body', 560, 120, { fontSize: 30, bold: true, color: C.background1, prompt: 'Date and time' }), ph('text', 'body', 700, 110, { fontSize: 27, color: C.background1, w: u(690), prompt: 'One sentence' })] });
  p.defineSlideMaster({ title: 'Product', background: { color: C.background1 }, objects: [logo('logo-color.png', 72), ph('picture', 'pic', 200, 520, { color: C.text1, fill: { color: C.background2 }, fontSize: 22, align: 'center', prompt: 'Add a real app screenshot with sample data' }), lab(C.accent2, 755), ph('title', 'title', 815, 160, { fontSize: 48, bold: true, color: C.text2, prompt: 'What it helps people do' }), ph('text', 'body', 985, 50, { fontSize: 24, color: C.text1, prompt: 'One sentence about the feature' })] });
  p.addSection({ title: 'Posts' }); const add = (m, o) => { const s = p.addSlide({ masterName: m, sectionTitle: 'Posts' }); for (const k in o) s.addText(o[k], { placeholder: k }); return s; };
  btn(add('Announcement', { label: 'Announcement', title: 'Your headline in two or three lines', text: 'One or two short sentences that say what changed and who it helps.' }), 830);
  add('Tip', { label: 'Quick tip', title: 'The tip as a short headline', text: 'Explain the tip here in plain words. Keep it to three lines or fewer so people can read it on a phone.' });
  btn(add('Event', { label: 'Join us', title: 'Event name on two lines', date: 'Day, Month 00\n0:00 PM Eastern, online', text: 'One sentence on what people will learn or do.' }), 860);
  add('Product', { label: 'Product name', title: 'What this feature helps people do', text: 'One sentence about the feature shown.' });
  await p.writeFile({ fileName: path.join(OUT, 'mmp-social-posts.pptx') });
}
Promise.all([deck(), posts()]).catch(e => { console.error(e); process.exit(1); });
