# Personal n8n on Oracle Cloud Always Free

This package deploys a personal n8n Community Edition server on an Oracle Cloud Infrastructure Ampere A1 VM. It is intentionally independent from all company infrastructure.

## Architecture

```text
Portfolio form
     │ HTTPS POST
     ▼
Caddy :443 ── automatic TLS and security headers
     │ private Docker network
     ▼
n8n 2.36.8 ── workflow validation, Google/Notion/Gmail integrations
     │ private Docker network
     ▼
PostgreSQL 16 ── workflows, encrypted credentials, execution state
```

Only SSH, HTTP, and HTTPS should be reachable through OCI. Do not expose ports `5432` or `5678` publicly.
Caddy access logging is intentionally disabled so routine portfolio submissions do not create an additional visitor-IP log.

## 1. Create the personal OCI VM

In your personal Oracle Cloud tenancy:

1. Create a VCN using **VCN with Internet Connectivity**.
2. Create a compute instance named `pratik-personal-automation`.
3. Select an Ubuntu 24.04 ARM image.
4. Select **VM.Standard.A1.Flex — Always Free eligible**.
5. Allocate 1 OCPU and 6 GB RAM for this workload. Use 2 OCPUs and 12 GB if you expect heavier AI workflows and the capacity is available.
6. Use a 50 GB boot volume, assign a public IPv4 address, and add your SSH public key.
7. Reserve the public IP so DNS does not change when the instance is stopped.

Create ingress rules:

| Port | Source | Purpose |
|---|---|---|
| 22/TCP | Your current public IP `/32` | Administration |
| 80/TCP | `0.0.0.0/0` | HTTPS certificate and redirect |
| 443/TCP | `0.0.0.0/0` | n8n editor and webhooks |
| 443/UDP | `0.0.0.0/0` | HTTP/3, optional |

## 2. Point a domain at the server

Create an `A` record such as `automation.yourdomain.com` pointing to the reserved OCI public IP. Do this before starting Caddy so it can obtain the TLS certificate.

If you do not own a domain, the GitHub Student Developer Pack currently includes domain offers. A normal domain is preferable to exposing the Oracle IP directly because Google and other OAuth providers require stable HTTPS callback URLs.

## 3. Install Docker on the VM

Connect with SSH and install Docker Engine plus the Compose plugin using Docker's official Ubuntu instructions. Confirm both commands work:

```bash
docker --version
docker compose version
```

Create `/opt/pratik-n8n`, copy this package into it, and make your Linux user the owner.

## 4. Configure secrets

On the VM, from `/opt/pratik-n8n`:

```bash
cp .env.example .env
openssl rand -base64 36
openssl rand -hex 32
```

Place the first generated value in `POSTGRES_PASSWORD`, the second in `N8N_ENCRYPTION_KEY`, and set `N8N_DOMAIN` to the DNS name from step 2. Never commit `.env`; losing `N8N_ENCRYPTION_KEY` can make stored credentials unrecoverable.

## 5. Start and verify

```bash
docker compose pull
docker compose up -d
docker compose ps
docker compose logs --tail=100 n8n caddy
```

Visit `https://YOUR_N8N_DOMAIN` and create the personal owner account. Register the free Community Edition if you want folders, editor debugging, and custom execution data.

Verify the public health endpoint:

```bash
./scripts/healthcheck.sh
```

## 6. Import the portfolio workflow

Import `../../automation/portfolio-lead-workflow.n8n.json` into the personal n8n instance. Then:

1. Connect your personal Google Sheets, Notion, and Gmail credentials in n8n.
2. Configure and enable only the destination nodes you want.
3. Confirm the Webhook node allows requests from your final portfolio origin.
4. Test the workflow using the test webhook.
5. Activate it and copy the production webhook URL.
6. Set that URL as `window.PORTFOLIO_LEAD_WEBHOOK_URL` on the portfolio.

Never place Google, Notion, Gmail, OCI, or n8n credentials in frontend JavaScript.

## 7. Back up and maintain

Make the helper scripts executable:

```bash
chmod 750 scripts/backup.sh scripts/healthcheck.sh
```

Run a database backup and copy it off the VM:

```bash
./scripts/backup.sh
```

The script keeps 14 days of local dumps. Add a root-owned cron or systemd timer after testing it, and sync encrypted copies to OCI Object Storage or another private location. A backup that exists only on the VM is not sufficient.

Before upgrading n8n:

1. Run and export a database backup.
2. Read the n8n release notes.
3. Change `N8N_VERSION` in `.env` to a tested patch version.
4. Run `docker compose pull && docker compose up -d`.
5. Run the health check and test the portfolio webhook.

## Résumé framing

> Deployed and secured a personal automation platform on Oracle Cloud Infrastructure using ARM Compute, Docker Compose, PostgreSQL, Caddy TLS, encrypted credentials, health checks, and automated backups; integrated a consent-based portfolio lead pipeline with Gmail, Google Sheets, and Notion.
