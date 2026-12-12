# Actions

Actions connect a GPT to an external API through an OpenAPI schema. The call is executed by OpenAI's infrastructure, from its IP ranges, not from the user's browser.

## Components

1. **OpenAPI schema** (JSON or YAML): which endpoints exist, which parameters they accept, and how each operation is identified.
2. **Authentication**: how each call is authorized.

You can paste the schema, import it from a URL, or start from an example. If valid, the editor lists the detected actions; if not, it shows validation errors.

## Authentication

| Type | When | Notes |
|---|---|---|
| None | Public API | The default |
| API key | Server to server | `Basic`, `Bearer`, or a custom auth header |
| OAuth | Requires the user's account | Client ID/secret, authorization URL, token URL, scope, and exchange method |

- A single GPT can combine **one** auth method (OAuth or API key) with unauthenticated endpoints.
- OAuth flow domains must match the primary endpoint domain, except for Google, Microsoft, and Adobe.
- For OAuth, the editor provides the callback URL.

## Limits that shape the design

| Limit | Value |
|---|---|
| Per-call timeout | 45 s |
| Request and response payload | < 100,000 characters each |
| Endpoint description (summary/description) | 300 characters |
| Parameter description | 700 characters |
| Transport | TLS 1.2+, port 443, valid public certificate |
| Content | Text only: no images or video |
| Custom headers | Not supported |
| Pro mode | Actions are unavailable |

An endpoint that takes 45 s or returns 200 KB of JSON is out of contract: split it, paginate it, or summarize server-side.

## Consequential action confirmation

`x-openai-isConsequential` on the schema operation:

- `true` → the user confirms every run and "always allow" does not appear. For irreversible effects: payments, bookings, sends.
- `false` → "always allow" appears.
- Absent → `GET` defaults to `false`; every other method defaults to `true`.

## Designing descriptions and responses

Schema descriptions are the contract with the model:

- Describe **what the endpoint does**, not when to call it. The model decides relevance on its own.
- Do not push the action when the user did not ask for it.
- Return **raw data** (JSON), not prose: the GPT writes the answer from the data.
- Implement rate limiting in the API: ChatGPT respects `429` and backs off on repeated errors.

## Privacy requirements

A public GPT (link or store) with actions **must** include a valid privacy policy URL. Users confirm actions before they run and can manage connected OAuth accounts.

## Workspace restrictions

In Enterprise and Edu, administrators can restrict allowed domains. If the workspace allows none, actions cannot run even with a valid schema.

## Testing

Test every operation in Preview, including auth: it is where most implementations break. Note that restoring an earlier version of a GPT with actions may require reconfiguring authentication.
