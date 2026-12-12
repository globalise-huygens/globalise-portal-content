---
title: "Searching"
subtitle: ""
summary: "How to search the Globalise portal using full text, metadata and entities."
type: "tutorial"
slug: "searching"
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

related: ["filters-and-facets", "understanding-results", "bias-and-limitations", "reference-data"]
---

# Searching

<!-- Sources: the search of the experimental portal (globalise-huygens/globalise-research-portal-experimental, branch search-vibe, version 1.0.1-e of 12 December 2026) and its MANUAL.md; glob-portal-infomodel#122 (search design) and #124 (this page). The search runs on the documents index annotated-documents.2026.12.10 (337,872 documents). The numbers on this page were counted on that index on 12 December 2026, without spelling variants. -->

<!-- TODO: this page describes the new search: the search bar with suggestions, the + menu, the tabs and the query language of glob-portal-infomodel#122. Publish it together with that search. -->

Globalise has one search bar for the transcriptions of the archives of the Dutch East India Company (VOC), the people, places, events and other things that were recognised in them, the descriptions and English translations of the documents, and the reference data. This page explains how to write a search, from a single word to a combination such as *arrivals mentioned close to Batavia in the 1680s*, and where to find the results.

## What you will learn

* what the search bar searches, and what the tabs of the results show;
* how to search for words, also in other spellings;
* how to search for people, places, ships, events and other mentions, by name or as one known record;
* how to limit a search to certain documents, and how to search the English translations;
* how to combine all of these, and what the search can and cannot tell you;
* how the search bar helps you, also on a phone, with the keyboard and with a screen reader.

## What you are searching

A search can look in five kinds of data. It helps to keep them apart.

