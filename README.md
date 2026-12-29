# SameQuery: Search Console for AI assistants

A hosted, read-only MCP server that turns Google Search Console data into short answers. Ask why clicks fell, which pages to fix first and whether an edit helped.

This repository holds the connection files and three skills. The two about pages work without an account. The service itself runs at [samequery.com](https://samequery.com) and is not open source.

## Try it without an account

Give your assistant this address. It has every tool and an invented blog that lost visitors:

```
https://samequery.com/mcp/demo
```

Then ask: "Why did the blog lose visitors?"

`ai_access` reads real sites there too. Ask: "Which AI crawlers does example.com let in?"

## Connect your own sites

```
https://samequery.com/mcp
```

Sign-in is OAuth in the browser. Then add your sites from Search Console at [samequery.com/dashboard](https://samequery.com/dashboard). Google access is read-only. Choose which sites the assistant can read on the consent screen. When connecting before adding sites, access to future sites requires explicit consent. Review or revoke a connection on the AI assistant page.

| App | How |
| --- | --- |
| Claude Code | `claude mcp add --transport http samequery https://samequery.com/mcp` |
| Codex | `codex mcp add samequery --url https://samequery.com/mcp` |
| Gemini CLI | `gemini extensions install https://github.com/samequery/search-console-mcp` |
| Claude, ChatGPT, Cursor, VS Code | [Steps for each app](https://samequery.com/search-console-mcp) |

## Tools

| Tool | What it answers |
| --- | --- |
| `why_clicks_changed` | Why clicks fell or grew: the pages and searches behind it, the likely reasons, Google updates on those days, clicks from AI answers |
| `what_to_do` | What to fix first |
| `one_page` | One page: weeks, searches, its state in Google, edits |
| `search_data` | Any other question to Search Console, up to 16 months back |
| `ai_access` | Which AI crawlers may read a page of any public site |
| `site_health` | Pages missing from Google, broken links, speed on phones, what articles lack for Google Discover |
| `who_links` | Which sites link to yours and whether the links still work |
| `logged_changes` | Clicks before and after each edit |
| `list_sites`, `site_numbers`, `compare_with_others`, `plan`, `payment_link` | Sites, totals, what is usual elsewhere, prices |

All tools are read-only. Details for assistants: [llms.txt](https://samequery.com/llms.txt).

## Skills

| Skill | What for |
| --- | --- |
| `explain-search-traffic` | Why clicks changed and what to fix first |
| `improve-page-seo` | Rules for titles, texts, queries, links and markup, each with its source and how well it is proven |
| `get-into-google-discover` | What articles lack for Google Discover and Google News, with a script that measures the real pictures |

## Prices

The `payment_link` tool opens SameQuery to review the plan. Only the owner can start checkout in the workspace.

Connecting an assistant and importing by hand are free. Weekly imports and health checks cost $9 a month for one site, $19 for three or $59 for 25. [Compare the plans](https://samequery.com/pricing).

## Data

SameQuery cannot change your site or your Search Console. What is stored and how to delete it: [Data and privacy](https://samequery.com/privacy).

Questions or a wrong answer from a tool: open an issue or write to hello@samequery.com. Please leave private search data out of issues.

## Licence

The files in this repository are under the [MIT licence](LICENSE). It does not cover the hosted service or the SameQuery name and logo.
