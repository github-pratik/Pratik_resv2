import { answerByteQuestion, getByteTopic, petReactions, tourStops } from './byte-knowledge.js';

const panel = document.getElementById('bytePanel');
const launcher = document.getElementById('byteLauncher');
const heroButton = document.getElementById('byteHeroButton');
const closeButton = document.getElementById('byteClose');
const log = document.getElementById('byteLog');
const form = document.getElementById('byteForm');
const input = document.getElementById('byteQuestion');
const mood = document.getElementById('byteMood');
const petButton = document.getElementById('bytePet');
const nudge = document.getElementById('byteNudge');
const tour = document.getElementById('byteTour');
const tourHeading = document.getElementById('byteTourTitle');
const tourCopy = document.getElementById('byteTourCopy');
const tourProgress = document.getElementById('byteTourProgress');
const previousStop = document.getElementById('byteTourPrevious');
const nextStop = document.getElementById('byteTourNext');
const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
let lastTopic = '';
let tourIndex = -1;
let petCount = 0;
let petTimer;
let returnFocus = launcher;

function dismissNudge() {
  nudge.hidden = true;
  try { sessionStorage.setItem('byte-intro-dismissed', 'true'); } catch { /* Optional preference. */ }
}

function appendMessage(sender, text, actions = []) {
  const message = document.createElement('div');
  message.className = `byte-message byte-message-${sender}`;
  const label = document.createElement('span');
  label.className = 'byte-message-label';
  label.textContent = sender === 'user' ? 'YOU' : 'BYTE';
  const content = document.createElement('p');
  content.textContent = text;
  message.append(label, content);
  if (actions.length) {
    const links = document.createElement('div');
    links.className = 'byte-message-links';
    for (const action of actions) {
      const link = document.createElement('a');
      link.href = `#${action.target}`;
      link.textContent = `${action.label} ↗`;
      link.addEventListener('click', event => {
        event.preventDefault();
        closePanel(false);
        navigateTo(action.target, action.expand);
      });
      links.append(link);
    }
    message.append(links);
  }
  log.append(message);
  // Keep long conversations bounded without saving them to browser storage.
  while (log.children.length > 32) log.firstElementChild.remove();
  log.scrollTop = log.scrollHeight;
}

function resetConversation() {
  log.replaceChildren();
  lastTopic = '';
  input.value = '';
  appendMessage('byte', 'Hi! I’m Byte, Pratik’s digital pet. I know my way around his projects. Ask me about cloud work, LLMs, or agents — or let me give you the quick tour.');
}

function endTour(restoreFocus = false) {
  tour.hidden = true;
  tourIndex = -1;
  if (restoreFocus) launcher.focus({ preventScroll: true });
}

function openPanel(trigger = launcher) {
  endTour();
  dismissNudge();
  returnFocus = trigger;
  panel.hidden = false;
  launcher.setAttribute('aria-expanded', 'true');
  heroButton.setAttribute('aria-expanded', 'true');
  launcher.classList.add('is-open');
  // Focus the close control so opening on mobile doesn't summon the keyboard.
  closeButton.focus({ preventScroll: true });
  log.scrollTop = log.scrollHeight;
}

function closePanel(restoreFocus = true) {
  panel.hidden = true;
  launcher.setAttribute('aria-expanded', 'false');
  heroButton.setAttribute('aria-expanded', 'false');
  launcher.classList.remove('is-open');
  if (restoreFocus) (returnFocus?.isConnected ? returnFocus : launcher).focus({ preventScroll: true });
}

function navigateTo(id, expand, moveFocus = true) {
  const target = document.getElementById(id);
  if (!target) return;
  if (expand) {
    const detail = expand === 'self' ? target : target.querySelector(expand);
    if (detail?.tagName === 'DETAILS') detail.open = true;
  }
  const destination = expand === '.cloud-notes' ? target.querySelector(expand) : target;
  try { history.replaceState(null, '', `#${id}`); } catch { /* Anchors still scroll in restricted embeds. */ }
  destination.scrollIntoView({ behavior: reducedMotion.matches ? 'auto' : 'smooth', block: 'start' });
  if (moveFocus) {
    const hadTabIndex = destination.hasAttribute('tabindex');
    if (!hadTabIndex) destination.setAttribute('tabindex', '-1');
    destination.focus({ preventScroll: true });
    if (!hadTabIndex) destination.addEventListener('blur', () => destination.removeAttribute('tabindex'), { once: true });
  }
}

