# Evidence

Collected on 2026-12-28. Levels:

- **Official**: the search engine says so. True for that engine only.
- **Test**: a controlled experiment. Nearly all come from vendors, on large template sites, and the vendor chooses what to publish. Effects may not carry over.
- **Data**: correlation or a count. Shows what goes together, not what causes it.
- **Custom**: common practice without proof.

GD = `https://developers.google.com/search/docs`, SP = `https://www.searchpilot.com/resources/case-studies`, YA = `https://yandex.ru/support/webmaster/ru`, BWG = `https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a`

## Titles and descriptions

| Rule | Level | What is known | Source |
| --- | --- | --- | --- |
| No length limit | Official, Google | Cut to the width of the device | GD/appearance/title-link |
| About 60 characters | Data | 80,959 titles, 2022: of 51–60 characters 39–42% were rewritten, above 60 over 76%. Many rewrites are small, and a rewrite is not a loss | https://zyppy.com/seo/google-title-rewrites/ |
| Same | Data | 953,276 pages, 2021: 33% rewritten. The two studies disagree on the rate | https://ahrefs.com/blog/title-tags-study |
| Why titles are rewritten | Official, Google | Half-empty, stale, inaccurate, repeated, other language, unclear main heading | GD/appearance/title-link |
| Wording moves traffic both ways | Test | Shorter travel titles that kept the price visible +11%, "Best" on listings +11%, airport codes −16%, fixed prices −7%, extra keywords no clear effect | SP/shortening-title-tags-and-removing-keywords, SP/adding-best-to-title-tags, SP/expanding-your-title-tag-testing-strategy |
| Empty or repeated titles hurt | Official, Bing | May reduce indexing, ranking and citations | BWG |
| Description has no limit | Official, Google | The snippet comes mostly from the page | GD/appearance/snippet |
| Missing, repeated or very short descriptions | Official, Bing | May reduce indexing, ranking and citations in AI answers | BWG 13 |
| Descriptions are low priority for Google | Test | Removing over-long ones +4.2%, sure at 90% but not at 95% | SP/removing-meta-descriptions |
| Meta keywords | Official | Google ignores them. Yandex says they may be taken into account | GD/fundamentals/seo-starter-guide, YA/controlling-robot/metatags |

## Text and headings

| Rule | Level | What is known | Source |
| --- | --- | --- | --- |
| No word count | Official, Google | Length alone does not matter for ranking | GD/fundamentals/seo-starter-guide |
| Same | Data | 11.8 million results: first-page results average 1,447 words, spread evenly over places 1–10 | https://backlinko.com/search-engine-ranking |
| No density figure | Official, all | All three punish stuffing, none names a percentage. Yandex lowers over-optimised pages since 2017 | GD/essentials/spam-policies, https://webmaster.yandex.ru/blog/baden-baden-novyy-algoritm-opredeleniya-pereoptimizirovannykh-tekstov |
| Heading order | Official | No effect at Google. Bing and Yandex ask for a hierarchy | GD/fundamentals/seo-starter-guide, BWG, YA/recommendations/presentation |
| One clear H1 | Test | First H2 turned into H1: +4.5% | SP/does-changing-an-h2-to-an-h1-improve-organic-traffic |
| E-E-A-T | Official, Google | Not a ranking factor by itself. Trust matters most for health, money and safety | GD/fundamentals/creating-helpful-content |
| Content others lack | Official, Google | Named above the other advice for AI features | GD/fundamentals/ai-optimization-guide |
| AI-written text | Official | Allowed if useful and checked. Bulk pages without value are spam | GD/fundamentals/using-gen-ai-content, YA/threat/useless-content |
| Dates | Official, Google | Changing dates without a real edit does not help | GD/fundamentals/creating-helpful-content |

## Queries

| Rule | Level | What is known | Source |
| --- | --- | --- | --- |
| Limits for ВЧ, СЧ, НЧ | Custom | НЧ up to 100 and ВЧ from 1,000 a month in one source, up to 1,000 and from 10,000 in another | https://practicum.yandex.ru/blog/statistika-zaprosov-yandex-wordstat/, https://www.unisender.com/ru/glossary/chto-takoe-chastotnost-zaprosov-i-kak-ee-opredelit/ |
| One page, many queries | Data | 3 million searches, 2017: a page in first place is in the top ten for a median of about 400 other queries | https://ahrefs.com/blog/also-rank-for-study/ |
| New pages rank slowly | Data | 1.74% of new pages reached the top ten within a year, 2025 | https://ahrefs.com/blog/how-long-does-it-take-to-rank/ |
| Start with the long tail | Custom | Follows from the two rows above, not tested | |
| Group by 3–4 shared results | Custom | Tool vendors recommend it, nobody published proof | https://topvisor.com/ru/support/keywords/clustering |

## Links and competing pages

| Rule | Level | What is known | Source |
| --- | --- | --- | --- |
| Links to related pages | Test | Links to nearby locations: linked pages +7%. More related articles: +16% on the pages that carry the links, nothing measurable on the targets | SP/seo-split-test-lessons-nearby-location-links, SP/seo-split-test-lessons-increasing-related-article-links |
| Every page linked | Official, Google | At least one link, no ideal number | GD/crawling-indexing/links-crawlable |
| Most double rankings are harmless | Data | One site: of 80 cases checked by hand one needed work | https://ahrefs.com/blog/multiple-rankings-study/ |
| Merging and pruning | Custom | Only stories without a comparison. No controlled test found | https://ahrefs.com/blog/content-pruning/ |
| Bought links | Official, all | Spam. Paid links need sponsored or nofollow | GD/essentials/spam-policies |

