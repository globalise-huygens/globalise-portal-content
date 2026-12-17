---
title: "What's in the data"
subtitle: "What you see on the portal"
summary: "What the scans, transcriptions, translations, entities, events and documents on the portal are, and where they come from."
type: "page"
slug: "globalise-data"
status: "published"

authors: ["Lodewijk Petram", "Stella Verkijk"]
datePublished: "2026-12-10"
dateUpdated: "2026-12-17"

featured: false

hero:
  src: ""
  alt: ""
  caption: ""
  credit: ""
  source: ""
  licence: ""

related:
  [
    "how-the-data-was-produced",
    "data-model-and-ontologies",
    "accessing-the-data",
    "reference-data",
  ]
---

# What's in the data

<!-- Sources: live data for inventory 1056 and scan NL-HaNA_1.04.02_1056_0125 (IIIF manifest https://id.globalise.nl/hdl:20.500.14722/inventory:1056.manifest, annotation pages for transcriptions, entities and events), retrieved 2026-10-01; README of https://github.com/globalise-huygens/documents. -->

<!-- TODO: check this page against the final portal interface (dependency "Final data model" in CONTENT.md), in particular the names of interface elements such as "right panel". -->

When you open a page on the Globalise portal, you see several kinds of information side by side: an image of the original page, a transcription of its text, an English translation, and highlighted words that have been recognised as people, places, commodities or events. These come from different sources and were produced in different ways. This page explains what each of them is.

As an example, we use one page from the archive: scan [NL-HaNA_1.04.02_1056_0125](https://id.globalise.nl/hdl:20.500.14722/canvas:NL-HaNA_1.04.02_1056_0125), a page from inventory number 1056 of the archive of the Dutch East India Company (VOC), which the archive's inventory dates to 1614.

<p align="center">
  <img src="https://service.archief.nl/iip/iipsrv?IIIF=/0b/1a/2b/bf/5d/b2/40/8d/87/e7/69/7a/40/23/36/f4/c7656bdb-35b3-42d8-a116-2f6e79023521.jp2/full/512,/0/default.jpg" alt="Scan of page NL-HaNA_1.04.02_1056_0125">
  <br>
  <em>Scan NL-HaNA_1.04.02_1056_0125, from the Nationaal Archief</em>
  <br>
  <a href="https://id.globalise.nl/hdl:20.500.14722/canvas:NL-HaNA_1.04.02_1056_0125">View this image in the Globalise portal</a>
</p>

## The scan

The image of the page is a scan made by the Nationaal Archief (Dutch National Archives) in The Hague, which holds the original documents. The portal displays them directly from the Nationaal Archief's image server, using the [IIIF](https://iiif.io/) Image API standard for sharing images online. This is why you can zoom in to see the page in full detail.

The scan is the closest you can get to the original document on this portal. When in doubt about anything else on the page, check the scan.

## The transcription

Next to the scan, the portal shows a transcription of the text on the page. This transcription was produced automatically by handwritten text recognition (HTR) software, not typed by a person. It will contain errors. See [How the data was produced](/pages/research-responsibly/data/production.md) to learn how this transcription was made.

The transcription is available in two viewing modes:

* **Diplomatic**: Displays the recognized text line by line and word by word, positioned to match its layout on the scan. Because it mirrors the original page geometry, layout recognition errors are less disruptive to human readers. For example, marginalia misread as main body text will break up the flow in a line-by-line view, whereas the diplomatic view keeps its spatial context intact.
* **Line-by-line**: Presents the recognized text with each line of the original page on its own separate line. This is the standard view in most transcription tools.

Every line and every word of the transcription is linked to its exact position on the scan, so the portal can show where on the page a piece of text was found. The software also divided the page into **text regions** and labelled them, for instance as a header, a paragraph, a marginal note, a page number or a catchword (a word at the foot of a page repeating the first word of the next page).

## The translation

The viewer also shows an English translation of each page, as a view of its own next to the two views of the transcription. The translation was made automatically from the transcription by a large language model (LLM), and has not been checked by humans. It turns an often noisy transcription into smooth English, and can therefore sound more certain than the transcription allows. It carries over the transcription's errors, adds errors of its own, and does not always mark a passage it could not make sense of. Use it to find your way in a document, and check the scan before you rely on anything it says. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#translation) and [How the data was produced](/pages/research-responsibly/data/production.md#7-translating-the-text) for more information about the translation and its biases.

Names of people and ships are kept as transcribed. Place names are given in the spelling most common in the VOC records, followed by the spelling of the transcription in square brackets, as in "Batavia [Bataria]". Blank pages, pages whose transcription is unreadable and pages in non-Latin scripts have no translation.

<!-- TODO: check this section against the viewer once the translation view is live: its name, whether it is shown per page or per document, and the note for users shown with it (issue #52). -->

## Entities

Words and phrases in the transcription that refer to people, places, commodities, ships, organisations, dates and documents are highlighted as **entities**. They were recognised by a language model trained by the Globalise project, a method called Named Entity Recognition (NER).

Each entity is labelled with a category, such as _Name of Person_, _Name of Location_, _Profession, title_, _Name of Commodity_ or _Quantity_. The labels describe the form of the word in the text: a place name is labelled as a location, even if in context it refers to a state or ruler. The [technical documentation](/pages/research-responsibly/data/technical-documentation.md#named-entity-recognition) lists all categories.

Besides names, the model also labels words that describe people without naming them: titles and professions, civic status and ethnic or religious designations. Many people in the archive appear only in this way, particularly those the VOC colonised or enslaved.

Entity annotations are model output. They will include errors: words that were missed, words that were labelled wrongly, and words that are not entities at all. Place names, organisations, ships and commodities are recognised well, but generic descriptions of people are often missed (see [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#evaluation-of-entity-and-event-recognition)).

Across **6,914** inventories (nearly **4.4 million** scans), the corpus contains **131,153,055** entity annotations across the NER categories:

| Category                                           | Annotations | Share |
| -------------------------------------------------- | ----------: | ----: |
| Profession, title                                  |  21,005,385 | 16.0% |
| Name of commodity                                  |  17,141,484 | 13.1% |
| Name of person                                     |  16,437,105 | 12.5% |
| Name of location                                   |  15,186,485 | 11.6% |
| Date                                               |  11,479,487 |  8.8% |
| Other person attributes                            |   9,261,150 |  7.1% |
| Document                                           |   8,436,572 |  6.4% |
| Organisation name                                  |   6,648,039 |  5.1% |
| Ship type                                          |   5,604,308 |  4.3% |
| Derived (adjectival) form of location name (item)  |   5,455,158 |  4.2% |
| Derived (adjectival) form of location name (place) |   5,455,158 |  4.2% |
| Ship name                                          |   3,769,327 |  2.9% |
| Commodity qualifier (colours, processing)          |   3,144,181 |  2.4% |
| (Civic) status                                     |   1,218,632 |  0.9% |
| Ethno-religious appellation or attribute           |     910,584 |  0.7% |

## Events

Some words are highlighted as **events**: actions and situations, such as a ship arriving, goods being traded, a letter being written, or someone being killed. These were also recognised by a language model. Each event is classified according to the Globalise Event Ontology, a structured list of event types, such as _Arriving_, _Trade_, _Communication_ or _Attacking_. See [Data model & ontologies](/pages/research-responsibly/data/data-model.md).

Event detection was one of the most difficult tasks in the project, because events can be described in many different ways, and many are only implied. Treat event annotations with particular care.

Across **6,912** inventories (over **4.1 million** scans), the models identified **51,687,717** event mentions across 75 event types in seven broad categories (a small number, 9,855 mentions, or 0.02%, are uncategorised):

| Category                                                                                                                | Event mentions | Share |
| ----------------------------------------------------------------------------------------------------------------------- | -------------: | ----: |
| [Movement & transport](/pages/research-responsibly/data/event-ontology.md#movement-transport)                           |     17,527,063 | 33.9% |
| [Possession, trade, finances](/pages/research-responsibly/data/event-ontology.md#possession-trade-finances)             |     13,097,099 | 25.3% |
| [Communication & meetings](/pages/research-responsibly/data/event-ontology.md#communication-meetings)                   |      9,752,589 | 18.9% |
| [Relations, employment, leadership](/pages/research-responsibly/data/event-ontology.md#relations-employment-leadership) |      4,934,800 |  9.5% |
| [Improvement & deterioration](/pages/research-responsibly/data/event-ontology.md#improvement-deterioration)             |      3,171,503 |  6.1% |
| [Conflict & violence](/pages/research-responsibly/data/event-ontology.md#conflict-violence)                             |      1,902,644 |  3.7% |
| [Coercion, control, punishment](/pages/research-responsibly/data/event-ontology.md#coercion-control-punishment)         |      1,292,164 |  2.5% |

## Links to reference data

Many entities are **linked** to a record in the Globalise reference data or to a concept in the Globalise thesaurus. A place name may be linked to a record of that place with its location and other spellings, a name to a person, a ship's name to a ship, and a word such as _peper_ or _opperkoopman_ to its definition in the thesaurus. Links make it possible to find mentions of the same place or thing, however it is spelled.

Not every entity is linked. Words for concepts, such as ship types (93% linked), professions and titles (83%), documents (77%), places (76%) and organisations (73%), are linked most often. Names of persons (14% linked to a specific person record) and ships (11% linked to a specific ship record) are linked less often, because the reference data covers only part of the people and ships in the archive. Overall, about **70%** of entity mentions (91.8 million) carry a link or normalised date, and **54%** (70.2 million) resolve directly to a record in the reference data or thesaurus. An entity without a link is not necessarily unknown; it could not be connected to the reference data.

Links were made partly by historians, who decided which record a spelling refers to, and partly by an automatic pipeline. In both cases, they can be wrong: a misread name can be linked to the wrong record, and a spelling linked as a whole receives the same link everywhere, even where it means something else. See [Reference data & entity linking](/pages/research-responsibly/data/reference-data.md#entity-linking) for more information about how links were made.

<!-- TODO: describe what users see of links in the viewer (e.g. a link from a highlighted entity to its record page), and whether the portal shows how a link was made. -->

## Documents, inventories and the collection

Pages do not stand alone. The portal organises them in three levels:

* **Collection.** All pages on Globalise belong to one collection: the _Overgekomen Brieven en Papieren_ (OBP; in English the Copied Letters series) in series 1.04.02 of the VOC archive at the Nationaal Archief, comprising about 6,900 inventory numbers.
* **Inventory.** An inventory number usually refers to one bound volume of documents, from a handful to over a thousand pages. Inventory 1056, for example, contains 550 scans of documents concerning VOC settlements such as Bantam, Ambon, Ternate and Coromandel, and is dated 1614.
* **Document.** Within an inventory, pages are grouped into documents: letters, reports, journals, lists and other items. A volume was not originally divided into documents in a way a computer can read, so the Globalise project identified where documents begin and end with a segmentation model, guided by historical indexes where these exist. Documents do not overlap, but in volumes with an index they can contain parts, such as enclosures. Covers, blank pages, tables of contents and title pages belong to no document. Titles without brackets come from the VOC's own tables of contents. Titles in square brackets were not given by the VOC: most were made by the project from the document's text, such as _[Letter, Surat, 26 April 1723]_, and those of court cases come from the court records dataset they were taken from. Document boundaries and inferred titles are model output and can be wrong. See [How the data was produced](/pages/research-responsibly/data/production.md#3-identifying-documents).

Information about inventories, such as their dates, titles and the settlements they concern, comes from the Nationaal Archief's inventory of the VOC archive. Titles and types of documents come from historical tables of contents and finding aids, including the [index compiled by the TANAP project](https://docs.globalise.huygens.knaw.nl/tanap/tanap-index-establishment-reconstructions/), which the Globalise project digitised and extended. See also [TANAP](/pages/learn-get-started/resources/related-projects.md#tanap-towards-a-new-age-of-partnership) under Resources.

Documents with an entry in these finding aids carry its identifiers, so that you can look a document up in them:

* **TANAP id.** The identifier of the entry in the _Digitized Indexes of the Dutch East India Company OBP_. Despite the name, this covers both the TANAP index and the typescript tables of contents of the Nationaal Archief, which the Globalise project combined into [one dataset](https://doi.org/10.34894/OP20NM).
* **OBP NT id.** The identifier of the entry in a new version of the _nadere toegang_ (detailed finding aid) that the Nationaal Archief made for the OBP. This version has not yet been published by the Nationaal Archief.

Documents are classified by type in two ways. Globalise shows its own classification first: a normalised and modernised version of the TANAP classification. For documents with an index entry, the original TANAP category is also given. Both classifications are explained in the documentation of the [Digitized Indexes](https://doi.org/10.34894/OP20NM).

<!-- TODO: decide the label of the identifier that covers both the TANAP index and the typescripts. In the documents database and the export this is OBP_INDEX (227,156 identifiers), while TANAP (169,940) and DIGITIZED TYPOSCRIPTS (56,564) are separate contexts. If the portal shows OBP_INDEX, change "TANAP id" above. -->

<!-- TODO: check how the TANAP id and OBP NT id are labelled and displayed on the portal, and link to the NT once the Nationaal Archief has published it. -->

<!-- TODO: the segmentation has not yet been integrated into the portal (issue #24). Once it has, check this paragraph against the interface: how parts of documents, title sources and pages outside documents are shown. -->

## The data in numbers

| What                   | Scale                                                                                        |
| ---------------------- | -------------------------------------------------------------------------------------------- |
| Inventories            | ~6,914 volumes                                                                               |
| Digitised scans        | ~4.4 million pages                                                                           |
| Entity mentions        | ~131 million                                                                                 |
| Linked entity mentions | ~91.8 million (70%), of which ~70.2 million (54%) resolve to a reference or thesaurus record |
| Event mentions         | ~51.7 million across 75 event types                                                          |

## What the data is based on

| What you see          | Source                                      | How it was made                                                                                                                           |
| --------------------- | ------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| Scan                  | Nationaal Archief                           | Digitised by the Nationaal Archief, displayed via its IIIF Image API                                                                      |
| Transcription         | Globalise                                   | Automatic text recognition (Laypa and Loghi)                                                                                              |
| Text regions          | Globalise                                   | Automatic layout analysis (Laypa)                                                                                                         |
| Translation           | Globalise                                   | Machine translation of the transcription with a large language model (Claude Haiku 5.5), using the Globalise thesaurus and places dataset |
| Entities              | Globalise                                   | Named entity recognition model, trained on manually annotated documents                                                                   |
| Events                | Globalise                                   | Event detection model, trained on manually annotated documents                                                                            |
| Documents             | Globalise, based on historical finding aids | Combination of finding aids and automatic methods                                                                                         |
| Inventory information | Nationaal Archief                           | Inventory of the VOC archive (1.04.02)                                                                                                    |
| Reference data        | Globalise                                   | Compiled by historians from sources and literature                                                                                        |

Every annotation file records how and when it was created, and with which software. See [Data model & ontologies](/pages/research-responsibly/data/data-model.md) and [Accessing the data](/pages/research-responsibly/data/access.md).
