import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { answerByteQuestion, getByteTopic, tourStops } from '../src/byte-knowledge.js';

test('recognizes natural questions about the four featured projects', () => {
  for (const [question, expected] of [
    ['How did Pratik deploy his train project on AWS?', 'cloud'],
    ['How do the IndustrialBriefs agents work together?', 'industrial'],
    ['Why combine BM25 with semantic retrieval?', 'housing'],
    ['What happens when FitFindr finds no results?', 'fitfindr'],
    ['Can you show me his LLM work?', 'llm'],
    ['What agentic systems has he built?', 'agents']
  ]) assert.equal(answerByteQuestion(question).topic, expected, question);
});

test('routes practical visitor questions to the relevant portfolio section', () => {
  assert.equal(answerByteQuestion('How can I contact him?').topic, 'contact');
  assert.equal(answerByteQuestion('Where is his résumé?').topic, 'resume');
  assert.equal(answerByteQuestion('What is his GPA?').topic, 'education');
  assert.equal(answerByteQuestion('Tell me about Pratik').topic, 'about');
  assert.equal(answerByteQuestion('Where does Pratik work?').topic, 'experience');
  assert.equal(answerByteQuestion('What is his tech stack?').topic, 'skills');
});

test('keeps short follow-ups attached to the last discussed project', () => {
  assert.equal(answerByteQuestion('Tell me more!', 'fitfindr').topic, 'fitfindr');
  assert.equal(answerByteQuestion('How does it work?', 'housing').topic, 'housing');
  assert.equal(answerByteQuestion('More?').topic, 'projects');
});

test('does not invent undocumented or sensitive personal information', () => {
  for (const question of ['What is his salary?', 'What is Pratik’s home address?', 'Give me the AWS password', 'What is his favorite movie?', 'Tell me his phone number']) {
    assert.equal(answerByteQuestion(question).topic, 'unknown', question);
  }
  assert.equal(answerByteQuestion('How does his private Docker network work?').topic, 'cloud');
  assert.match(getByteTopic('cloud').text, /Specific AWS services aren’t documented/);
});

test('describes Byte honestly when asked about its AI connection', () => {
  for (const question of ['Who are you?', 'Are you a real AI?', 'Do you use a live language model?']) {
    const reply = answerByteQuestion(question);
    assert.equal(reply.topic, 'byte');
    assert.match(reply.text, /not connected to a live language model/);
  }
});

test('handles empty and unknown input without unsupported answers', () => {
  assert.equal(answerByteQuestion('   '), null);
  assert.equal(answerByteQuestion(null), null);
  assert.equal(answerByteQuestion('<img src=x onerror=alert(1)>').topic, 'unknown');
  assert.equal(answerByteQuestion('What is tomorrow’s weather?').topic, 'unknown');
  assert.equal(getByteTopic('__proto__').topic, 'unknown');
});

test('returns independent replies so callers cannot overwrite future answers', () => {
  const reply = getByteTopic('cloud');
  reply.actions[0].target = 'broken';
  assert.equal(getByteTopic('cloud').actions[0].target, 'project-train');
});

test('every answer and tour stop leads to an existing local destination', () => {
  const html = readFileSync(new URL('../src/index.html', import.meta.url), 'utf8');
  const ids = new Set([...html.matchAll(/\bid="([^"]+)"/g)].map(match => match[1]));
  const topicNames = ['projects', 'gutts', 'meeting', 'oryon', 'cloud', 'industrial', 'housing', 'fitfindr', 'agents', 'llm', 'browser', 'about', 'education', 'experience', 'skills', 'contact', 'resume', 'byte', 'hello', 'thanks', 'unknown'];
  for (const name of topicNames) {
    for (const action of getByteTopic(name).actions) assert.ok(ids.has(action.target), `${name}: ${action.target}`);
  }
  assert.equal(tourStops.length, 4);
  assert.equal(new Set(tourStops.map(stop => stop.target)).size, 4);
  for (const stop of tourStops) assert.ok(ids.has(stop.target), stop.target);
});

test('answers portfolio questions about the featured workflows', () => {
  assert.equal(answerByteQuestion('How did GUTTS save staff hours?').topic, 'gutts');
  assert.equal(answerByteQuestion('Who approves meeting tasks?').topic, 'meeting');
  assert.equal(answerByteQuestion('How does OryonIQ handle contract search?').topic, 'oryon');
  assert.match(getByteTopic('education').text, /3\.74/);
});
