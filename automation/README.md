# Portfolio introduction automation

This folder contains an importable n8n workflow for the consent-based introduction form in `operational-futurism-preview.html`.

The personal Oracle Cloud deployment package lives in `../deployment/oracle-n8n/`.

## What it does

1. Receives a `POST` request from the portfolio form.
2. Normalizes and validates the submitted fields.
3. Rejects incomplete, non-consensual, or obvious bot submissions.
4. Responds immediately to the browser.
5. Optionally appends the lead to Google Sheets, creates a Notion record, emails Pratik, and sends one confirmation email to visitors who supplied an email address.

The external service nodes are disabled in the template so the workflow can be imported without exposing or inventing credentials. Enable only the destinations you want after connecting their credentials.

## Connect it

1. Import `portfolio-lead-workflow.n8n.json` into n8n.
2. In **Portfolio Form**, replace the allowed origin with the final portfolio domain if it differs from `https://pratikportfolio.vercel.app`.
3. For Google Sheets, create a `Leads` tab with these headers: `Received At`, `Lead ID`, `Name`, `Company`, `Email`, `LinkedIn`, `Intent`, `Message`, `Source`, `Referrer`, `Campaign`, `Consent`, `Status`. Select the spreadsheet and enable the node.
4. For Notion, select a database and map equivalent properties, then enable the node. Google Sheets and Notion are independent; either or both can be used.
5. Connect Gmail credentials. Review the owner notification and visitor confirmation, then enable those nodes.
6. Test with n8n's test webhook, activate the workflow, and copy its production webhook URL.
7. Set that URL as `window.PORTFOLIO_LEAD_WEBHOOK_URL` before the page's main script, or place it in the form's `data-webhook-url` attribute.

Example configuration:

```html
<script>
  window.PORTFOLIO_LEAD_WEBHOOK_URL = 'https://YOUR-N8N-HOST/webhook/portfolio-lead';
</script>
```

Do not put n8n API keys, Google credentials, Gmail credentials, or Notion tokens in frontend JavaScript. The browser needs only the public webhook URL.

## Privacy and reliability checklist

- Keep the consent checkbox required and retain the privacy copy beside the form.
- Do not add automatic LinkedIn connection requests, messages, scraping, or profile enrichment.
- Add webhook rate limiting or Cloudflare Turnstile before a public launch if spam becomes a problem.
- Restrict the webhook's allowed origin to the deployed portfolio domain.
- Keep n8n credentials server-side and use least-privilege access.
- Delete inactive introductions after the stated retention period, recommended here as 90 days.
- Add an unsubscribe mechanism before expanding the one-time confirmation into recurring marketing email.
