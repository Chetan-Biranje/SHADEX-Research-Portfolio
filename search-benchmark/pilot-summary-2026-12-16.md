# Rank agreement on five documentation searches

Chetan Biranje · 16 December 2026 · Pilot notes

All three search engines returned the same target first. What happened at rank two?

I compared Bing, Brave and DuckDuckGo through Tapline on five documentation searches for Python and Zotero. Each query had a target URL selected in advance.

All 15 searches put that target first. For three of the five queries, Bing and DuckDuckGo also returned the same second URL. Brave’s second URL differed from Bing’s on all five.

The CSV example shows why that matters. Brave returned the official documentation again with a query parameter. Counting URLs alone can make a result list look more diverse than it is.

The pilot used 55 logged credits. One query was reported by Perplexity and four were run directly. These five queries cannot establish a winner. Next I’ll track distinct pages alongside exact URL matches.



| Query | Target | Same second URL on Bing and DuckDuckGo |
|---|---|---|
| Zotero quick start guide | https://www.zotero.org/support/quick_start_guide | Yes |
| Python json module documentation | https://docs.python.org/3/library/json.html | Yes |
| Python csv module documentation | https://docs.python.org/3/library/csv.html | Yes |
| Zotero collections and tags | https://www.zotero.org/support/collections_and_tags | No |
| Python pathlib documentation | https://docs.python.org/3/library/pathlib.html | No |

Rank one ignores a final slash. Rank two compares literal URLs. Neither measure tests whether two pages convey equivalent information. No repeated trials or latency measurements were made in this comparison.