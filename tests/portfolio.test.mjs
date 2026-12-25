import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';

const read = path => readFileSync(new URL('../src/' + path, import.meta.url), 'utf8');
const html = read('index.html');
const origin = 'https://pratikportfolio.vercel.app/';

test('public identity, canonical and sitemap agree', () => {
  const data = JSON.parse(html.match(/<script type="application\/ld\+json">([\s\S]+?)<\/script>/)[1]);
  assert.equal(data.mainEntity.name, 'Pratik Patil');
  assert.equal(data.url, origin);
  assert.ok(read('robots.txt').includes(origin + 'sitemap.xml'));
  assert.ok(read('assets/portfolio-preview.png').includes('PNG'));
  for (const [file, path] of [['index.html', ''], ['engineering/cloud-deployment-notes.html', 'engineering/cloud-deployment-notes']]) {
    assert.ok(read(file).includes('rel="canonical" href="' + origin + path + '"'));
    assert.ok(read('sitemap.xml').includes('<loc>' + origin + path + '</loc>'));
  }
});

test('both resume links use the public PDF and all page anchors resolve', () => {
  assert.equal(html.split('href="./Pratik-Patil-Resume.pdf"').length, 3);
  assert.ok(read('Pratik-Patil-Resume.pdf').startsWith('%PDF-'));
  const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map(m => m[1]);
  assert.equal(new Set(ids).size, ids.length);
  for (const [, id] of html.matchAll(/href="#([^"]+)"/g)) assert.ok(ids.includes(id), id);
});

test('the four featured projects match the guided tour', async () => {
  const { tourStops } = await import('../src/byte-knowledge.js');
  const featured = html.split('<div class="featured">')[1].split('<div class="more-work">')[0];
  const ids = [...featured.matchAll(/<article id="([^"]+)"/g)].map(m => m[1]);
  assert.deepEqual(ids, tourStops.map(stop => stop.target));
});
