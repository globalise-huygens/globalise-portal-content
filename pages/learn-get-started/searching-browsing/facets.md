---
title: "Filters & facets"
subtitle: ""
summary: "How to combine searches with filters and facets to narrow results."
type: "tutorial"
slug: "filters-and-facets"
status: "draft"

authors: []
datePublished: ""
dateUpdated: "2026-12-12"

featured: false

hero:
  src: ""
  alt: ""
  caption: ""
  credit: ""
  source: ""
  licence: ""

related: ["searching", "understanding-results"]
---

# Filters & facets

<!-- Sources: the search of the experimental portal (globalise-huygens/globalise-research-portal-experimental, branch search-vibe, version 1.0.1-e of 12 December 2026) and its MANUAL.md. -->

<!-- TODO: this page describes the new search. Publish it together with that search and the page Searching. -->

Next to the results of a search are the filters of the open tab, also called facets. They show how the results are spread over dates, places, types and other values, and let you narrow the results down by ticking a value. This page explains how the filters work, and how they differ from what you write in the search bar. How to write a search is explained in [Searching](/pages/learn-get-started/searching-browsing/searching.md); what the tabs and results show in [Understanding results](/pages/learn-get-started/searching-browsing/results.md).

## What you will learn

* which filters each tab has;
* how ticking values narrows the results down, and how two ticks combine;
* how to use the trees, the date and the globe;
* the difference between a filter and a term in the search bar, and how to turn one into the other.

## A filter or the search bar

The search bar and the filters do different things:

* **The search bar** says what you are looking for, on **all tabs** at once.
* **A filter** narrows down the results of the **open tab** only. Every tab keeps its own filters: go to another tab and back, and they are still there.

So a search for `place:Batavia` finds the documents, persons and ships of Batavia on their tabs, while the filter *Settlement: Batavia* on the Documents tab keeps only the documents sent from Batavia, and changes nothing on the other tabs.

## The filters of each tab

| Tab | Filters |
| --- | --- |
| Documents | Date, Archive, Document type, Settlement, Language, Settlement map |
| Persons | Date, Place, Occupation, Status, Identity, Relation, Polity, Place map |
| Places | Place type, Region, Country, Place map |
| Ships | Date, Any place, Voyage departure place, Voyage arrival place, Ship type, Owner, Place map |
| Organisations | Date, Place, Organisation type, Place map |
| Polities & rulers | Date, Place, Polity type, Dynasty type, Dynasty, Ruler, Place map |
| Conversions | Date, Place, Unit, Commodity, Place map |
| Concepts | Concept scheme, Collection |

A few of them need a word of explanation:

* **Any place**, on the Ships tab, is every place in the record of a ship, in any role: where it was built, bought, hired or lost, the place of its owner, and where its voyages started and ended. Voyage departure place and Voyage arrival place are the voyages alone.
* **Region**, on the Places tab, has the places a place lies in: tick *Maluku* for the places of Maluku.
* **Status**, on the Persons tab, lists what the reference data has: most of its values are occupations and ranks, which the data also gives as a status.
* **Settlement**, on the Documents tab, is the settlement a document was sent from: 35 settlements, for 226,263 of the 337,872 documents.
* **Concept scheme**, on the Concepts tab, is the thesaurus as a tree: the schemes, such as *Occupations* or *Commodities*, and the concepts below them.

## Ticking values

Tick a value to keep only the results with that value. The number behind a value is how many results it has, for your search and the other filters that are on.

* **Two values of one filter are alternatives**: the places *Melaka* and *Andaman and Nicobar* find the ships of either place.
* **Two filters narrow each other down**: a place and an owner find the ships of that owner with that place among their places.
* **The selected filters are shown above the results** as chips. Remove one with its ×, or all with **Clear … filters**; your search stays.

