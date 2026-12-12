# Sources and method

## Why this folder exists

gptstore.ai classifies GPTs by task, not by industry. Categories such as *Research*, *Finance* or
*Tech Support* cut across sectors, and several industries have no category at all. This folder
rebuilds the same catalogue around business domains, so a question like "what exists for
restaurant operations?" has an answer.

`docs/gpts-best` keeps the directory's own view, one page per category. This folder keeps an
industry view, one page per domain. The two answer different questions and use different units:
a category listing there, a filtered GPT here.

## Method

1. **Taxonomy with Tavily.** One `advanced` search per domain (9 searches, 2026-12-12) asking for
   the real AI use-case breakdown of that industry, for example *"AI use case categories for
   restaurants menu engineering food cost reservations HACCP staff scheduling delivery marketing"*.
   The answer set the subdomains used in each page's coverage map, so the map reflects industry
   practice rather than whatever the directory happens to contain.
2. **Collection from the directory.** gptstore.ai search (`/gpts?q=…`) was queried with 8–25 terms
   per domain (about 25 pages of 24 cards per domain, pages 1–2 per query), collecting name,
   author, verified badge, description, average rating, rating count and conversations.
3. **Relevance filter.** Each candidate had to match a domain *anchor* — a term that only makes
   sense inside the industry (`pentest`, `reservoir`, `HACCP`, `\bobd\b`, …) — in its name or
   description, then a subdomain pattern. Generic words that collide with other domains were
   rejected explicitly: `engine` matched "Prompt Engineering", `pipeline` matched CI/CD,
   `compliance` matched legal assistants. A name-level rejection list removes the remaining
   false positives (tattoo, fitness, essay, logo, trading-signal bots in fintech).
4. **Ranking.** By number of public ratings, tie-broken by average rating. The selection is
   computed locally, not taken from the site's order.
5. **Verification.** Spot-checked individual GPT pages for figures, and every link was resolved
   with an HTTP status check after generation.

## Queries used

| Domain | Search terms |
|---|---|
| Cybersecurity | cybersecurity, penetration testing, ethical hacking, threat intelligence, SOC analyst, malware analysis, vulnerability, incident response, OSINT, CISO, GRC, ISO 27001, NIST, SIEM, bug bounty, red team, blue team, phishing, digital forensics, cloud security, OT security, zero trust, security operations center, cyber threat, infosec, application security, devsecops, IAM, data protection, secure code review, threat modeling, cyber insurance, cyber risk, national cyber, 网络安全 |
| AI & machine learning | prompt engineering, LLM, RAG, AI agent, machine learning, deep learning, MLOps, fine-tuning, AI governance, AI ethics, computer vision, NLP, vector database, transformer model, AI research, model evaluation, generative ai, foundation model, AI engineer, prompt library, LLM evaluation, AI product, MCP, AI assistant builder, chatbot builder, AI strategy, AI transformation, AI literacy, 人工智能 |
| Oil & gas | oil and gas, petroleum, drilling, reservoir, upstream oil, refinery, pipeline, HSE, petrophysics, geology, subsea, LNG, well logging, oilfield, energy transition, carbon capture, petroleum engineer, reservoir simulation, oilfield services, well integrity, subsea engineering, pipeline integrity, oil refinery process, petroleum geologist, energy sector, drilling engineer, production engineer oil, oil and gas law, 油气 |
| Fintech | fintech, payments, KYC, fraud detection, lending, credit scoring, open banking, crypto, blockchain, neobank, regtech, insurtech, payment gateway, financial technology, digital wallet, payment orchestration, merchant services, credit bureau, alternative data credit, embedded finance, financial inclusion, stablecoin, payment fraud, financial identity, regulatory reporting, 金融科技 |
| Banking | banking, bank, credit analysis, AML, anti money laundering, risk management, treasury, wealth management, investment banking, retail banking, loan, mortgage, financial compliance, bank statement, banking analyst, banking regulation, credit memo, financial spreading, corporate banking, retail bank products, banking operations, payment operations bank, investment banking interview, private equity, financial modeling, risk analyst bank, 银行 |
| Automotive | automotive, car, vehicle, dealership, OBD, car diagnostic, EV, electric vehicle, auto repair, car buying, fleet, automotive manufacturing, connected car, ADAS, car mechanic, automotive engineering, vehicle inspection, auto parts, car insurance, automotive industry, car rental, vehicle wrap, car detailing, autonomous vehicle, car salesman, 汽车 |
| Restaurants | restaurant, menu engineering, food cost, chef, recipe, restaurant marketing, restaurant management, food safety, HACCP, barista, sommelier, pizzeria, coffee shop, restaurant franchise, kitchen operations, food delivery, restaurant reservation, catering, restaurant menu, wine pairing, restaurant reviews, restaurant owner, 餐厅, restaurante |
| SMEs & small business | pyme, pymes, small business, SME, SMB, entrepreneur, solopreneur, freelancer, small business marketing, small business accounting, bookkeeping, invoicing, payroll, business plan, small business hr, small business legal, small business tax, startup, autonomo, emprendedor, small business customer service, inventory small business, small business ecommerce, small business finance, business administration, pequeña empresa, 小企业, small business loan |
| Logistics | logistics, supply chain, freight, shipping, warehouse, last mile delivery, route optimization, fleet management, trucking, customs, 3pl, distribution center, inventory management, procurement, dispatch, cold chain, reverse logistics, courier, supply chain planning, freight forwarding, delivery driver, container shipping, warehouse management, transportation, logística, logistica, 物流 — plus every page of the directory's own Supply Chain category |