* **The text**: the transcriptions of the documents. A computer model made them, and they contain errors. A plain word in your search is looked up here. This is full-text search.
* **Mentions**: the words in the text that computer models tagged as the name of a person, a place or a ship, an occupation, a commodity, an event, and other kinds of things. Where the data knows what a word refers to, it is also linked to a record of the [reference data](/pages/research-responsibly/data/reference-data.md) or to a concept of the thesaurus. You search mentions with a **field**, such as `place:`. The models miss some mentions and tag others wrongly.
* **Document descriptions**: the title, dates, type and language of a document, the settlement it was sent from, and its place in the archive. You search these with a field as well, such as `title:`.
* **The English translations** of the documents, made by a language model and not checked. You search these with `translation:( … )`.
* **The reference data**: the records of persons, places, ships, organisations, polities, conversions and concepts. The same search looks in their names and fields, and shows what it finds on the [tabs](#tabs) above the results.

## A first search

Type a word in the search bar and press Enter. The result list shows the documents that contain the word. Each has snippets of the text with the word marked, and the scan it is on. Click a snippet to open the document at that scan.

Three aids help you write a search.

**Suggestions.** While you type, the bar lists what the reference data knows by that name, with the number of documents for each. Pick a suggestion and it becomes a labelled block in the bar, a *pill*. The pill stands for that one person, place, ship or concept, and finds the words of the texts that are linked to it, in any spelling. *Batavia*, for example, is one of the names of the place *Jakarta*. Click a pill to see which record it stands for, and to search for its name as words instead.

**The + menu.** The **+** at the start of the bar opens a menu with everything on this page. Click an item to add it to your search. Point at an item to read what it does and to try an example. Under *Mentions & records*, click a thing, such as *Person* or *Event*, to see its fields, the ways to search it and the values you can choose from.

**The sentence under the bar.** One line under the bar reads your search back in plain words. `(place:Batavia event:Arriving)~5`, for example, reads "Documents with “Batavia” (as a place) within 5 words of the event “Arriving”". Read it before you search: when it does not say what you meant, the search is not written as you meant it.

## Words in the text

| You write | It finds documents with |
| --- | --- |
| `paard` | the word *paard* |
| `paard zadel` | both words, anywhere in the document |
| `"wilde paarden"` | exactly these words, in this order |
| `"wilde paarden"~1` | these words with at most one other word between them. A higher number allows more words between them, and another order |
| `paar*` | words that start with *paar*, such as *paard* and *paarden* |
| `*paard*` | words with *paard* anywhere in them, such as *rijpaarden* |
| `p?ard` | `?` stands for exactly one letter: *paard*, *peard* |
| `paerd~1` | words that differ by one letter from *paerd*; `~2` allows two, which is the most |
| `gouverneur-generaal` | the two parts of the word next to each other, as `"gouverneur generaal"` does |
| `1680` | the number *1680* in the text. For documents of a year, use `year:1680` |

Capitals make no difference. Plain words are also searched in other spellings (see [Spelling variants and query expansion](#spelling-variants-and-query-expansion)). A phrase in quotes and a word with `*`, `?` or `~` are searched as you wrote them.

## People, places and other mentions

Write the name of a field, a colon and a value. `place:batavia` finds *batavia* where it is tagged as the name of a place, and not where it is the name of a ship. A value of more than one word needs quotes: `person:"jan pietersz"`.

| Field | It finds | Example |
| --- | --- | --- |
| `person:` | the name of a person | `person:"Hendrick Swaardecroon"` |
| `profession:` | an occupation, rank or title, or a more specific one | `profession:koopman` |
| `status:` | a status of a person, such as enslaved | `status:slaaf` |
| `identity:` | an ethno-religious appellation | `identity:moor` |
| `attribute:` | another attribute of a person: a form of address, a gender, a family relationship | `attribute:weduwe` |
| `place:` | the name of a place | `place:batavia` |
| `origin:` | a word that is derived from the name of a place: a people, or where goods come from | `origin:javaan` |
| `ship:` | the name of a ship | `ship:mijdrecht` |
| `shiptype:` | a type of ship or boat, or a more specific one | `shiptype:jacht` |
| `organisation:` | an organisation | `organisation:compagnie` |
| `polity:` | a word that is linked to a polity | `polity:Mataram` |
| `commodity:` | a commodity, or a more specific one, and the words that say its quality | `commodity:nagelen` |
| `document:` | a document that the text mentions, such as an instruction | `document:instructie` |
| `event:` | an event of a class, or of a whole category | `event:Arriving` |
| `concept:` | a concept of the Globalise thesaurus, wherever a word is linked to it | `concept:koopman` |

### By name or as one known record

A field can be used in three ways. They answer different questions, so choose on purpose. The sentence under the bar says which one your search is.

| You want | You write | It finds |
| --- | --- | --- |
| one known person, place, ship or concept | the field, a few letters, and a pick from the suggestions | the mentions that the data links to that record, in any spelling, and nothing else. For a person, a place and a ship these are the mentions listed under *References* on the object card of the record |
| a name, whoever it is | `person:swaardecroon`, or `person:swaard*` for every name with a word starting with *swaard* | the word wherever it is tagged as a name of a person, linked to a record or not, in this spelling only |
| any mention of one kind | `person:*`, `place:*`, `event:*` | every word that is tagged as a person, a place or an event |

A picked person, for example, reads "the person “Hendrick Swaardecroon” (linked mentions)" under the bar, and finds him also where he is written *Zwaardecroon* or *Swaerdekroon*. A mention of him that the data did not link is not found that way. Click the pill and choose **Any person whose name contains …** to search his name as words instead.

Together with a plain word, which is looked up in all of the text, these are the four ways to search. All four can be combined, as described below. The + menu lists the three ways under *Search for* when you click a thing.

Good to know about these fields:

* **Concepts include what is below them.** `profession:koopman` also finds more specific occupations, such as *opperkoopman*, and the sentence under the bar says so: "with narrower concepts". A value that you type in `profession:`, `status:`, `identity:`, `attribute:`, `shiptype:`, `commodity:` or `document:` is looked up among the concepts of that kind, and is also found as the word itself in a mention of that kind. After these fields, and after `event:` and `concept:`, the suggestions show the whole list, level by level.
* **Events are the classes of the event ontology.** `event:` takes one of the 75 classes, such as *Arriving*, *Buying* or *Besieging*, or one of the seven categories, such as `event:"Movement & transport"`, by its English or Dutch label (`event:aankomst`). Dynamic events change a situation, such as *Arriving*; static events are situations that hold for some time, such as *Being at a place*. The + menu lists the two kinds apart for each category. See the [Event ontology](/pages/research-responsibly/data/event-ontology.md).
* **Appellations are those of the VOC.** `identity:` searches the terms that the VOC used for ethnic and religious groups, such as *Chinees* or *Moor*. They are not how people described themselves. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md).
* **Polities are found where a word is linked to them.** The texts have no kind of mention for polities, and few words are linked to one. `polity:Mataram` finds the words linked to every polity with that name, or with a dynasty or ruler of that name. For the name as words, write `organisation:Mataram` or `place:Mataram`.
* **Organisations are hardly linked.** Only a few thousand documents link a mention to the Company or the Heren XVII. A picked organisation finds those few, and its card says so. Search an organisation by name: `organisation:compagnie`.
* **Origins are not only people.** `origin:` finds words such as *Javaan*, *Chineesen* and *bengaals*. The data links them to a place, but does not say whether the word is about a person, cloth or a ship. Pick a place after `origin:` to find every such word for that place.

## Certain documents only

These fields search the metadata of a document: what is known about the document as a whole, not what is written in it. Add them to a search to limit it, or use them on their own.

| Field | It finds documents | Example |
| --- | --- | --- |
| `title:` | with these words in their title | `title:missive` |
| `year:` | whose dates overlap this year, or a period | `year:1680` or `year:1680-1690` |
| `doctype:` | of this type, or of a type below it, such as a kind of letter | `doctype:letter` |
| `settlement:` | sent from this settlement | `settlement:Ternate` |
| `language:` | in this language, by its English name or its three-letter code | `language:French` |
| `inventory:` | in the volume with this inventory number | `inventory:1053` |
| `archive:` | with these words in the description of their part of the archive | `archive:"kamer zeeland"` |

After `settlement:` and `language:` the suggestions list all 35 settlements and the 22 languages at once, with their numbers of documents. 292,284 of the 337,872 documents have a document type, 226,263 a settlement. Nearly all documents are in Dutch; a document can have more than one language.

You can also limit a search with the filters next to the results; see [Filters](#filters).

## The English translations

Every document has an English translation, made by a language model and not checked. `translation:(pepper cloves)` finds documents with both words in their translation. Between the brackets you can use words, phrases, `OR`, `NOT`, wildcards and `( … )~N`. The rest of your search looks in the original, so `translation:((pepper cloves)~5) place:Batavia` finds *pepper* near *cloves* in the translation and Batavia as a place in the Dutch text.

* The translation is not tagged: a field such as `place:` cannot be used inside the brackets, and the bar says so.
* The words are searched as they are written, without spelling variants and without English word endings: `translation:(pepper)` does not find *peppers*. Write `translation:(pepper*)` for both.
* A snippet of the translation says so ("English translation · scan 12"), and opens the viewer with the translation next to the scan.

## Combining

Everything above can be combined: words, mentions, document fields and the translation.

| You write | It finds documents with |
| --- | --- |
| `paard zadel` or `paard AND zadel` | both |
| `paard OR ezel` | one of them, or both |
| `paard NOT zadel` | *paard*, and not *zadel* |
| `(paard OR ezel) zadel` | *zadel*, and *paard* or *ezel*. Brackets keep terms together |
| `(paard zadel)~5` | both, at most five words apart, in any order |
| `(place:Batavia event:Arriving)~5` | Batavia as a place, at most five words from an arrival |
| `(profession:koopman place:Batavia)~5` | a merchant within five words of Batavia |
| `batavia NOT IN place` | *batavia* where it is not tagged as a place: a ship, or part of another name |
| `settlement:Ternate slav* year:1680-1690` | a word that starts with *slav*, in documents sent from Ternate in the 1680s |

Write `AND`, `OR`, `NOT` and `NOT IN` in capitals. In small letters they are ordinary words: `paard or ezel` also searches for the word *or*, and a note under the bar says so. A minus sign does not leave a word out, as it does in some other search engines: write `NOT zadel`, not `-zadel`.

`OR` binds before the space between terms: `paard OR ezel zadel` means `(paard OR ezel) zadel`.

Close together, with `( … )~N`, works for words and for mentions. It does not work for document fields, because a title or a year is not a place in the text. Put those after the brackets: `(place:Batavia event:Arriving)~5 year:1680-1690`.

### An example, step by step

To find arrivals that are mentioned close to Batavia in the 1680s, without typing the syntax:

1. Click **+**, then **within N words**. The bar now has `( )~5`.
2. Click **Place**, type *batavia* and pick *Jakarta* from the suggestions.
3. Click **Event**. The menu lists the categories of events; open *Movement & transport* and click *Arriving*.
4. Click `year:` and type `1680-1690`. The menu puts it after the brackets.
5. Press Enter.

In the + menu, the items under *Combine* also work on a part of your search that you have selected. Select two terms and click **OR** to put it between them.

## Tabs

One search looks in everything at once. The tabs above the results show what it found in each kind of data, with the number of results. A search opens on **Documents**; click another tab to see its results. The search stays the same, and the open tab is part of the address of the page, so a link opens the same tab.

| Tab | What it lists | What a search finds there |
| --- | --- | --- |
| Documents | The documents of the archives, with snippets | The text, its mentions, the document descriptions and the translation, as described above |
| Persons | The persons of the reference data | Their names, and the persons with an occupation, status, appellation, place, polity or year that you search for |
| Places | The places of the gazetteer | Their names; a picked place with the places within it; the places of a polity; places of a type (`concept:`) |
| Ships | The ships | Their names, and the ships of a place (in any role, also as the start or end of a voyage), of an owner (`person:`, `organisation:`), of a type, or of a year |
| Organisations | The organisations | Their names, places, types and years |
| Polities & rulers | The polities, with their dynasties and rulers | Their names and those of their rulers; the polities a person ruled; places, types and years |
| Conversions | The conversions of money, weights and measures | Their names, places, units and commodities, and years |
| Concepts | The concepts of the thesaurus | Their labels in every language; the concepts of an occupation, status, appellation or document type |

* **Plain words are searched in the names of the records.** `batavia` finds the documents with that word, and the ships, places and persons called Batavia.
* **A place, person, organisation or concept is also searched in the records that name it.** `place:Batavia` finds the documents that mention Batavia, the places called Batavia, and the persons, ships, organisations and conversions that have Batavia among their places. `organisation:"Dutch East India Company"` finds the ships it owned, and `concept:fluyt` the ships of that type.
* **On the tabs with records, a place includes the places within it, and a concept the concepts below it.** `concept:watercraft` finds the ships of every type of watercraft.
* **A dash instead of a number** means that the tab cannot search this part of your search: `doctype:letter` says nothing about ships, so the Ships tab shows "Ships (–)". Words close together, `NOT IN` and `translation:` are about the text of documents, so the other tabs show the dash for them. Point at the tab, or open it, to read why.
* **0** means that the tab searched and found nothing. **A question mark** means that its count could not be made; the other tabs still show theirs.
* **Without a search, a tab lists all its records.** The tiles of *Browse by type* open these lists, which the filters narrow down.

Click the title of a record to open its object card; a document opens in the viewer.

## Results

A page lists ten results, or 25 or 50 if you choose so. Next to the number of results you choose the order: **Relevance**, **Date** (press again for the newest first) and, for documents, **Inv. no.**, the order of the archive.

A document shows the date, its title, the number of scans, the settlement it was sent from and its place in the archive, and its first three snippets. A snippet is about 200 characters of the text with the marked word in the middle, and says on which scan it is. **Show all** lists every snippet. A scan can hold the end of one document and the start of the next; a snippet from such a scan says so, for example "Scan 92 · also in the next document", because the same passage is then in both results.

Click a snippet to open the viewer at that scan, with the hit marked. The bar at the bottom of the viewer steps through all hits of your search in the document. **← Search results**, at the start of that bar, takes you back to the result list, with the snippet you opened in the middle of the page. The back button of the browser does the same.

## Filters

Next to the results are the filters of the open tab. They narrow down that tab only; the search in the bar is for all tabs.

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

* **Tick a value** to keep only the results with that value. Two values of one filter are alternatives; two filters narrow each other down.
* **Most filters are trees**: open a level to see what is below it, and tick a level for everything below it.
* **The globe** shows where the current results are: the settlements of the documents on the Documents tab (*Settlement map*), the places of the records on the other tabs (*Place map*). The larger a dot, the more results. Click a dot to add its place to the filter; click a selected (white) dot to take it out.
* **The search field above the filters** searches the values of all filters of the tab at once, also by their other names: `batavia` finds the place *Jakarta*.
* **The + behind a value** adds it to the search bar as a pill, so that it is searched on every tab and can be combined with the rest of a search. A pill can find more than the filter did: it searches a field, which can be about more than the filter is. The tooltip of the + says so. Voyage departure place, Voyage arrival place, Country, the schemes of Concept scheme and Collection have no +: the search bar has no field for them.

## When the search bar marks a problem

The bar reads your search while you type, and underlines what it cannot read. The message under the bar says what is wrong and how to write it.

* With an **error**, the search is not run until you have corrected it. Examples are a bracket that is not closed, `timmerman~5` (a word can differ by two letters at most), and `event:feest`, which is not an event class.
* With a **note**, the search is run in the way the note says. For example, a comma between words is ignored, `or` in small letters is searched as a word, and `country:Indonesia` (from an old link) is searched as text, because `country:` is not a field.

A search that takes too long is stopped after a few seconds, with a message that says what to change. This happens with a very broad wildcard, such as `*a*`. Add more letters.

The page does not keep you waiting without a word. When a part of it gets no answer within ten seconds, or a request fails, that part says so. **Try again**, next to the message, sends the request again.

## On a phone, with the keyboard or with a screen reader

* **On a phone** the page is one column. The filters are behind the button under the tabs, and the buttons of the bar are in one menu, under the magnifying glass. The bar and the tabs go away while you scroll down, and come back when you scroll up.
* **With the keyboard**, Tab moves from one part of the page to the next, and the arrow keys move within a part. In the suggestions, the down and up arrows choose and Enter picks. In a filter, Space ticks the value that has the focus. Alt+↓ next to a pill opens its card.
* **In the viewer**, the first stops of Tab are **Back to search results**, **Skip to the scan navigation** and **Skip to the next search hit**.
* **A screen reader** reads the sentence under the bar as the description of the search bar. It reads the messages about a search when they appear, and the number of results when a search is done.

See the [Accessibility statement](/pages/footer/accessibility.md) for Globalise as a whole.

## Spelling variants and query expansion

<!-- Sources: Kweepeer README and man pages (https://github.com/knaw-huc/kweepeer); issue globalise-huygens/glob-portal-infomodel#97; responses of the production service https://kweepeer.globalise.nl, retrieved 2026-11-13. -->

The archives of the Dutch East India Company (VOC) were written before Dutch spelling was standardised. The same word can appear as *kruidnagel*, *kruydnaghel* or *crujdnaeghelen*. The automatic transcription adds variants of its own: misread letters, or punctuation attached to a word. If you search for one spelling only, you miss passages that use another.

The portal therefore **expands** the words in your search with other spellings and word forms. It keeps the word you typed and adds the expansions as alternatives, so a passage is found if it contains any of them. The expansions come from two sources.

**Historical spellings from the INT Historical Lexicon.** This lexicon of the [Instituut voor de Nederlandse Taal](https://ivdnt.org/) lists how Dutch words were spelt and inflected in historical texts. For each word in your search, the portal adds all the forms the lexicon gives. These are reliable, but the lexicon covers general historical Dutch: it does not know every word used in the VOC archives.

**Spellings from the VOC archives, found with word embeddings.** The second source is a model trained on the transcriptions of the VOC archives themselves. It has learned which words occur in similar contexts, and for each word in your search it adds the ten words that are most similar. Because it learned from the transcriptions, it finds spellings that occur in this archive, including words that the automatic transcription misread. But words that occur in similar contexts are not always the same word: the model also suggests related words with a different meaning.

### Examples

| You search for | INT Historical Lexicon adds | Word embeddings add (a selection) |
| --- | --- | --- |
| *kruidnagel* (clove) | *crujdnaeghelen, kruidnagelen, kruydnaghel, kruyt-nagelen* | *kruidnagelen, kruidt, kruid, buskruidt, kruidtoren, kruidkamer* |
| *nagel* (nail, clove) | 21 forms, such as *naegel, naeghel, naghel, naghelen, nagle, negele* | *nagul, nagell, nagelbom, nagelBoomen* |
| *slaaf* (enslaved person) | *slaaven, slaef, slaeve, slave, slaven* | *slaaff, slaav, slaafe, slaef, Claaf* |
| *verongelukt* (wrecked, perished) | nothing | *verongeluckt, verongelukde, verongeluken, verongeluk* |

These examples show the strengths and weaknesses of each source:

* The lexicon gives genuine historical spellings, such as *kruydnaghel* and *slaeve*, but has nothing for *verongelukt*.
* The word embeddings find spellings the lexicon does not have, and misreadings of the automatic transcription, such as *Claaf* for *slaaf*.
* The word embeddings also suggest words that do not mean the same thing. For *kruidnagel* they suggest *buskruidt* (gunpowder) and *kruidtoren* (powder magazine), because these share part of the word. A search for cloves would then also find passages about gunpowder.

The expansions may change when the lexicon or the model is updated.

### Choosing which expansions to use

The portal shows which words in your search were expanded, and with which forms. You decide which expansions to use. You can switch expansion on or off:

* for each word in your search;
* for each source (the INT Historical Lexicon or the word embeddings);
* for each expanded form.

The sentence under the bar says how many variants are searched for each word, "“peper” (+12 variants)", and a line next to it names the words: "Also searching variants of paard +29".

1. Click **Show variants** to see the forms for each word, grouped by source.
2. Untick a form, a source or a whole word to search without it. The results change at once.
3. Untick **Expand words**, in front of the line, to search only the words as you typed them. What you had unticked is kept for when you switch it on again.

<!-- TODO: add a screenshot of the list of variants once the interface is final. -->

Switch expansions off when they bring in words with another meaning, as with *kruidnagel* above, or when you are interested in one particular spelling. Leave them on when you want to find as many passages as possible, for example when you explore a subject or count how often something is mentioned.

Only plain words are expanded, and of a search with more than fifty of them, such as a pasted sentence, the first fifty. A phrase in quotes, such as `"wilde paarden"`, is searched exactly as you wrote it. So is a word with `*`, `?` or `~`, the value of a field, as in `person:coen`, and the words of the translation. Put a single word in quotes, `"paard"`, to search that word without its variants. When you search for a person, place or other record chosen from the suggestions, the portal searches for that record, not for its name as a word.

### Good to know

* Expansion does not find every variant. If you know other spellings, add them to your search yourself, with `OR` or with a wildcard.
* Check the results. With expansions switched on, highlighted words in the results may be expansions rather than the word you typed.
* A search that finds nothing, even with expansion, does not prove that something is not in the archive. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#query-expansion).

The query expansion is done by Kweepeer, software developed for Globalise by the KNAW Humanities Cluster. See [Technical documentation](/pages/research-responsibly/data/technical-documentation.md#query-expansion) for how it works.

## What a search can and cannot tell you

* **The text was read by a computer.** A word that was misread is not found by its correct spelling. Spelling variants, `~1` and wildcards find some misreadings, not all.
* **Mentions were tagged by a computer.** `place:batavia` finds what the model tagged as a place. It misses mentions that the model did not recognise, and it includes words that the model tagged wrongly. Compare with the plain word, or use `batavia NOT IN place` to see what was left untagged.
* **Not everything is linked.** A suggestion that you pick finds the mentions that were linked to that record. A person who is mentioned but not linked is found by name only. Few words are linked to a polity, and fewer still to an organisation.
* **The translations were made by a computer** and were not checked. A hit in a translation is not a reading of the source: check the Dutch text.
* **Some things cannot be searched yet**: a region by its name (use its filter), a quantity or a date that is tagged in the text, and the headers or margins of a page separately.
* **Nothing found is not proof of absence.** The archive is incomplete, and so is its processing. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#searching-and-interpreting).

Globalise keeps the searches that are run, without anything that says who searched. See the [privacy statement](/pages/footer/privacy.md#what-is-kept-of-your-searches).

## Further information

* [Filters & facets](/pages/learn-get-started/searching-browsing/facets.md): narrowing a search with the filters next to the results.
* [Understanding results](/pages/learn-get-started/searching-browsing/results.md): what a result and its snippets show.
* [Reference data](/pages/research-responsibly/data/reference-data.md): the persons, places, ships and concepts that the suggestions come from.
* [Event ontology](/pages/research-responsibly/data/event-ontology.md): the classes and categories of events.
* [Using Globalise with an AI assistant](/pages/learn-get-started/ai-assistant.md): searching in your own words.
