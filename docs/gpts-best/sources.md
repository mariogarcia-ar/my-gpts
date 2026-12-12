# Sources and method

## What this folder is

One page per category of the gptstore.ai directory, each with the ten GPTs that have the most
public ratings. It is a map of what already exists per topic, not a ranking of quality: the
average rating is shown next to the count precisely because the two disagree often.

The ChatGPT GPT Store was retired on 2026-12-11. gptstore.ai is a third-party mirror that still
holds the catalogue, so it is the last public place where the store's population can be measured.

## Method

1. **Discovery with Tavily** (2026-12-12, `advanced` depth): locate the directories that still
   index the retired store and confirm which category taxonomy is actually in use. The search
   pointed at gptstore.ai, whose browse page publishes a 51-category index with a count per
   category.
2. **Direct reads of the directory.** The category pages are server-rendered HTML and there is no
   JSON API (`/api/*` returns 404), so each page was fetched and parsed: 24 cards per page, each
   with name, link, author, verified badge, description, average rating, number of ratings and
   reported conversations.
3. **Coverage.** Every one of the 51 categories was read, up to the first 10 pages per category
   (240 GPTs), which is 12,041 cards out of 110,831 category listings. Categories with fewer than
   240 GPTs were read to their last page.
4. **Ranking.** Sorted by number of ratings (descending), tie-broken by conversations and then by
   average rating. The selection of ten per category was computed locally from the parsed cards,
   not taken from the site's order.
5. **Verification.** Spot-checked against individual GPT pages: Canva shows 410,713 ratings and
   63M conversations on its own page, the same values used in `image-generation.md`.

## Limits worth knowing

- **The site orders by conversations, not ratings.** A GPT with many ratings but few
  conversations can sit below the 240-card cut and be missed. The effect is small — ratings and
  conversations correlate — but it means a list is "the ten most rated of the sampled set".
- **Ratings are public and gameable.** Several high-volume entries score below 4.0 out of 5.
- **Category tags belong to the directory and are loose.** The same GPT appears in several
  categories, and some entries are only tangentially related: *Customer Service* is led by a cat
  chatbot, *Virtual Reality* by a PMP exam simulator.
- **Counts move daily.** Everything here is a snapshot of 2026-12-12.

## Sources

| Source | What was taken |
|---|---|
| [gptstore.ai · GPT directory](https://gptstore.ai/gpts) | The 51-category index and the per-category count of GPTs |
| [gptstore.ai category pages](https://gptstore.ai/gpts?category=Research) (`?category=<name>&page=<n>`) | Cards with name, author, description, ratings, average rating, conversations |
| [Canva GPT page](https://gptstore.ai/gpts/4nBAUVbWT-canva) | Cross-check of rating and conversation figures against a single GPT page |
| Tavily search API | Discovery of the directory and of the store's retirement status |

## Origin, date and license

- **Origin:** gptstore.ai, a third-party directory of ChatGPT GPTs (not affiliated with OpenAI).
- **Date:** all data read on **2026-12-12**.
- **License:** the directory states no open license for its listing data. Only short description
  fragments (≤130 characters) are quoted here, for identification; names, links and figures are
  facts. The documents are summaries, not copies.

## Reproducing

The pipeline is three steps and leaves no state in the repository:

1. read the category index (`https://gptstore.ai/gpts`) for names and counts;
2. fetch `https://gptstore.ai/gpts?category=<name>&page=<n>` for `n` in `1..10`, or until the page
   repeats the previous one;
3. parse `<article class="archive-card gpt-card">` cards, sort by `Ratings: X / 5 · N ratings`
   and write one table per category.
