---
name: improve-page-seo
description: Rules for improving pages for Google, Bing and Yandex, each with its evidence. Use when writing or editing titles, meta descriptions, headings, page text, internal links, structured data, sitemaps or hreflang, when choosing search queries or planning content, when merging competing pages, or when reviewing SEO advice.
---

# Improve a page for search

Checked against its sources on 2026-12-28. For the source and strength of a rule read [references/evidence.md](references/evidence.md). Read it before you defend a rule, quote a number or meet advice that contradicts this page. If more than six months have passed, check the official pages again first.

## Order of work

1. **Find out what is wrong before you edit.** Take the site's own Search Console data: queries, clicks, impressions, position by page. Check that the numbers you were given cover the same weeks and add up. With SameQuery connected call `what_to_do`, then `one_page`.
2. **Rule out causes no text can fix:** noindex, robots.txt, a canonical to another address, errors, a redirect, a season, a search engine update in those weeks.
3. **Look at the results page for the main query.** Which kind of page ranks (guide, list, product, tool, video)? Is there an AI answer or an image block above the links? A page of the wrong kind needs a different page, not another title.
4. **Pick the smallest edit that answers the cause** (table below).
5. **Make one change per page, note the date, measure** (last section). No edit is a sure win: in one published set of professional tests 9 of 27 were positive.

| What the data shows | Likely cause | Do |
| --- | --- | --- |
| Position held, impressions held, clicks fell | An AI answer or block above, or a weaker title | Look at the results page. A block above: a new title rarely wins the clicks back, so add what the block cannot give and aim at other queries. The generative AI report in Search Console (by page, no queries) and AI Performance in Bing show how often AI answers used the page. No block: the title. Cannot look: say so and offer the edit as a condition |
| Position fell a little (2 to 4) | Normal movement, an update | Leave a page that does well alone |
| Position fell far and stays there (4 to 29) | A better answer elsewhere, an update, lost links | Whole site fell: review the site as a whole. One page: compare with the pages above, add what is missing |
| Impressions fell, position held | Less demand | Compare with last year, leave the page alone |
| Position 4–20 with impressions | Close, not chosen | Answer that query better, add internal links |
| Two pages swap places for one query | Same intent twice | Merge, or separate the topics |
| Not indexed | Blocked, duplicate, or little value | Fix the block, merge or improve; do not resubmit blindly |

## Title

- One unique title per page. Put the words people search and what sets the page apart first.
- Aim for about 60 characters. This is a habit of the trade to avoid cutting, not a limit of any engine. Shorten by rewriting. Never cut by script: it leaves fragments and duplicates.
- **Before you replace a title, list the queries that bring clicks and keep their words**, in the language of the page.
- Promise only what the page has. "Best", "updated daily", a price or a year only while true.
- Match the visible main heading in meaning and language. A vague, stale or repeated title is what Google rewrites.
- No keyword lists, no text that differs by one word across hundreds of pages.
- Leave a title alone while its click rate holds against the site's own usual rate for that position.

## Description

- Unique for pages that matter, the point in the first 110–120 characters, about 155 in all. Google sets no limit and often takes text from the page instead.
- Facts such as price, size, author. Low priority for Google: do it after the title and the content. For Bing fix missing, repeated or very short ones, they may cost indexing and citations.

## Headings and text

- One clear visible H1. Order and number of other headings do not affect Google. Bing and Yandex ask for a logical hierarchy, and readers need it.
- Answer the question in the first sentences, then the detail.
- **There is no target word count and no keyword density.** Write what the query needs. To find gaps, list the questions that ranking pages and your own queries raise and this page leaves open.
- Add something others lack: own measurements, photos, prices, tests, experience. Google names this as the most useful advice of its guide for AI answers.
- Use the words of the audience once where they belong. Google understands synonyms. Yandex says a page without the term of the query is unlikely to answer it well.
- A real author, sources for facts, dates that are true. Never invent authors, reviews, numbers or quotes.
- Text written with AI is allowed if it adds value. A person checks AI-written text, titles, descriptions, alt text and markup before they go live.
- Spam: many pages made to catch query variants, near-identical city pages that lead to one page, copied product or affiliate texts, a third-party section placed to borrow the ranking of the site.

## Which queries

There are no official limits for head, middle and long-tail queries (ВЧ, СЧ, НЧ). Sources differ tenfold: above 1,000 or above 10,000 searches a month is "head". Set the limits within the niche.

