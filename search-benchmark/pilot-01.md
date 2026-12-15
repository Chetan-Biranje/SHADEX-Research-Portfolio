# Can three search APIs find the same official guide?

Chetan Biranje · ShadeX · 16 December 2026 (IST)

I used Perplexity with the Tapline API connector. The table transcribes its reported output. Raw API payloads were not retained. The three calls cost a reported 11 Tapline credits.

## Method

Query each engine once with `Zotero quick start guide`. Inspect the first three organic links. The predefined target is [A](https://www.zotero.org/support/quick_start_guide). Ignore a final slash only. A missing target scores zero for reciprocal rank. Report failed calls separately and exclude them from the rank calculation. No retries.

| Engine | Rank 1 | Rank 2 | Rank 3 | Credits |
|---|---|---|---|---:|
| Bing | A | B | C | 4 |
| Brave | A | D | B | 5 |
| DuckDuckGo | A | B | C | 2 |

- A — https://www.zotero.org/support/quick_start_guide
- B — https://www.zotero.org/download/promote/quick_start_guide.pdf
- C — https://mym.cdn.usa.edu/USA/Library/Zotero_Basics.pdf
- D — https://www.zotero.org/support/

All three ranked the target first. Brave returned the support index second. The other two returned a PDF. This is one navigational query. It cannot establish which engine performs best across topics. Locale, personalization and index versions were not controlled.

## Next experiment

Freeze a list of targets before querying. Include citation management, Python documentation and open research infrastructure. Rotate engine order. Log timestamp, query, target, endpoint, status, ordered URLs, credits and errors. Compare success rate, hit rate at three, mean reciprocal rank and credits per successful retrieval. Keep repeated runs separate from new queries.
