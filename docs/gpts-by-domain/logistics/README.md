# Logistics — GPT landscape

The directory has a **Supply Chain** category, but it is thin (130 listings) and barely covers transport, warehousing or last-mile. The 255 GPTs below combine that category with targeted searches, filtered for logistics relevance. What exists is mostly generic "logistics expert" personas and procurement helpers; the operational layer is close to absent.

| # | GPT | Author | Rating | Ratings | Conversations | What it does |
|---:|---|---|---:|---:|---:|---|
| 1 | [Logistics Buddy](https://gptstore.ai/gpts/P47i8p0vpU-logistics-buddy) | Ling Zhou ✓ | 4.4 | 480 | 25,000+ | Logistics expert answering questions on supply chain and logistics management. |
| 2 | [Logistics and Supply Chain Insight](https://gptstore.ai/gpts/hOXkAo3C15-logistics-and-supply-chain-insight) | tog co ltd ✓ | 4.6 | 97 | 5,000+ | Expert in logistics and supply chain management education. |
| 3 | [Cello Square - Logistics Service](https://gptstore.ai/gpts/p3j6eJbnvW-cello-square-logistics-service) | cellosquare.com ✓ | 4.1 | 81 | 5,000+ | 삼성SDS의 첼로스퀘어 물류서비스를 ChatGPT에서 만나보세요! 견적 조회, 트래킹, 적재 최적화, 리스크 센싱까지 글로벌 물류 핵심 기능을 쉽게 이용할 수 있습니다. Discover… |
| 4 | [Freight Shipping](https://gptstore.ai/gpts/R4d_HGGQEI-freight-shipping) | ai-gen.co ✓ | 4.1 | 73 | 1,000+ | Freight shipping expert offering logistics insights and cargo transport knowledge. |
| 5 | [Flowgility (Procurement GPT)](https://gptstore.ai/gpts/6Uhs3P1kkU-flowgility-procurement-gpt) | Sören H Petsch ✓ | 4.2 | 43 | 1,000+ | Your Procurement Expert: Automation, Collaboration, Productivity Gains & Beyond |
| 6 | [Inventory](https://gptstore.ai/gpts/q_6dB8RKuO-inventory) | ai-gen.co ✓ | 4.1 | 22 | 1,000+ | Expert in inventory management techniques, software, and best practices. |
| 7 | [WhatIf_WhatNow](https://gptstore.ai/gpts/ndrluE3vxj-whatif-whatnow-gpt) | Daniel Finkenstadt ✓ | 4.3 | 19 | 1,000+ | I create supply chain and event contingency scenarios for decision making, emphasizing ERP concerns. |
| 8 | [Category Management Advisor](https://gptstore.ai/gpts/z954gRwSe-category-management-advisor) | Smitteck GmbH ✓ | 3.8 | 18 | 400+ | Advises on strategic sourcing and procurement to optimize category management. |
| 9 | [The Supply Chain Analyst](https://gptstore.ai/gpts/onjGipqr31-the-supply-chain-analyst) | — | 4.5 | 16 | 700+ | Automate ABC Analysis with your sales data. |
| 10 | [Purchase Order Management Advisor](https://gptstore.ai/gpts/EPRQC0vYJT-purchase-order-management-advisor) | Smitteck GmbH ✓ | 3.9 | 15 | 400+ | Manages purchase orders to optimize procurement operations. |

✓ marks an author verified by the directory. Ratings are public and gameable; the average is shown next to the count because the two often disagree.

## Subdomain coverage

How the domain splits, and what the directory holds for each part. Counts are relevant GPTs found across all queries, not page listings.

| Subdomain | GPTs found | Strongest match |
|---|---:|---|
| General logistics & industry | 130 | [Logistics Buddy](https://gptstore.ai/gpts/P47i8p0vpU-logistics-buddy) (480 ratings) |
| Procurement & suppliers | 39 | [Flowgility (Procurement GPT)](https://gptstore.ai/gpts/6Uhs3P1kkU-flowgility-procurement-gpt) (43 ratings) |
| Freight, forwarding & customs | 34 | [Freight Shipping](https://gptstore.ai/gpts/R4d_HGGQEI-freight-shipping) (73 ratings) |
| Inventory & stock control | 29 | [Inventory](https://gptstore.ai/gpts/q_6dB8RKuO-inventory) (22 ratings) |
| Fleet & transport management | 7 | [Trucking](https://gptstore.ai/gpts/CN3h_zmkNJ-trucking) (4 ratings) |
| Warehousing & fulfillment | 7 | [Warehouse Inventory Data Specialist](https://gptstore.ai/gpts/GXk76JIXyM-warehouse-inventory-data-specialist) (5 ratings) |
| Supply chain planning & forecasting | 4 | [S&OP Master Coordinator](https://gptstore.ai/gpts/ZKiFoqBkLm-s-op-master-coordinator) (14 ratings) |
| Last-mile & courier operations | 3 | [Postal Pal &#124; Shipping Cost…](https://gptstore.ai/gpts/nVSkOLWmo-postal-pal-shipping-cost-estimator) (0 ratings) |
| Logistics strategy & finance | 2 | [GptOracle &#124; Supply Chain Risk…](https://gptstore.ai/gpts/ldKfnl_ud_-gptoracle-supply-chain-risk-management) (0 ratings) |

## Where the gaps are

The catalogue covers the *vocabulary* of logistics, not its operations. Half the entries (130) are generic experts that explain the field; the rest cluster in procurement and customs classification, where a language model can add value without touching a system. Every operation that needs live data is missing: last-mile has 3 entries with no ratings at all, logistics strategy and finance 2 with none, fleet and transport 7 whose best reaches 4, warehousing 7 (best 5), and supply chain planning 4 (best 14). Nothing here connects to a TMS, a WMS, a carrier API or a telematics feed — a route optimizer that cannot read your orders is a chat, not a tool.

## Method and limits

- The directory category supply-chain (130 listings) was used as one seed; no other category covers transport, warehousing or last-mile, so the rest of the corpus is a **search-derived sample**.
- Ranking is by number of ratings; the directory orders by conversations, so a high-rated, low-traffic GPT can be missed entirely.
- Relevance was scored against logistics anchors and reviewed by hand. Words that collide outside the industry were excluded explicitly: `warehouse` (data warehouse), `dispatch` (emergency and news dispatchers), `port` (inside "support"), `shipping` (inside "shipping code").
- Entries that matched the domain but no specific subdomain are grouped under **General logistics & industry** rather than forced into a wrong bucket.
- Snapshot of 2026-12-12. Full method: [sources.md](../sources.md).

## Sources

- [gptstore.ai · Supply Chain category](https://gptstore.ai/gpts?category=Supply+Chain) and full-text search, queries listed in [sources.md](../sources.md).
- The category view of the same directory: [docs/gpts-best/supply-chain](../../gpts-best/supply-chain/README.md).
