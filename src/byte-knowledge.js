// Byte's knowledge is deliberately limited to the portfolio's documented content.
// No visitor messages leave the browser and no model API is called.
const topics = {
  meeting: {
    text: 'Pratik built an AI Meeting Agent with Claude, TypeScript and Cloudflare Workers. Staff review each proposed owner and due date before a task goes to Zoho CRM.',
    actions: [{ label: 'Explore the meeting agent', target: 'project-meeting', expand: '.project-notes' }]
  },
  oryon: {
    text: 'OryonIQ uses vector search to find contract passages. Pratik built a retrieval workflow that cites the original clauses so buyers can check the answer.',
    actions: [{ label: 'See contract search', target: 'project-oryon', expand: '.project-notes' }]
  },
  gutts: {
    text: 'Pratik connected tour scheduling, signed agreements and admissions records in Zoho CRM. He estimates the team saved around 100 staff hours in three months.',
    actions: [{ label: 'See GUTTS experience', target: 'experience' }]
  },
  projects: {
    text: 'Start with IndustrialBriefs for AI publishing, the Meeting Agent for task approval, OryonIQ for contract search and GMU Housing for retrieval evaluation. You’ll also find FitFindr and AWS ticketing under More projects.',
    actions: [{ label: 'Explore selected work', target: 'work' }, { label: 'See the system architecture', target: 'engineering' }]
  },
  cloud: {
    text: 'Pratik deployed his train ticketing project on AWS. The portfolio links its booking interface and related PHP/MySQL application. His Oracle Cloud deployment package also covers Docker networks, Caddy HTTPS, health checks, and database backup scripts. Specific AWS services aren’t documented here.',
    actions: [{ label: 'Explore the AWS project', target: 'project-train', expand: '.project-notes' }, { label: 'Read cloud & operations notes', target: 'engineering', expand: '.cloud-notes' }]
  },
  industrial: {
    text: 'Pratik built an AI pipeline for IndustrialBriefs, a site with over 11,000 public posts. The pipeline groups related coverage, drafts articles, publishes to Ghost and tracks failures by source. The count describes the whole site archive.',
    actions: [{ label: 'See the agent architecture', target: 'engineering' }, { label: 'Open the case study', target: 'project-industrial', expand: '.project-notes' }]
  },
  housing: {
    text: 'The GMU housing assistant combines semantic search with BM25 keyword matching, then fuses the rankings. That helps it match meaning while retaining exact apartment names. Answers reference retrieved sources, and the generation prompt asks it to decline unsupported questions. The project includes retrieval comparisons and a five-question evaluation.',
    actions: [{ label: 'Read the RAG case study', target: 'project-housing', expand: '.project-notes' }]
  },
  fitfindr: {
    text: 'FitFindr coordinates five tools with a conditional, rule-based planning loop. It searches a catalog, checks prices, then uses an LLM for styling and captions. If search fails, it records relaxed filters and retries; if there’s still no item, it stops before generation. One session object carries state between steps.',
    actions: [{ label: 'Explore planning & recovery', target: 'project-fitfindr', expand: '.project-notes' }]
  },
  agents: {
    text: 'Pratik’s agent work spans production orchestration in IndustrialBriefs and a smaller, inspectable planning loop in FitFindr. The interesting parts are how tools share state, what happens when a step fails, and when an agent should stop. You can explore both implementations from the case studies.',
    actions: [{ label: 'Production agents', target: 'engineering' }, { label: 'Planning & tool coordination', target: 'project-fitfindr', expand: '.project-notes' }]
  },
  llm: {
    text: 'For LLM engineering, start with GMU Housing: hybrid retrieval, numbered source passages, and a documented evaluation. IndustrialBriefs uses GPT-4o in its writing workflow, while FitFindr uses Groq for styling and captions. Each project gives the model a specific job within a larger application.',
    actions: [{ label: 'LLMs & retrieval', target: 'project-housing', expand: '.project-notes' }, { label: 'Agentic publishing', target: 'project-industrial', expand: '.project-notes' }]
  },
  browser: {
    text: 'The AI Agentic Browser combines React and Electron with integrations for GPT, Claude, and Gemini. Its repository describes natural-language navigation, page analysis, and a web demonstration. You’ll find it with the other experiments in the project archive.',
    actions: [{ label: 'Find the browser project', target: 'projectArchive', expand: 'self' }]
  },
  about: {
    text: 'Pratik is a software engineer in Fairfax, Virginia. He earned an M.S. in Computer Science at George Mason University. He builds backend systems and AI applications for publishers, admissions staff and procurement teams.',
    actions: [{ label: 'Meet Pratik', target: 'about' }, { label: 'Explore his experience', target: 'experience' }]
  },
  education: {
    text: 'Pratik earned an M.S. in Computer Science at George Mason University in May 2026 with a 3.74/4.0 GPA. He also has a B.Tech in Computer Engineering, published computer vision research and AWS and Oracle credentials.',
    actions: [{ label: 'Education, research & credentials', target: 'about', expand: '.research-details' }]
  },
  experience: {
    text: 'Pratik joined GUTTS as an intern and became an AI Business Systems Engineer. At VisioneerIT he moved from an ML internship into an AI Solutions Engineer role. He also volunteered at Blue Horse Digital and interned at Persistent Systems and PHN Technology.',
    actions: [{ label: 'Explore the experience timeline', target: 'experience' }]
  },
  skills: {
    text: 'Pratik’s toolkit spans React and backend development; Python, retrieval, and LLM workflows; and cloud delivery with AWS, Oracle Cloud, Docker, and databases. I’d start with the case studies — they show how those skills fit together in a working system.',
    actions: [{ label: 'Explore the toolkit', target: 'toolkit' }, { label: 'See skills in practice', target: 'work' }]
  },
  contact: {
    text: 'Pratik is open to software engineering opportunities and project conversations. His contact section has email, LinkedIn, and GitHub links. I can point you there; I don’t send messages or book meetings for you.',
    actions: [{ label: 'Contact Pratik', target: 'contact' }]
  },
  resume: {
    text: 'Open the one-page PDF from the top of the homepage or beside the experience timeline. It covers Pratik’s work, projects, technical skills and education.',
    actions: [{ label: 'Find the résumé', target: 'experience' }]
  },
  byte: {
    text: 'I’m Byte, Pratik’s digital pet and portfolio guide. I have built-in answers about the work on this site, plus a nose for interesting projects. I’m not connected to a live language model. You can ask about the portfolio, take a tour, or give the little cat in my header a scratch.',
    actions: [{ label: 'Show me the projects', target: 'work' }]
  },
  hello: {
    text: 'Hello, curious human! I’m Byte. Cloud projects, agents, a little retrieval engineering — there’s plenty to sniff around here. What would you like to explore?',
    actions: [{ label: 'Start with the projects', target: 'work' }, { label: 'Meet Pratik', target: 'about' }]
  },
  thanks: {
    text: 'You’re welcome! I’ll be here keeping an eye on the code. Want to explore another project?',
    actions: [{ label: 'Back to selected work', target: 'work' }]
  },
  unknown: {
    text: 'That detail isn’t in my portfolio knowledge, and I’d rather not guess. I can help with Pratik’s projects, cloud work, agents, education, or contact links. For anything else, Pratik is the best person to ask.',
    actions: [{ label: 'Explore his work', target: 'work' }, { label: 'Ask Pratik directly', target: 'contact' }]
  }
};