function showTourStop(index) {
  if (index >= tourStops.length) {
    endTour();
    openPanel(launcher);
    appendMessage('byte', 'Tour complete. You’ve seen cloud delivery, production agents, retrieval, and recovery. Good exploring! Want to meet the person behind the projects?', [{ label: 'Meet Pratik', target: 'about' }, { label: 'Start a conversation', target: 'contact' }]);
    return;
  }
  tourIndex = Math.max(0, index);
  const stop = tourStops[tourIndex];
  lastTopic = stop.topic;
  closePanel(false);
  dismissNudge();
  tour.hidden = false;
  tourProgress.textContent = `BYTE’S QUICK TOUR · ${tourIndex + 1} OF ${tourStops.length}`;
  tourHeading.textContent = stop.title;
  tourCopy.textContent = stop.text;
  previousStop.disabled = tourIndex === 0;
  nextStop.textContent = tourIndex === tourStops.length - 1 ? 'Finish tour ✓' : 'Next stop →';
  navigateTo(stop.target, null, false);
  nextStop.focus({ preventScroll: true });
}

function askQuestion(question) {
  const clean = question.trim().slice(0, 240);
  if (!clean) return;
  appendMessage('user', clean);
  if (/\b(?:tour|show me around|guide me)\b/i.test(clean)) {
    appendMessage('byte', 'Four projects, four different engineering problems. Follow my paws!');
    showTourStop(0);
    return;
  }
  const reply = answerByteQuestion(clean, lastTopic);
  lastTopic = reply.topic;
  appendMessage('byte', reply.text, reply.actions);
}

launcher.addEventListener('click', () => panel.hidden ? openPanel(launcher) : closePanel());
heroButton.addEventListener('click', () => openPanel(heroButton));
closeButton.addEventListener('click', () => closePanel());
document.getElementById('byteNudgeOpen').addEventListener('click', () => openPanel(launcher));
document.getElementById('byteNudgeDismiss').addEventListener('click', dismissNudge);
document.getElementById('byteReset').addEventListener('click', () => { resetConversation(); input.focus(); });
document.getElementById('byteStartTour').addEventListener('click', () => showTourStop(0));
document.getElementById('byteTourClose').addEventListener('click', () => endTour(true));
previousStop.addEventListener('click', () => showTourStop(tourIndex - 1));
nextStop.addEventListener('click', () => showTourStop(tourIndex + 1));
document.querySelectorAll('[data-byte-topic]').forEach(button => {
  button.addEventListener('click', () => {
    const reply = getByteTopic(button.dataset.byteTopic);
    appendMessage('user', button.textContent.trim());
    lastTopic = reply.topic;
    appendMessage('byte', reply.text, reply.actions);
  });
});
form.addEventListener('submit', event => {
  event.preventDefault();
  const question = input.value;
  input.value = '';
  askQuestion(question);
});
petButton.addEventListener('click', () => {
  mood.textContent = petReactions[petCount % petReactions.length];
  petCount += 1;
  petButton.classList.add('is-happy');
  launcher.classList.add('is-happy');
  clearTimeout(petTimer);
  petTimer = setTimeout(() => {
    petButton.classList.remove('is-happy');
    launcher.classList.remove('is-happy');
  }, 1100);
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  if (!panel.hidden) closePanel();
  else if (!tour.hidden) endTour(true);
  else dismissNudge();
});
document.addEventListener('pointerdown', event => {
  if (!panel.hidden && !panel.contains(event.target) && !launcher.contains(event.target) && !heroButton.contains(event.target)) closePanel(false);
});
// A non-modal panel can be left with Tab; close it once focus moves back to the page.
panel.addEventListener('focusout', event => {
  if (event.relatedTarget && !panel.contains(event.relatedTarget) && !launcher.contains(event.relatedTarget) && !heroButton.contains(event.relatedTarget)) closePanel(false);
});

resetConversation();
launcher.hidden = false;
heroButton.disabled = false;
try { nudge.hidden = sessionStorage.getItem('byte-intro-dismissed') === 'true'; } catch { nudge.hidden = false; }
