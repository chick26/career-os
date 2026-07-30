# Source policy

## Evidence boundary

- Email: message reference, received time, explicit title/company/location/link and a short necessary excerpt only.
- Public job page: full visible JD, capture time and canonical URL.
- Page re-verification: a new read immediately before preparing an application; compare the resulting JD hash.

## Platform controls

- JobsDB and LinkedIn are account-risk sources. Open exact links only, maximum 10 per run, serially.
- Do not issue platform search queries, click recommendations, Save, Easy Apply, Apply, Sign in, or account controls.
- Do not inspect or export cookies, local/session storage, passwords or browser profiles.
- Stop on CAPTCHA, Cloudflare, authentication prompts, rate limits, or unclear navigation. Keep the lead `alert-only`.

## Official ATS

Configured Greenhouse, Lever and Ashby public job-board APIs are preferred. Do not invent board IDs. Company records supply the exact ATS provider and board configuration.