Collection ran in three passes, with **9 Tavily searches** in total (one industry taxonomy each):

| Pass | Domains | Directory queries | Result pages parsed | Unique candidates | Matched after filter |
|---|---|---:|---:|---:|---:|
| First | 7 (cybersecurity, AI, oil and gas, fintech, banking, automotive, restaurants) | 201 | 243 | 2,295 | 1,224 |
| Second | SMEs & small business | 28 | 36 | 399 | 178 |
| Third | Logistics | 27 (+6 category pages) | 40 | 361 | 255 |

Pages hold 24 cards each, and up to two pages were read per query. Candidates are de-duplicated
within a domain, not across domains, because the same GPT can legitimately be relevant to two
industries. Everything else was dropped as off-topic.

## Limits worth knowing

- **Search-derived, not enumerated.** With no category to page through, the corpus has no defined
  boundary. A GPT that never matches a query is invisible, and a different query set shifts the
  tail. Treat the counts as "found", not "exists".
- **The directory ranks by conversations, not ratings.** Ratings are the best visible proxy for
  adoption, but a high-rated GPT with low traffic can fall outside the pages read.
- **Ratings are public and gameable.** Several entries in the top ten score below 4.0 out of 5.
- **Consumer bias.** The population is what individuals try for free: recipes, crypto, car
  repairs. Business-critical workflows are under-represented everywhere, which is why each page
  ends with a gap analysis.
- **Borderline entries were dropped, not padded.** Where a domain had fewer than ten genuinely
  relevant GPTs above a meaningful threshold, the page says so instead of filling the table with
  unrelated high-volume entries.

## Sources

| Source | What was taken |
|---|---|
| [gptstore.ai · GPT directory](https://gptstore.ai/gpts) | Search endpoint (`/gpts?q=…`), cards with ratings, conversations, author and verification |
| [gptstore.ai · example GPT page](https://gptstore.ai/gpts/bQN5iM050F-ethical-hacker-gpt) | Cross-check of a rating and conversation figure against the listing card |
| Tavily search API (`advanced`) | Industry subdomain taxonomy per domain, 7 searches |
| [docs/gpts-best](../gpts-best/README.md) | The directory's own category view, kept separately |

## Origin, date and license

- **Origin:** gptstore.ai, a third-party directory of ChatGPT GPTs, not affiliated with OpenAI.
- **Date:** 2026-12-12.
- **License:** the directory publishes no open license for its listing data. Only description
  fragments (≤105 characters) are quoted, for identification; names, links and figures are facts.
  These documents are derived summaries, not copies.
