#!/usr/bin/env node
// Zero-dependency static checks for the public Python Automation Classroom site.
// Usage (from anywhere): node scripts/check-site.mjs [--root <dir>]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const SCRIPT_DIR = path.dirname(fileURLToPath(import.meta.url));
const argRoot = process.argv.indexOf('--root');
const ROOT = argRoot > -1 ? path.resolve(process.argv[argRoot + 1] || '.') : path.resolve(SCRIPT_DIR, '..');
const SLUGS = [
  '0001-expressions-variables-print','0002-input-len-conversion','0003-conditions-and-if','0004-while-loops',
  '0005-for-range','0006-break-continue','0007-functions','0008-scope-none-exceptions','0009-guess-number',
  '0010-list-basics','0011-list-references-tuples','0012-dictionary-basics','0013-nested-data-inventory',
  '0014-string-basics','0015-string-projects','0016-regex-basics','0017-regex-projects',
  '0018-file-paths-io','0019-file-projects','0020-file-organization','0021-zip-and-file-projects','0022-debugging',
  '0023-web-requests-soup','0024-selenium-downloads','0025-excel-basics','0026-excel-advanced','0027-pdf-processing',
  '0028-word-processing','0029-csv-json','0030-time-scheduling','0031-threads-processes','0032-email-smtp-imap',
  '0033-sms-twilio','0034-pillow-basics','0035-image-projects','0036-pyautogui-basics','0037-gui-automation-projects'
];
let errors = 0;
let checks = 0;
const problems = [];
const fail = (file, msg) => { errors++; problems.push(file + ': ' + msg); };
function read(rel) { return fs.readFileSync(path.join(ROOT, rel), 'utf8'); }
function existsRel(rel) { try { fs.statSync(path.join(ROOT, rel)); return true; } catch { return false; } }
function decodeEntities(s) { return s.replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#39;|&apos;/g, "'"); }

if (!existsRel('lessons') || !existsRel('reference') || !existsRel('assets')) fail('repository', 'missing lessons/, reference/ or assets/');
for (const slug of SLUGS) {
  const rel = 'lessons/' + slug + '.html';
  if (!existsRel(rel)) { fail(rel, 'missing lesson file'); continue; }
  const html = read(rel);
  const ids = [...html.matchAll(/\bid="([^"]*)"/g)].map(m => m[1]);
  const idSet = new Set(ids);
  if (ids.includes('')) fail(rel, 'empty id attribute');
  if (idSet.size !== ids.length) fail(rel, 'duplicate id attribute');
  for (const m of html.matchAll(/\baria-(?:labelledby|describedby)="([^"]+)"/g)) for (const ref of m[1].split(/\s+/)) if (ref && !idSet.has(ref)) fail(rel, 'aria reference missing: ' + ref);
  const exIds = [...html.matchAll(/data-exercise="([^"]+)"/g)].map(m => m[1]);
  checks += exIds.length;
  if (exIds.length !== 5) fail(rel, 'expected 5 exercises, found ' + exIds.length);
  if (new Set(exIds).size !== exIds.length) fail(rel, 'duplicate data-exercise id');
  for (const block of html.matchAll(/<article class="exercise (quiz|answer-check)"[\s\S]*?<\/article>/g)) {
    const kind = block[1], b = block[0];
    if (kind === 'quiz') { const n = (b.match(/data-correct="true"/g) || []).length; if (n !== 1) fail(rel, 'quiz should have exactly one correct option, found ' + n); }
    else { const a = b.match(/data-answers="([^"]*)"/); if (!a || !a[1].trim()) fail(rel, 'fill-in exercise has empty data-answers'); }
  }
  for (const m of html.matchAll(/data-copy="#([^"]+)"/g)) if (!idSet.has(m[1])) fail(rel, 'copy target missing: #' + m[1]);
  const prev = SLUGS[SLUGS.indexOf(slug) - 1], next = SLUGS[SLUGS.indexOf(slug) + 1];
  if (prev && !html.includes('href="' + prev + '.html"')) fail(rel, 'missing previous-lesson link');
  if (next && !html.includes('href="' + next + '.html"')) fail(rel, 'missing next-lesson link');
  if (!next && !html.includes('href="../reference/book-map.html"')) fail(rel, 'last lesson does not link back to course map');
}
const maps = read('reference/book-map.html');
for (const slug of SLUGS) if (!maps.includes('href="../lessons/' + slug + '.html"')) fail('reference/book-map.html', 'course list missing ' + slug);
const index = read('index.html');
if (!/http-equiv="refresh"[^>]*url=reference\/book-map\.html/i.test(index)) fail('index.html', 'missing redirect to reference/book-map.html');
if (!index.includes('href="reference/book-map.html"')) fail('index.html', 'missing visible fallback link');

// Every local href/src in every shipped HTML page must resolve; #fragments must exist.
const htmlPages = ['index.html'];
for (const dir of ['lessons', 'reference']) for (const f of fs.readdirSync(path.join(ROOT, dir))) if (f.endsWith('.html')) htmlPages.push(dir + '/' + f);
let linkCount = 0;
for (const rel of htmlPages) {
  if (!existsRel(rel)) continue;
  const html = read(rel);
  const ids = new Set([...html.matchAll(/\bid="([^"]*)"/g)].map(m => m[1]));
  for (const m of html.matchAll(/\b(?:href|src)="([^"]+)"/g)) {
    const raw = decodeEntities(m[1]);
    if (/^(?:https?:|mailto:|tel:|data:|javascript:|blob:|about:)/i.test(raw)) continue;
    if (raw.startsWith('#')) { if (raw.length > 1 && !ids.has(decodeURIComponent(raw.slice(1)))) fail(rel, 'missing in-page anchor ' + raw); continue; }
    if (/\.pdf#page=/i.test(raw) || /Python%E7%BC%96%E7%A8%8B|\u8BA9\u7E41\u7410\u5DE5\u4F5C/.test(raw)) { fail(rel, 'local textbook PDF link remains'); continue; }
    const clean = raw.split('#')[0].split('?')[0];
    if (!clean) continue;
    let target;
    try { target = decodeURIComponent(clean); } catch { fail(rel, 'bad URL encoding: ' + raw); continue; }
    const abs = target.startsWith('/') ? path.join(ROOT, target) : path.resolve(path.dirname(path.join(ROOT, rel)), target);
    if (!abs.startsWith(path.resolve(ROOT) + path.sep) || !fs.existsSync(abs)) { fail(rel, 'local link missing: ' + raw); continue; }
    const frag = raw.split('#')[1];
    if (frag && /\.html(?:$|\?)/.test(clean)) { try { if (!fs.readFileSync(abs, 'utf8').includes('id="' + decodeURIComponent(frag) + '"')) fail(rel, 'missing target anchor: ' + raw); } catch {} }
    linkCount++;
  }
}
const refFiles = fs.readdirSync(path.join(ROOT, 'reference')).filter(f => f.endsWith('.html'));
if (refFiles.length !== 9) fail('reference/', 'expected 9 reference pages (course map + 8 cheat sheets), found ' + refFiles.length);
const forbidden = [/[A-Z]:\\Users\\/i, /file:\/\/\//i, /@(?:163|qq)\.com/i];
for (const rel of htmlPages) if (existsRel(rel) && forbidden.some(re => re.test(read(rel)))) fail(rel, 'private path or identity string found');
console.log('Python Automation Classroom · site check');
console.log('Root: ' + ROOT);
console.log('Lessons: ' + SLUGS.filter(s => existsRel('lessons/' + s + '.html')).length + '/' + SLUGS.length);
console.log('Exercises: ' + checks + ' (expected 185)');
console.log('Reference pages: ' + refFiles.length);
console.log('Local links checked: ' + linkCount);
if (problems.length) { console.error('ERRORS: ' + errors); for (const p of problems) console.error(' - ' + p); process.exit(1); }
console.log('OK — no structural or local-link problems.');
