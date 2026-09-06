# Portfolio content evidence

Reviewed 6 September 2026. The visual direction and existing palette are retained.

## Featured work

- **IndustrialBriefs:** the owner confirmed this is their agentic system. Public architecture is in `github-pratik/buildintel-phases`, default branch `master`, especially `version5-platform.html`. It describes Scout, Writer (GPT-4o), SEO, Publisher (Ghost), a shared Supabase data plane, enrichment, Maintainer, and Error Handler workflows. The live reader site is https://www.industrialbriefs.com/. The README and platform document contain different milestone counts; the portfolio deliberately has no agent-count, uptime, or throughput claim. This review inspected documentation and the public site, not private production workflows.
- **Train ticketing:** the owner supplied https://github.com/github-pratik/train_hosted_cloud and confirmed AWS deployment in this conversation. That repository exposes a static HTML/CSS presentation. The related https://github.com/github-pratik/Cloud_Project_Train_Bus contains PHP application code and a MySQL schema. Its README describes XAMPP setup. Specific AWS services, which version was deployed, and the current deployment URL were not supplied. Do not infer EC2, RDS, S3, CI/CD, Spring Boot, JWT, or production security guarantees. The previous Java/Spring description was corrected.
- **GMU housing RAG:** https://github.com/github-pratik/GMU_Offcampushousing_ragpipeline_project. README and `rag.py` support ChromaDB + BM25 retrieval, reciprocal rank fusion, title-prefixed context, numbered sources, and a generation prompt that requests citations and abstention. The README links a Streamlit demo and `evaluation_results.md`. Its five-question evaluation is documented evidence, not a general accuracy benchmark. Abstention is prompt behavior, not a guaranteed guardrail.
- **FitFindr:** https://github.com/github-pratik/-fitfindr-ai-agent. README and `agent.py` support rule-based conditional orchestration, five tools, deterministic search/price comparison, LLM styling/caption generation, shared session state, filter relaxation, and early exit before generation on empty search. Catalog trends are computed from sample data, not live marketplace APIs. Tests are present/described; this portfolio update did not execute the separate project's test suite.

## Cloud deployment notes

The local `deployment/oracle-n8n/` directory contains a Docker Compose definition, Caddyfile, backup script, health-check script, and OCI runbook. The new public notes summarize those files without copying environment files or credentials. This is a deployment package, not evidence of an active OCI server. Off-server backup storage and scheduling are documented deployment steps, not verified running automation.

## Scope and validation

The portfolio build is static. Expanded case studies and architecture sections use native HTML details/summary elements. Links, nesting, IDs, local assets, and matching production output were checked. Remote project test suites and cloud infrastructure were not modified. Publishing was not requested for this follow-up.
