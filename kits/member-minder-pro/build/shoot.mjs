// One Chrome takes every picture in turn. Usage: node shoot.mjs jobs.json   job = {url, png, w, h, scale, transparent, pdf}
import { spawn } from 'node:child_process'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path';
const jobs = JSON.parse(fs.readFileSync(process.argv[2])); const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'shoot-'));
const bin = process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const chrome = spawn(bin, ['--headless=new', `--user-data-dir=${dir}`, '--remote-debugging-port=0', '--allow-file-access-from-files', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const quit = c => { chrome.kill(); process.exit(c); }; const guard = setTimeout(() => { console.error('Chrome did not answer in time'); quit(1); }, 100000);
const portFile = path.join(dir, 'DevToolsActivePort'); while (!fs.existsSync(portFile) || !fs.readFileSync(portFile, 'utf8').includes('\n')) await new Promise(r => setTimeout(r, 100));
const port = fs.readFileSync(portFile, 'utf8').split('\n')[0]; const tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page');
const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r); let id = 0; const wait = new Map(); let loaded = () => {};
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) { const [ok, no] = wait.get(d.id); d.error ? no(new Error(d.error.message)) : ok(d.result); } else if (d.method === 'Page.loadEventFired') loaded(); };
const send = (method, params = {}) => new Promise((ok, no) => { wait.set(++id, [ok, no]); ws.send(JSON.stringify({ id, method, params })); });
await send('Page.enable');
try { for (const j of jobs) {
  await send('Emulation.setDeviceMetricsOverride', { width: j.w, height: j.h, deviceScaleFactor: j.scale || 1, mobile: false });
  await send('Emulation.setDefaultBackgroundColorOverride', j.transparent ? { color: { r: 0, g: 0, b: 0, a: 0 } } : {});
  const l = new Promise(r => loaded = r); await send('Page.navigate', { url: j.url }); await l;
  await send('Runtime.evaluate', { expression: 'document.fonts.ready.then(() => new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r)))).then(() => 1)', awaitPromise: true });
  fs.mkdirSync(path.dirname(j.png), { recursive: true });
  const r = j.pdf ? await send('Page.printToPDF', { printBackground: true, preferCSSPageSize: true, generateTaggedPDF: true, generateDocumentOutline: true }) : await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: j.w, height: j.h, scale: 1 } });
  fs.writeFileSync(j.png, Buffer.from(r.data, 'base64'));
} } catch (e) { console.error(e); quit(1); }
clearTimeout(guard); quit(0);