## Technical

| Rule | Level | What is known | Source |
| --- | --- | --- | --- |
| Canonical | Official, Google | A strong hint, not an order. Sitemaps are a weak one | GD/crawling-indexing/consolidate-duplicate-urls |
| hreflang | Official | Without a link back the pair is ignored, and each version lists itself. Yandex no longer reads it from sitemaps | GD/specialty/international/localized-versions, YA/yandex-indexing/locale-pages |
| lastmod | Official, Google | Used if it is consistently accurate | GD/crawling-indexing/sitemaps/build-sitemap |
| IndexNow | Official | Bing, Yandex and others. Google is not on the list | https://www.indexnow.org/faq |
| FAQ and HowTo | Official, Google | HowTo gone since September 2023, FAQ since 7 May 2026 | https://developers.google.com/search/updates |
| Types still shown | Official, Google | See the gallery, it changes | GD/appearance/structured-data/search-gallery |
| Speed | Official, Google | Used in ranking, weight not published, relevance matters more. No test of speed alone was found | GD/appearance/page-experience |
| Taking a page out | Official, Google | robots.txt hides the noindex, so the page can stay in results | GD/crawling-indexing/block-indexing |
| Deleted pages | Official, Google | 404 or 410 when there is no equivalent | GD/crawling-indexing/troubleshoot-crawling-errors |
| Lists and filters | Official, Google | Each page of a list has its own canonical | GD/specialty/ecommerce/pagination-and-incremental-page-loading |
| Text loaded by script | Official, Google | Google does not click or type; noindex may stop rendering | GD/crawling-indexing/javascript/javascript-seo-basics |
| Mobile page | Official, Google | The mobile version is the one that is indexed | GD/crawling-indexing/mobile/mobile-sites-mobile-first-indexing |
| Languages | Official, Google | No redirects by guessed language or IP | GD/specialty/international/managing-multi-regional-sites |
| Stars | Official, Google | Not for reviews of your own business on your own site | GD/appearance/structured-data/review-snippet |
| Pictures for Discover | Official, Google | 1200 px wide and max-image-preview:large | GD/appearance/google-discover |
| Moves | Official, Google | Redirects for at least a year, usually some weeks | GD/crawling-indexing/site-move-with-url-changes |

## Clicks and AI answers

| Rule | Level | What is known | Source |
| --- | --- | --- | --- |
| AI answers take clicks | Test | 1,065 people in the US, 2026: 38% fewer clicks on normal results where an AI Overview appeared. A draft, read through the press | https://www.searchenginejournal.com/ai-overviews-cut-organic-clicks-38-field-study-finds/573145/ |
| Do not use a general CTR curve | Data | Median at place 1 fell from 15.9% to 9.0% between early 2025 and mid-2026. Use the site's own | https://seranking.com/blog/google-organic-ctr-benchmarks/ |
| llms.txt, "chunking" | Official, Google | Ignored. Neither harm nor help | GD/fundamentals/ai-optimization-guide |
| Reports on AI answers | Official | Google: clicks and impressions by page, no queries. Bing: AI Performance | https://support.google.com/webmasters/answer/16984139, https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ |
| noarchive, nocache | Official, Bing | Keep a page out of Copilot, or limit it to address, title and snippet | BWG 10 |
| Key information first | Official, Bing | Near the top, no long introductions | BWG 18 |
| Controls | Official, Google | Google-Extended does not govern AI Overviews | GD/fundamentals/gen-ai-controls |
| Markup for AI citations | Data | 1,885 pages with new JSON-LD against 4,000 others: no gain | https://ahrefs.com/blog/schema-ai-citations/ |
| Tricks for AI answers | Data | Review of 45 studies, 2026: no stable effect across assistants | https://arxiv.org/pdf/2607.14035 |

## Measuring

| Rule | Level | What is known | Source |
| --- | --- | --- | --- |
| Expect most edits to do little | Test | 9 of 27 tests of one large customer were positive | https://www.searchpilot.com/resources/blog/seo-testing-and-speed |
| Wait after an update | Official, Google | At least a full week after it ended | GD/ranking/core-updates |
| Small or large drop | Official, Google | 2 to 4: no drastic action, do not change what does well. 4 to 29 and lasting: a deeper review of the whole site | GD/ranking/core-updates |
| Updates by date | Official, Google | Core updates 10–24 November and 2–18 December 2026, the next announced on 16 December for January 2027. An entry may begin with its announcement | https://status.search.google.com/incidents.json |
| Position checks by robots | Official, Google | Automated queries to Google without permission break its policy | GD/essentials/spam-policies |

## Not checked again

The second look at the documentation on 2026-12-28 opened about 60 of 168 Google pages and the whole Bing guidelines. Yandex sources and most studies were read once.

## Not settled

- How often Google rewrites titles: studies say 33% to 76%.
- Whether changing only the date helps: one tiny test says yes, Google says no. Do not do it.
- Whether results from Google tests hold for Yandex. No controlled Yandex test was found.
