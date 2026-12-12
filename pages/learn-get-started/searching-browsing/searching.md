---
title: "Searching"
subtitle: ""
summary: "How to search the Globalise portal using full text, metadata and entities."
type: "tutorial"
slug: "searching"
status: "draft"

authors: []
datePublished: ""
dateUpdated: "2026-12-04"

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

<!-- Sources: the search of the experimental portal (globalise-huygens/globalise-research-portal-experimental, branch search-vibe, tasks 2 to 12) and its MANUAL.md; glob-portal-infomodel#122 (search design) and #124 (this page). Every example was run against the live index between 2 and 4 December 2026. -->

<!-- TODO: this page describes the new search: the search bar with suggestions, the + menu and the query language of glob-portal-infomodel#122. Publish it together with that search. -->

<!-- TODO: update when the new documents index is in. Expected to change: document types (now only a few documents have one), the events (the index has the event types of an earlier version of the event ontology, grouped in the seven categories of the Event ontology page; the search does not have the classes of that page yet), `polity:` (now searched through place names), `ship:` (now every object that people made), and persons, ships and organisations picked from the suggestions (now found by their names, not by an identifier). -->

<!-- TODO: update when the English translations are in the index: `translation:( … )` and the snippets of the translation. -->

Globalise has one search bar for three kinds of data: the transcriptions of the archives of the Dutch East India Company (VOC), the people, places and events that were recognised in them, and the descriptions of the documents. This page explains how to write a search, from a single word to a combination such as *payments mentioned close to Batavia in the 1680s*.

## What you will learn

* what the search bar searches;
* how to search for words, also in other spellings;
* how to search for people, places, ships, events and other mentions;
* how to limit a search to certain documents;
* how to combine all of these, and what the search can and cannot tell you;
* how the search bar helps you, also on a phone, with the keyboard and with a screen reader.

## What you are searching

A search can look in three kinds of data. It helps to keep them apart.

* **The text**: the transcriptions of the documents. A computer model made them, and they contain errors. A plain word in your search is looked up here. This is full-text search.
* **Mentions**: the words in the text that computer models marked as a person, a place, a ship, an organisation or an event, and linked to the [reference data](/pages/research-responsibly/data/reference-data.md) where they could. You search these with a **field**, such as `place:`. The models miss some mentions and mark others wrongly.
* **Document descriptions**: the title and dates of a document, the settlement it was sent from, and its place in the archive. You search these with a field as well, such as `title:`.

Results are documents. The tabs above the result list show what else your search matches in the reference data: persons, places, ships, organisations, polities, conversions and concepts.

## A first search

Type a word in the search bar and press Enter. The result list shows the documents that contain the word. Each has snippets of the text with the word marked, and the scan it is on. Click a snippet to open the document at that scan.

Three aids help you write a search.

**Suggestions.** While you type, the bar lists what the reference data knows by that name. Pick a suggestion and it becomes a labelled block in the bar. The block stands for one person, place or concept, and finds it under every name the reference data has for it. *Batavia*, for example, is one of the names of the place *Jakarta*. Click a block to see which record it stands for, and to search for every mention with that name instead.

**The + menu.** The **+** at the start of the bar opens a menu with everything on this page. Click an item to add it to your search. Point at an item to read what it does and to try an example. Click a kind of mention, such as *Person* or *Event*, to see the ways to search it and the values you can choose from.

**The sentence under the bar.** One line under the bar reads your search back in plain words. `(place:Batavia event:Payment)~5`, for example, reads "Documents with “Batavia” (as a place) within 5 words of a payment". Read it before you search: when it does not say what you meant, the search is not written as you meant it.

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