![The Ships tab without a search. In the filters, Any place has Melaka and Andaman and Nicobar ticked; the other filters are folded, and the Place map at the bottom shows a globe with dots in Asia and Africa. Above the results, the chips “Any place: Melaka” and “Any place: Andaman Islands”; the tab shows 609 ships.](https://id.globalise.nl/hdl:20.500.14722/static/media/filters-any-place-globe.png)
*Two places ticked in the filter Any place on the Ships tab: the 609 ships with either place. The chips above the results show what is filtered on, and the globe shows the other places of these ships.*

<video controls preload="metadata" poster="https://id.globalise.nl/hdl:20.500.14722/static/media/filters-tick-values-poster.jpg" src="https://id.globalise.nl/hdl:20.500.14722/static/media/filters-tick-values.mp4"></video>

*Screencast (30 seconds, no sound): on the Ships tab, values are found with the search field of the filters and ticked. Makassar in Any place leaves 6,297 of the 23,395 ships. Ambon in the same filter is an alternative: 6,988 ships, those of either place. The ship type sloop is another filter and narrows down: 456 ships. Every tick adds a chip above the results.*

### Trees

Most filters are trees: Archive, Document type, and every filter whose values are places or concepts of the thesaurus. Open a level with its arrow to see what is below it: *Central Java* has *Semarang*, *watercraft* has *sailing vessels*. The number of a level counts everything below it, and ticking a level filters on all of it.

* **"not further specified"** is the first row below a level, in slanted letters: the results whose record gives just that level. *steward* has the persons who are a *steward's mate*, and those whose record says just "steward".
* **A long list scrolls in its own frame.** The values with the most results come first, and what you ticked is always at the top. A list shows at most 1,000 values; find the others with the search field above the filters.

### The search field of the filters

**Search the filters**, above the filters, searches the values of all filters of the tab at once, also by their other names: `batavia` finds the place *Jakarta*, and `soldaat` the occupation *soldier*. Every word you type has to be in the value.

### Date

**Date** is a period of years from 1600 to 1824, set with the slider or the two fields. The bars show the number of results per 25 years; click a bar to select its years. The filter keeps what has dates that overlap the period; with all years selected, what has no date stays in the results. The period carries over to every tab that has dates. `year:1680-1690` in the search bar does the same on every tab.

### The globe

The last filter of every tab whose records have places is a globe: the **Settlement map** on the Documents tab, with a dot for every settlement that documents were sent from, and the **Place map** on the other tabs, with a dot for every place of the records.

* **The globe shows where the current results are**, with every filter that is on. The larger a dot, the more results it has.
* **Click a dot** to add its place to the filter, as a tick does. A selected dot is white with a dark ring; click it again to take it out.
* Drag to turn the globe, scroll to zoom, and point at a dot for the card of its place.

## Adding a filter value to the search

Every value of a filter has a **+** behind its number. It writes the value in the search bar, as a pill, and searches again. Use it to search the value on every tab, or to combine it with the rest of the search language, such as `OR`, `NOT` or `( … )~5`.

![The filters of the Persons tab, with “soldier” typed in the search field of the filters. The pointer is on the + behind the occupation soldier (318,866 persons), and a tooltip says: Adds soldier to the search bar, as profession:. It then searches every tab, which can find more than this value counts. A tick filters this tab only.](https://id.globalise.nl/hdl:20.500.14722/static/media/filters-add-to-search.png)
*The + of a filter value says what it adds to the search bar, and what that changes: a tick filters this tab, the + searches every tab.*

* **A pill can find more than the filter did.** It searches a field of the search bar, which can be about more than the filter is: the pill of a concept also finds its narrower concepts in every field of concepts, and on the Documents tab the mentions of it in the texts. The tooltip of the + says so.
* **Some filters have no +**, because the search bar has no field for them: Voyage departure place, Voyage arrival place, Country, the schemes of Concept scheme, and Collection. Tick their values to filter.
* The back button of the browser returns to the search before the +.

## On a phone and with the keyboard

* **On a phone** the filters are behind the button under the tabs. It opens them as a panel over the page; tick a value and the results behind it follow. The chips of the selected filters are at the bottom of the panel, and above the results.
* **With the keyboard**, Tab goes to the heading of a filter (Enter opens or closes it) and on to its values. The arrow keys move through the values, Space ticks the one that has the focus, and → opens a level.

## Further information

* [Searching](/pages/learn-get-started/searching-browsing/searching.md): how to write a search.
* [Understanding results](/pages/learn-get-started/searching-browsing/results.md): the tabs and the result list.
* [Reference data](/pages/research-responsibly/data/reference-data.md): where the places, types and concepts of the filters come from.
