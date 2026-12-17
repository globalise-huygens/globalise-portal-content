---
title: "Understanding results"
subtitle: ""
summary: "How to interpret search results, highlights, fields and rankings."
type: "tutorial"
slug: "understanding-results"
status: "published"

authors: []
datePublished: "2026-12-10"
dateUpdated: "2026-12-15"

featured: false

hero:
  src: ""
  alt: ""
  caption: ""
  credit: ""
  source: ""
  licence: ""

related: ["searching", "filters-and-facets", "bias-and-limitations"]
---

# Understanding results

<!-- Sources: the search of the experimental portal (globalise-huygens/globalise-research-portal-experimental, branch search-vibe, version 1.0.1-e of 12 December 2026) and its MANUAL.md. The numbers were counted on the documents index annotated-documents.2026.12.10 on 12 December 2026. -->

<!-- TODO: this page describes the new search. Publish it together with that search and the page Searching. -->

One search in Globalise looks in the documents and in the reference data at once. This page explains where the results are, what a result shows, and how to go from a result to the document and back. How to write a search is explained in [Searching](/pages/learn-get-started/searching-browsing/searching.md); how to narrow the results down in [Filters & facets](/pages/learn-get-started/searching-browsing/facets.md).

## Tabs

The tabs above the results show what your search found in each kind of data, with the number of results. A search opens on **Documents**; click another tab to see its results. The search stays the same, and the open tab is part of the address of the page, so a link opens the same tab.

A result on the Documents tab is a document, such as a letter, and not a scan. A document can run over many scans, and one scan can hold the end of one document and the start of the next.