Capitals make no difference. Plain words are also searched in other spellings (see [Spelling variants and query expansion](#spelling-variants-and-query-expansion)). A phrase in quotes and a word with `*`, `?` or `~` are searched as you wrote them.

## People, places and other mentions

Write the name of a field, a colon and a value. `place:batavia` finds *batavia* where it is marked as a place, and not where it is the name of a ship. A value of more than one word needs quotes: `person:"jan pietersz"`.

| Field | It finds | Example |
| --- | --- | --- |
| `person:` | a name marked as a person | `person:"Hendrick Swaardecroon"` |
| `profession:` | a person with this occupation, or a more specific one | `profession:koopman` |
| `status:` | a person with this status | `status:weduwe` |
| `identity:` | a person with this ethno-religious appellation | `identity:Chinees` |
| `role:` | these words inside a mention of a person | `role:koopman` |
| `place:` | a name marked as a place | `place:batavia` |
| `origin:` | a word that is named after a place: a people, or where goods come from | `origin:javaan` |
| `ship:` | a name marked as a ship, or as another object that people made | `ship:mijdrecht` |
| `organisation:` | a name marked as an organisation | `organisation:compagnie` |
| `polity:` | a polity, by its own names and those of its dynasties and rulers | `polity:Siam` |
| `voyage:` | these words inside a mention of a voyage | `voyage:retour` |
| `event:` | a type of event, or a whole category of them | `event:Payment` |
| `concept:` | a concept of the Globalise thesaurus, wherever the data uses it | `concept:koopman` |

### Three ways to search mentions

A field can be used in three ways. They answer different questions, so choose on purpose.

| You want | You write | It finds |
| --- | --- | --- |
| one known person, place or ship | the field, a few letters, and a pick from the suggestions | the mentions that were linked to that record of the reference data, or that carry one of its names |
| a word in mentions of one kind | `person:pietersz` or `person:*pietersz*` | every mention of a person with that word in it, whoever it is |
| any mention of one kind | `person:*`, `place:*`, `event:*` | every word that was marked as a person, a place or an event |

Together with a plain word, which is looked up in all of the text, these are the four ways to search. All four can be combined, as described below. The + menu lists the three ways under *Search for* when you click a kind of mention.

Good to know about these fields:

* **Occupations, statuses and concepts include what is below them.** `profession:koopman` also finds more specific occupations, such as *opperkoopman*. After `profession:`, `status:`, `identity:`, `event:` or `concept:` the suggestions show the whole list, level by level.
* **Events are dynamic or static.** A dynamic event changes a situation, such as a *Payment*. A static event is a situation that holds for some time, such as a *Possession*. The + menu lists the two kinds apart for each category of events. See the [Event ontology](/pages/research-responsibly/data/event-ontology.md).
* **Appellations are those of the VOC.** `identity:` searches the terms that the VOC used for ethnic and religious groups, such as *Chinees* or *Moor*. They are not how people described themselves. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md).
* **Polities are not marked in the text.** `polity:Siam` finds the places that are mentioned by one of the names of that polity. A line above the results says so.
* **Origins are not only people.** `origin:` finds words such as *Javaan*, *Chineesen* and *bengaals*. The data links them to a place, but does not say whether the word is about a person, cloth or a ship. Pick a place after `origin:` to find every such word for that place.

## Certain documents only

These fields search the metadata of a document: what is known about the document as a whole, not what is written in it. Add them to a search to limit it, or use them on their own.

| Field | It finds documents | Example |
| --- | --- | --- |
| `title:` | with these words in their title | `title:missive` |
| `year:` | dated in this year, or in a period | `year:1680` or `year:1680-1690` |
| `settlement:` | sent from this settlement | `settlement:Ternate` |
| `inventory:` | in the volume with this inventory number | `inventory:1053` |
| `archive:` | with these words in the description of their part of the archive | `archive:"kamer zeeland"` |
| `doctype:` | of this type, such as a letter | `doctype:letter` |

Only a few documents have a document type so far. You can also limit a search with the filters next to the results; see [Filters & facets](/pages/learn-get-started/searching-browsing/facets.md).

## Combining

Everything above can be combined: words, mentions and document fields.

| You write | It finds documents with |
| --- | --- |
| `paard zadel` or `paard AND zadel` | both |
| `paard OR ezel` | one of them, or both |
| `paard NOT zadel` | *paard*, and not *zadel* |
| `(paard OR ezel) zadel` | *zadel*, and *paard* or *ezel*. Brackets keep terms together |
| `(paard zadel)~5` | both, at most five words apart, in any order |
| `(place:Batavia event:Payment)~5` | Batavia as a place, at most five words from a payment |
| `batavia NOT IN place` | *batavia* where it is not marked as a place: a ship, or part of another name |
| `settlement:Ternate slav* year:1680-1690` | a word that starts with *slav*, in documents sent from Ternate in the 1680s |

Write `AND`, `OR` and `NOT` in capitals. In small letters they are ordinary words: `paard or ezel` also searches for the word *or*, and a note under the bar says so. A minus sign does not leave a word out, as it does in some other search engines: write `NOT zadel`, not `-zadel`.

`OR` binds before the space between terms: `paard OR ezel zadel` means `(paard OR ezel) zadel`.

Close together, with `( … )~N`, works for words and for mentions. It does not work for document fields, because a title or a year is not a place in the text. Put those after the brackets: `(place:Batavia event:Payment)~5 year:1680-1690`.

### An example, step by step

To find payments that are mentioned close to Batavia in the 1680s, without typing the syntax:

1. Click **+**, then **within N words**. The bar now has `( )~5`.
2. Click **Place**, type *batavia* and pick *Jakarta* from the suggestions.
3. Click **Event**. The menu lists the categories of events; open *Possession, trade, finances* and click *Payment*.
4. Click `year:` and type `1680-1690`. The menu puts it after the brackets.
5. Press Enter.

In the + menu, the items under *Combine* also work on a part of your search that you have selected. Select two terms and click **OR** to put it between them.

## When the search bar marks a problem

The bar reads your search while you type, and underlines what it cannot read. The message under the bar says what is wrong and how to write it.

* With an **error**, the search is not run until you have corrected it. Examples are a bracket that is not closed, and `timmerman~5`: a word can differ by two letters at most.
* With a **note**, the search is run in the way the note says. For example, a comma between words is ignored, and `or` in small letters is searched as a word.

A search that takes too long is stopped after a few seconds, with a message that says what to change. This happens with a very broad wildcard, such as `*a*`. Add more letters.

The page does not keep you waiting without a word. When a part of it gets no answer within ten seconds, or a request fails, that part says so. **Try again**, next to the message, sends the request again.

## On a phone, with the keyboard or with a screen reader

* **On a phone** the page is one column. The filters are behind the button next to the search bar, and the buttons of the bar are in one menu, under the magnifying glass.
* **With the keyboard**, Tab moves from one part of the page to the next, and the arrow keys move within a part. In the suggestions, the down and up arrows choose and Enter picks. In a filter, Space ticks the value that has the focus.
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

A line above the results says which words were expanded, and with how many forms: "Also searching variants of paard +29".

1. Click **Show variants** to see the forms for each word, grouped by source.
2. Untick a form, a source or a whole word to search without it. The results change at once.
3. Untick **Expand words**, in front of the line, to search only the words as you typed them. What you had unticked is kept for when you switch it on again.

<!-- TODO: add a screenshot of the list of variants once the interface is final. -->

Switch expansions off when they bring in words with another meaning, as with *kruidnagel* above, or when you are interested in one particular spelling. Leave them on when you want to find as many passages as possible, for example when you explore a subject or count how often something is mentioned.

Only plain words are expanded, and of a search with more than fifty of them, such as a pasted sentence, the first fifty. A phrase in quotes, such as `"wilde paarden"`, is searched exactly as you wrote it. So is a word with `*`, `?` or `~`, and the value of a field, as in `person:coen`. Put a single word in quotes, `"paard"`, to search that word without its variants. When you search for a person, place or other entity chosen from the reference data, the portal searches for that entity, not for its name as a word.

### Good to know

* Expansion does not find every variant. If you know other spellings, add them to your search yourself, with `OR` or with a wildcard.
* Check the results. With expansions switched on, highlighted words in the results may be expansions rather than the word you typed.
* A search that finds nothing, even with expansion, does not prove that something is not in the archive. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#query-expansion).

The query expansion is done by Kweepeer, software developed for Globalise by the KNAW Humanities Cluster. See [Technical documentation](/pages/research-responsibly/data/technical-documentation.md#query-expansion) for how it works.

## What a search can and cannot tell you

* **The text was read by a computer.** A word that was misread is not found by its correct spelling. Spelling variants, `~1` and wildcards find some misreadings, not all.
* **Mentions were marked by a computer.** `place:batavia` finds what the model marked as a place. It misses mentions that the model did not recognise, and it includes words that the model marked wrongly. Compare with the plain word, or use `batavia NOT IN place` to see what was left unmarked.
* **`ship:` is wider than ships.** The data has one kind of mention for ships and other objects that people made.
* **Not everything is linked.** A suggestion that you pick finds the mentions that were linked to that record, or that carry one of its names. A person who is mentioned under a name that the reference data does not have is not found that way.
* **The English translations cannot be searched yet.**
* **Nothing found is not proof of absence.** The archive is incomplete, and so is its processing. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#searching-and-interpreting).

## Further information

* [Filters & facets](/pages/learn-get-started/searching-browsing/facets.md): narrowing a search with the filters next to the results.
* [Understanding results](/pages/learn-get-started/searching-browsing/results.md): what a result and its snippets show.
* [Reference data](/pages/research-responsibly/data/reference-data.md): the persons, places, ships and concepts that the suggestions come from.
* [Using Globalise with an AI assistant](/pages/learn-get-started/ai-assistant.md): searching in your own words.