| | Head (ВЧ) | Middle (СЧ) | Long tail (НЧ) |
| --- | --- | --- | --- |
| Intent | Broad, mixed | Clear topic | Exact question |
| Page | Hub or home page | Guide, category | Section, or a page if the answer stands alone |
| New or weak site (under a year, few links, hardly any query in the top ten) | Not yet | Narrow ones where sites of similar strength rank | **Start here** |
| Established site | Yes, on hubs | **Main work** | Cover inside stronger pages |

- Queries where the site already stands at 4–20 come first.
- One intent, one page. A good page ranks for hundreds of queries, so do not make a page per phrase.
- Group two queries if 3–4 of the first ten results are the same for both. This is a convention, check borderline cases by eye. Group separately for Google and Yandex.
- Tools underestimate rare queries. Zero volume with real impressions in Search Console is real demand.

## Links between your pages

- Every important page needs a link from a relevant page, as `<a href>`, with a short text that describes the target. This is one of the better tested levers.
- Never buy links or trade them at scale.

## Competing pages

Two pages for one query is not a fault in itself. Merge with a 301 only when the intent is the same **and** they swap places or both do badly. Otherwise separate the topics. Do not put noindex on one of them or a canonical to a page with different text. Few visits alone are no reason to delete a page.

## Technical

- One address per content with an absolute canonical to itself. Redirects 301 or 308 to the closest equivalent, not all to the home page. A deleted page without an equivalent answers 404 or 410.
- To take a page out of search use noindex and leave it open in robots.txt, or the engine never sees the noindex.
- Lists: each page has its own address and canonical and is linked with `<a href>`. Page 2 is not a copy of page 1. Keep filter and sort addresses out of the index.
- Check the rendered HTML in URL Inspection. Google does not click or type to load text. Never ship noindex and remove it by script. The mobile page carries the same main text, headings and markup as the desktop one; accordions are fine.
- hreflang: each version lists itself and all others with full addresses. Without a link back Google ignores the pair. Also a separate address per language, the main text translated. For Yandex put it into the HTML. Do not redirect visitors by a guessed language or IP, link the versions. Do not close weak languages to "save crawl budget" on a small site.
- `lastmod` and visible dates change only with a real edit. Send IndexNow (Bing, Yandex) only what changed.
- Structured data describes what is visible and helps only where the engine shows a result for it: Product, Review, Article, Breadcrumb, Recipe, Event, Video and others. **FAQ and HowTo no longer show in Google.** Harmless to keep, pointless to add for Google. Whether Yandex or Bing show them was not checked. No star markup for reviews of your own business on your own site.
- Images: `<img>`, useful alt text, relevant text nearby. `og:image` is a large relevant picture, not a logo. For Discover at least 1200 px wide, with `max-image-preview:large`. For news, reviews and guides use the skill `get-into-google-discover`.
- Speed: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 for 75% of visits. Fix failures for the reader's sake, do not chase 100 points.

## AI answers

- Google ignores llms.txt. Other services may read it, none has shown a gain. Google also needs no special markup and no cutting of text into pieces. The page has to be indexed and allowed to show a snippet.
- `nosnippet`, `max-snippet` and the setting in Search Console control AI Overviews. Google-Extended does not. In Bing `noarchive` keeps a page out of Copilot answers and `nocache` limits them to address, title and snippet. Check these before any work on AI answers.
- Clear facts with sources help when a page is already found. No trick has shown a stable effect across assistants.

## Never

Buy links, fake clicks or reviews, hide text, stuff keywords, change dates without an edit, generate pages in bulk without value, put instructions for language models into a page, scrape Google for positions, copy others' text. If asked to, say what it risks and offer the honest alternative.

## Measure

1. Note the date, the page, the old and the new version, the reason. SameQuery notices new titles by itself and keeps logged edits.
2. Compare whole weeks before and after without the week of the edit. Leave out the last three days.
3. Compare with the rest of the site or similar unedited pages. On a site in several languages edit one and keep the others for comparison.
4. Wait at least two to four weeks. If a core update ran, compare a full week after it ended with a week before it began. Dates: https://status.search.google.com. Open the entry, since its first date may be the announcement. Core updates ran 10–24 November and 2–18 December 2026, and one is announced for January 2027. Some effects take months. Below 100 impressions do not judge the click rate.
5. Say "more", "less" or "cannot tell". On small sites most results are "cannot tell". Never promise a percentage.

## Your answer

For each page: the cause with its numbers, the exact edit (old → new), the rule behind it and how sure it is, and when to look at the result. At most three pages at a time, the most useful first. Say what you could not check.

For a list of advice to review: one row per item with yes, no or later, the reason and what to do instead.