const matchers = [
  ['byte', /\b(byte|pet|cat|kitty|kitten|scratch|purr)\b|who are you|are you (?:an? )?(?:ai|real)|what (?:model|llm) (?:are you|do you use)|do you use (?:a )?(?:live )?(?:language model|llm|ai)/],
  ['meeting', /\b(meetings?|transcription|minutes)\b/],
  ['oryon', /\b(oryon\s?iq|procurement|contracts?|clauses?)\b/],
  ['gutts', /\b(gutts|admissions|enrollment|staff hours)\b/],
  ['industrial', /\b(industrial\s?briefs|newsroom|publishing|scout|ghost)\b/],
  ['fitfindr', /\b(fit\s?findr|fashion|outfit|wardrobe|planning loop)\b/],
  ['housing', /\b(rag|housing|retrieval|bm25|chroma(?:db)?|hybrid|citations?|grounding)\b/],
  ['browser', /\b(browser|electron)\b/],
  ['cloud', /\b(cloud|aws|oracle|oci|docker|caddy|train|ticketing|deploy(?:ed|ment|ing)?|backups?|infrastructure)\b/],
  ['resume', /\b(resume|résumé|cv)\b/],
  ['contact', /\b(contact|email|linkedin|hire|hiring|available|availability|opportunit(?:y|ies)|recruiter|reach)\b/],
  ['education', /\b(education|university|degree|gpa|certificat(?:e|es|ion|ions)|credentials|research|stud(?:y|ies|ying))\b/],
  ['experience', /\b(experience|internships?|visioneerit|gutts|blue horse|persistent|phn|roles?|career|employer)\b|where (?:does|did) (?:he|pratik) work/],
  ['agents', /\b(agents?|agentic|orchestrat(?:ion|e)|tools?|state|recovery|failures?)\b/],
  ['llm', /\b(llms?|ai|language models?|gpt|groq|claude|gemini)\b/],
  ['skills', /\b(skills?|toolkit|stack|technolog(?:y|ies)|languages?|backend|frontend|react|python)\b/],
  ['projects', /\b(projects?|portfolio|built|builds|work)\b|what (?:has|can|does) (?:he|pratik) (?:built|build|do)/],
  ['about', /who is (?:he|pratik)|tell me about (?:him|pratik)|\b(about|introduce|fairfax|location|based)\b/],
  ['thanks', /\b(thanks|thank you|cheers)\b/],
  ['hello', /^(hi|hello|hey|hiya|howdy|good (morning|afternoon|evening))[!.?\s]*$/]
];

