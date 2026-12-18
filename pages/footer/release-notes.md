---
title: "Release notes"
subtitle: ""
summary: "A record of major changes to Globalise data, models and platform features."
type: "page"
slug: "release-notes"
status: "published"

authors: []
datePublished: "2026-12-10"
dateUpdated: "2026-12-18"

featured: false

hero:
  src: ""
  alt: ""
  caption: ""
  credit: ""
  source: ""
  licence: ""

related: []
---

# Release notes

This page lists the releases of the Globalise portal and the Globalise MCP server, and the releases made during the Globalise project that preceded them. The release notes of the individual datasets, including those in the reference data collection, are kept with each dataset on [DataverseNL](https://dataverse.nl/dataverse/globalise).

## Globalise portal

The version number of the portal is shown in the footer of every page.

### Version 1.0.1-e (12 December 2026)

The first update of the portal. It moves the search to the first complete search index with entity and event tags, and changes the search, its filters and the viewer to use them.

**Search index.** The documents are searched in the index `annotated-documents.2026.12.10` (337,872 documents), which replaces `annotated-documents.2026.12.09`. It is the first full index in which every tagged word of the transcriptions carries:

* its entity class, such as the name of a person, an occupation, a ship type or a commodity (15 classes);
* for events, its class in the [Event ontology](/pages/research-responsibly/data/event-ontology.md) (75 classes in seven categories), instead of the 28 event types of the index before;
* where the data knows what the word refers to, a link to the person, place, ship, organisation, polity or thesaurus concept in the [reference data](/pages/research-responsibly/data/reference-data.md).

**Searching mentions.**

* A person, place, ship or concept that you pick from the suggestions now finds the words that are linked to that record, in any spelling, and nothing else: the same mentions as the *References* on its object card. A name that you type is searched as words in the tagged names, linked or not. The line under the search bar says which of the two a search is.
* `event:` takes the classes and categories of the event ontology, by their English or Dutch label (`event:Arriving`, `event:aankomst`). Old event types such as `event:Payment` no longer exist.
* New fields `attribute:`, `shiptype:`, `commodity:` and `document:`. The fields `role:`, `voyage:`, `country:`, `scheme:` and `collection:` are gone; an old link with one of them searches its words as text, with a note.
* `polity:` finds the words that are linked to a polity, no longer its names as text.
* The + menu lists the mentions and records by thing (Person, Place, Ship, Organisation / polity, Concept, Event), each with its fields, and the thesaurus as a tree of the kinds of concepts that are tagged.
* After `settlement:` and `language:` the suggestions list every settlement and language at once.
* Searches for a large group of concepts, such as all commodities, are no longer too large for the search server.

**Results and filters.**

* A snippet from a scan that two documents share says so ("Scan 92 · also in the next document"). A snippet of a translation that runs over two scans now has a scan number.
* On the Concepts tab, the concept schemes and the concepts below them are one filter, *Concept scheme*.
* On the Ships tab, *Any place* is every place of a ship, in any role, next to the places of departure and arrival. On the Places tab, the filter of the places a place lies in is called *Region*.
* The globe is called *Settlement map* on the Documents tab and *Place map* on the other tabs. A click on a dot adds its place to the filter, a click on a selected dot takes it out, and the globe shows the places of the current results.
* The filters you click no longer move away while the other filters are updated.

**Viewer.** A **Search results** button at the start of the bottom bar takes you back to your results, from any scan. For keyboard users, the first stops of Tab in the viewer are *Back to search results*, *Skip to the scan navigation* and *Skip to the next search hit*.

**Privacy.** The searches and the requests of the MCP server are now kept with the hour in which they were made, no longer the minute. See the [privacy statement](/pages/footer/privacy.md).

**Known limitations at the release.** Mentions of organisations were hardly linked to their records, so a picked organisation found few documents. Some ships of one source (the Leenstra data) were linked under another identifier than their record has, and were not found by picking them. Both were solved by the update of the search index below.

**Update of the search index (13 to 17 December 2026).** The index `annotated-documents.2026.12.10` was filled again, under the same name and with the same 337,872 documents. Mentions of organisations are now linked to their records: 75 of the 270 organisations are linked in the texts, the Company in 217,937 documents, and a picked organisation finds the mentions that its object card lists. The ships of the Leenstra data are found by picking them. The portal itself did not change. See [Searching](/pages/learn-get-started/searching-browsing/searching.md#what-a-search-can-and-cannot-tell-you) for what is linked and what is not.

### Version 1.0.0-e (10 December 2026)

The first release of the Globalise portal, at the end of the Globalise project. It gives access to the almost 5 million pages of the *Overgekomen Brieven en Papieren* (OBP; in English the Copied Letters series) of the Dutch East India Company (VOC), with:

* transcriptions made with handwritten text recognition;
* the division of the OBP into documents, with titles, dates and document types;
* recognised entities (such as people, places, polities and ships), concepts and events, linked to reference data;
* English translations;
* search across the transcriptions, the document descriptions and annotations, and the reference data;
* documentation on the data, its production and its limitations.

The documents were searched in the index `annotated-documents.2026.12.09`.

<!-- TODO: add the exact launch date, the dated versions of the other search indices, and the version of the transcriptions and models used (see the TODO in pages/research-responsibly/data/production.md). -->

## Globalise MCP server

### Version 1.0.0 (13 December 2026)

The first public release of the [Globalise MCP server](/pages/learn-get-started/ai-assistant.md), which lets AI assistants search and read the Globalise data. It searches the documents index `annotated-documents.2026.12.10`, with the query language of the portal's search page, and can also search the English machine translations, limit a search to a region and show the places of a result set on a map. It returns the translations of scans and documents, the definitions of concepts and other context from the reference data, and with every search a link that runs the same search on the portal. Each response states the dated version of the search index it was based on.

<!-- Source: globalise-huygens/globalise-mcp, commit "Version 1.0.0" (f9c7fe3) and PR #7, 13 December 2026; https://mcp.globalise.nl/healthz reported version 1.0.0 on 13 December 2026. TODO: confirm the release date at launch, and add the names of the object indices used (they have no dated name yet). -->

## Before the portal

During the project, the Globalise project published its data as it became ready, and made the transcriptions searchable in a temporary Transcriptions Viewer. The viewer is replaced by this portal.

### Transcriptions

* **July 2023** – [VOC transcriptions](https://doi.org/10.34894/K7IVEW): the first full transcription of the OBP, made with Loghi. Originally published in the IISH Data Collection; moved to DataverseNL in January 2026.
* **March 2024** – [VOC transcriptions v2](https://doi.org/10.34894/50ZYWS): a new transcription with the text recognition and layout models of August 2023. Originally published in the IISH Data Collection; moved to DataverseNL in February 2026.

### Transcriptions Viewer

* **October 2023** – Launch of the Globalise Transcriptions Viewer, for full-text search in the transcriptions.
* **January 2026** – New ranking of search results, arrows to move between search results, and improved browsing by inventory number.

<!-- TODO: check the dates and contents of the viewer releases with the developers (the viewer has no public changelog; dates above are taken from pages/about/outputs.md, the HTR launch of 4 October 2023, and the archived Transcriptions Viewer How-to Guide). Check which version of the transcriptions the viewer used at each stage. -->

### Datasets and models

The reference datasets, thesauri, ground truth and models published during the project are listed on [Outputs](/pages/about/outputs.md). Their versions and release notes are kept on [DataverseNL](https://dataverse.nl/dataverse/globalise) and, for the models, in on [Hugging Face](https://huggingface.co/globalise).