![The row of tabs above the results of a search for the person Hendrick Swaardecroon: Documents (8,466) is open; the Persons tab has 1, Ships 0, Polities & rulers 1, and the other tabs a dash. Below, the first document, a resolution of Surat of 1700–1701, with three snippets in which Hendrik Zwaardecroon, Hendrik Zwaar „decroon and Hendrik Swaardecroon are marked.](https://id.globalise.nl/hdl:20.500.14722/static/media/results-tabs-and-snippets.png)
*The results of a search for the person Hendrick Swaardecroon, picked from the suggestions. The tabs show where else the search found something: his record on the Persons tab, a polity he ruled, no ships, and a dash where a tab cannot search a person. The snippets mark his name in the spellings that the data links to him.*

| Tab | What it lists | What a search finds there |
| --- | --- | --- |
| Documents | The documents of the archives, with snippets | The text, its mentions, the document descriptions and the translation |
| Persons | The persons of the reference data | Their names, and the persons with an occupation, status, appellation, place, polity or year that you search for |
| Places | The places of the gazetteer | Their names; a picked place with the places within it; the places of a polity; places of a type (`concept:`) |
| Ships | The ships | Their names, and the ships of a place (in any role, also as the start or end of a voyage), of an owner (`person:`, `organisation:`), of a type, or of a year |
| Organisations | The organisations | Their names, places, types and years |
| Polities & rulers | The polities, with their dynasties and rulers | Their names and those of their rulers; the polities a person ruled; places, types and years |
| Conversions | The conversions of money, weights and measures | Their names, places, units and commodities, and years |
| Concepts | The concepts of the thesaurus | Their labels in every language; the concepts of an occupation, status, appellation or document type |

* **Plain words are searched in the names of the records.** `batavia` finds the documents with that word, and the ships, places and persons called Batavia.
* **A place, person, organisation or concept is also searched in the records that name it.** `place:Batavia` finds the documents that mention Batavia, the places called Batavia, and the persons, ships, organisations and conversions that have Batavia among their places. `organisation:"Dutch East India Company"` finds the ships it owned, and `concept:fluyt` the ships of that type.
* **On the tabs with records, a place includes the places within it, and a concept the concepts below it.** `concept:watercraft` finds the ships of every type of watercraft. In the documents, a place is the place as it is tagged in the text.
* **A dash instead of a number** means that the tab cannot search this part of your search: `doctype:letter` says nothing about ships, so the Ships tab shows "Ships (–)". Words close together, `NOT IN` and `translation:` are about the text of documents, so the other tabs show the dash for them. Point at the tab, or open it, to read why.
* **0** means that the tab searched and found nothing. **A question mark** means that its count could not be made; the other tabs still show theirs.
* **The tabs that are not open show a rounded number**, such as "(~ 45k)". Point at a tab for its exact number.
* **Without a search, a tab lists all its records.** The tiles of *Browse by type* in the catalogue open these lists, which the filters narrow down.

### What the numbers count

* **The number on the Documents tab counts documents, not mentions.** A document counts once, whether your search finds one mention in it or a hundred. How many marked words a document has is shown under its snippets ("3 of 175 snippets · 365 hits").
* **A mention on a scan that two documents share is found twice**, once in each document (see [Snippets](#snippets)).
* **The numbers do not say how often something occurs in the archive.** Many documents are in the corpus more than once: a letter from Asia was often sent both to the Amsterdam and the Zeeland Chamber, and both copies were kept. A name or word is also written in many spellings, of which a search finds only those it knows (see [Searching](/pages/learn-get-started/searching-browsing/searching.md#spelling-variants-and-query-expansion)), and text recognition misreads some words. Counting mentions is therefore hard, and a count can come out too high as well as too low. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#searching-and-interpreting).

## The result list

Every tab lists its results in the same way: on the left the type and the date, then the name as the title, and one more line. Click the title to open the object card of a record; a document opens in the viewer.

| Tab | Date | Line under the title |
| --- | --- | --- |
| Documents | The date of the document, or its first and last date | The number of scans, the settlement it was sent from, and its place in the archive; then the snippets |
| Persons | The years in which the sources say something about the person: when the person appears in the archive, not how long the person lived | Occupations, then statuses |
| Places | – | The type of place, and the place it is part of |
| Ships | The first and last year that the index has of the ship and its voyages | The type of ship |
| Organisations | The years in which the sources describe the organisation | The type of organisation |
| Polities & rulers | Years | The type of polity |
| Conversions | Years | – |
| Concepts | – | Its other labels, in every language |

* **Point at the settlement of a document**, or click it, for the card of that place. Point at the place in the archive for all its levels.
* **A record without dates or types shows none.** At most three values are listed on the line, then "+2" for the others; the object card has them all.

### Order and pages

Next to the number of results you choose the order:

* **Relevance**: the best match first;
* **Date**: the oldest first; press it again for the newest first. Results without a date come last;
* **Inv. no.**, for documents: the order of the archive, by inventory number and within a volume by scan. Press it again for the last volume first.

A page has ten results, or 25 or 50 if you choose so. Below the list you page through the results as through the scans in the viewer, or type the number of a page. A search can be paged through up to its 10,000th result; narrow it down for the others.

## Snippets

A document shows its first three snippets, in the order of its text. A snippet is about 200 characters of the text with the marked word in the middle, and says on which scan it is ("Scan 95").

* **What is marked** is what your search found: a word you typed and its spelling variants, what a wildcard or `~` found, the mentions a pill or a field found, and both sides of a search for words close together. With spelling variants switched on, a marked word may be a variant rather than the word you typed (see [Searching](/pages/learn-get-started/searching-browsing/searching.md#spelling-variants-and-query-expansion)).
* **More snippets.** The line under them says how many there are, and how many marked words ("3 of 175 snippets · 365 hits"). **Show all** lists every snippet of the document.
* **A scan that two documents share.** A scan can hold the end of one document and the start of the next, and both documents then have the text of that scan. A snippet from such a scan says so, for example "Scan 156 · also in the previous document", because the same passage, and the same mention, is then in both results.
* **Snippets of the translation.** When your search has `translation:( … )`, a document shows the snippets of its English translation first, and every snippet says which text it is from: "English translation · scan 12" or "Original · scan 3". The translations were made by a language model and were not checked: check the Dutch text before you rely on them.

## From a result to the viewer and back

Click a snippet to open the document in the viewer at that scan, with the marked word highlighted and the other hits of your search in the document marked too. The bar at the bottom of the viewer ("Search hits 1 of 57") steps through them. A snippet of the translation opens the scan with the translation next to it.

**← Search results**, at the start of the bottom bar, takes you back to the result list from wherever you are in the viewer, also after other scans or hits. The list opens where you left it, with the snippet you opened in the middle of the page and marked with a bar. The back button of the browser does the same. With the keyboard, the first stops of Tab in the viewer are **Back to search results**, **Skip to the scan navigation** and **Skip to the next search hit**.

<video controls preload="metadata" poster="https://id.globalise.nl/hdl:20.500.14722/static/media/results-viewer-and-back-poster.jpg" src="https://id.globalise.nl/hdl:20.500.14722/static/media/results-viewer-and-back.mp4"></video>

*Screencast (19 seconds, no sound): in the results for Hendrick Swaardecroon, the snippet of scan 97 is clicked. The viewer opens the document at that scan, with the name marked in the transcription and “Search hits 4 of 384” in the bottom bar. **← Search results** brings back the list where it was, with the opened snippet marked with a bar. The second or so that the viewer takes to load is cut from the video.*

### In the viewer

On a wide screen the viewer has the scan and its text side by side; in a window of 1,024 pixels or narrower, the text is below the scan. The buttons at the top change that:

* **Scan** and **Text** show or hide each pane. One of them stays.
* **Swap scan and text** (the arrows next to them) puts the text on the left and the scan on the right, or back.
* Above the text, three buttons choose how to read it: **Line by line** (the default, easy to read, with the tagged words coloured), **Page layout** (the lines placed as on the page) and **Translation** (the English translation of the scan, made by a language model and not checked).

<video controls preload="metadata" poster="https://id.globalise.nl/hdl:20.500.14722/static/media/results-viewer-panes-poster.jpg" src="https://id.globalise.nl/hdl:20.500.14722/static/media/results-viewer-panes.mp4"></video>

*Screencast (31 seconds, no sound): scan 97 of inventory 1659 in the viewer. **Text** hides the text and the scan fills the viewer; **Scan** does the same the other way round. **Swap scan and text** puts the text on the left and back. Above the text, **Page layout** places the lines as on the page, **Translation** shows the English translation, and **Line by line** goes back to the transcription.*

## When there are no results, or something goes wrong

* **"No documents found."** (or persons, ships, …): the search ran and found nothing. Use fewer words or a wildcard, or look at the numbers on the other tabs.
* **A part of the page that gets no answer** within ten seconds, or fails, says so, with **Try again**.
* **"Search result could not be located"** in the viewer: the viewer could not find the hit of the snippet. Step through the hits with the bar at the bottom.
* **A few documents open on the wrong scan.** For some documents of inventory numbers 1584 to 2041 the data that places a text on its scans is wrong.

A search that finds nothing does not prove that something is not in the archive. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#searching-and-interpreting).

## Further information

* [Searching](/pages/learn-get-started/searching-browsing/searching.md): how to write a search.
* [Filters & facets](/pages/learn-get-started/searching-browsing/facets.md): narrowing the results down.
* [Reference data](/pages/research-responsibly/data/reference-data.md): the records on the tabs other than Documents.