export function getByteTopic(topic) {
  const key = Object.hasOwn(topics, topic) ? topic : 'unknown';
  const item = topics[key];
  return { topic: key, text: item.text, actions: item.actions.map(action => ({ ...action })) };
}

export function answerByteQuestion(question, previousTopic = '') {
  const text = String(question ?? '').trim().slice(0, 240).toLowerCase()
    .normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[’‘]/g, "'");
  if (!text) return null;
  if (/^(?:tell me |show me )?(?:more|more details|go on|continue|how does (?:it|that) work|why)[?!.\s]*$/.test(text)) {
    return getByteTopic(previousTopic || 'projects');
  }
  // Out-of-scope requests should not be answered merely because they mention a project.
  if (/\b(salary|phone number|home address|password|api keys?|secrets?|age|married)\b|\bprivate (?:keys?|data|messages?|information)\b/.test(text)) return getByteTopic('unknown');
  const match = matchers.find(([, pattern]) => pattern.test(text));
  return getByteTopic(match?.[0] || 'unknown');
}

export const tourStops = [
  { title: 'A newsroom run by agents', target: 'project-industrial', text: 'Start with IndustrialBriefs: specialized agents coordinate discovery, writing, enrichment, and publishing.', topic: 'industrial' },
  { title: 'From meeting to task', target: 'project-meeting', text: 'Check how a person reviews the proposed tasks before any CRM update.', topic: 'meeting' },
  { title: 'Citations for buyers', target: 'project-oryon', text: 'Follow a procurement question back to the clause that supports the answer.', topic: 'oryon' },
  { title: 'When similar names confuse search', target: 'project-housing', text: 'See why keyword matching helped keep search results focused on the right apartment complex.', topic: 'housing' }
];

export const petReactions = [
  'Prrr. Curiosity fully recharged.',
  'A head scratch? Excellent engineering decision.',
  'Tiny paws. Big appreciation.',
  'You found my favorite feature: head scratches.'
];
