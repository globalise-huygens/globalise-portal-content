---
title: "Accessing the data"
subtitle: ""
summary: "How to access Globalise data through APIs, bulk downloads and repositories."
type: "page"
slug: "accessing-the-data"
status: "published"

authors: []
datePublished: "2026-12-10"
dateUpdated: "2026-12-13"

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
    "data-model-and-ontologies",
    "licences-and-reuse",
    "technical-documentation",
    "globalise-data",
  ]
---

# Accessing the data

<!-- Sources: live endpoints at https://id.globalise.nl/ (collection, manifests, annotation pages, inventory and document records), tested 2026-10-01; README of https://github.com/globalise-huygens/documents; Globalise datasets on DataverseNL; Hugging Face organisation https://huggingface.co/globalise. -->

<!-- TODO: this page depends on the final infrastructure (dependency for DATA-07 in CONTENT.md). Check all endpoints before publication. -->

Everything you see on the portal is also available as open data. This page explains where to find it. For an explanation of the structure and formats, see [Data model & ontologies](/pages/research-responsibly/data/data-model.md). For the conditions for reuse, see [Licences & reuse](/pages/learn-get-started/licences.md).

## Data per page, inventory and collection

All data on the portal is available as Linked Open Data (LOD, RDF) via `https://id.globalise.nl/`. Every resource can be retrieved as JSON(-LD) with a simple web request, by appending `.json` to the URL or sending an `Accept: application/ld+json` (or `Accept: application/json`) header. Requesting the URI without the extension redirect to the respective page about the resource in the portal.

An overview of all resources is available as a Hydra Collection at `https://id.globalise.nl/hdl:20.500.14722/catalog.json`. It lists all resources, including inventories and their IIIF manifests, which in turn list all pages and documents. The following table shows the main resources, their formats and example URLs.

| What                                                | Format                     | Example                                                                                         |
| --------------------------------------------------- | -------------------------- | ----------------------------------------------------------------------------------------------- |
| The dataset catalog: entry point to all collections | Hydra Collection (JSON-LD) | <https://id.globalise.nl/hdl:20.500.14722/catalog.json>                                         |
| The collection: a list of all inventories           | IIIF Collection            | <https://id.globalise.nl/hdl:20.500.14722/inventory:collection>                                 |
| The inventory set: all inventories as a set         | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/inventory:set>                                        |
| An inventory, with all its pages and documents      | IIIF Manifest              | <https://id.globalise.nl/hdl:20.500.14722/inventory:1056.manifest>                              |
| Description of an inventory                         | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/inventory:1056>                                       |
| Description of a document                           | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/document:NL-HaNA_1.04.02_1056_0011-0013>              |
| Transcription of a page                             | W3C Web Annotation page    | <https://id.globalise.nl/hdl:20.500.14722/annotations:transcriptions:NL-HaNA_1.04.02_1056_0125> |
| Entities on a page                                  | W3C Web Annotation page    | <https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125>       |
| Events on a page                                    | W3C Web Annotation page    | <https://id.globalise.nl/hdl:20.500.14722/annotations:events:NL-HaNA_1.04.02_1056_0125>         |
| A person                                            | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/person:Person_1>                                      |
| A place                                             | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/place:GLOB2_1001>                                     |
| An organisation                                     | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/group:ORG_1>                                          |
| A polity                                            | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/polity:Polity_10>                                     |
| A sovereignty (dynasty & reign)                     | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/dynasty:Dynasty_1>                                    |
| A ship                                              | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/ship:DAS_ship0001>                                    |
| A voyage                                            | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/voyage:10000>                                         |
| A unit/currency conversion                          | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/conversion:CU_Uijt_0001>                              |
| An occurrence (e.g. currency/commodity occurrence)  | Linked Art (JSON-LD)       | <https://id.globalise.nl/hdl:20.500.14722/occurrence:CO_0001>                                   |
| A thesaurus concept                                 | SKOS (JSON-LD)             | <https://id.globalise.nl/hdl:20.500.14722/thesaurus:000042dd-2ed8-4676-a21b-a0726f697738>       |
| A thesaurus concept scheme                          | SKOS (JSON-LD)             | <https://id.globalise.nl/hdl:20.500.14722/thesaurus:05ae4d21-077b-4a2b-956b-bf5661ee1d16>       |
| A thesaurus collection                              | SKOS (JSON-LD)             | <https://id.globalise.nl/hdl:20.500.14722/thesaurus:3276811f-f087-468f-b108-4667d9a980e8>       |

To find the data for another page, replace the scan name (`NL-HaNA_1.04.02_1056_0125`) or the inventory number (`1056`). The IIIF manifest of an inventory lists all its pages and links to their annotation pages, so you can start there and follow the links. Annotation pages also link to the previous and next page.

Because the collection and manifests follow the IIIF standard, you can open them in IIIF viewers such as [Mirador](https://projectmirador.org/), [Theseus Viewer](https://theseusviewer.org/), or [Universal Viewer](https://universalviewer.io/) to browse the scans of an inventory. Whether a viewer also shows the transcriptions and annotations depends on the viewer.

Responses are compressed (gzip). Web browsers and most programming libraries handle this automatically; with `curl`, use the `--compressed` option.

<!-- TODO: there are currently two manifests per inventory: https://id.globalise.nl/manifests/inventories/1056.json (without documents; rights statement Public Domain Mark) and https://id.globalise.nl/hdl:20.500.14722/inventory:1056.manifest (with documents as ranges; CC0). Decide which is canonical and document only that one. -->

<!-- TODO: each inventory also has a text file (e.g. hdl:20.500.14722/inventory:1056.txt), referenced from the manifest, which is currently served as text/plain but is a gzip archive. Fix, then document it here as a way to download all text of an inventory. -->

## The scans

The scans are not hosted by Globalise. They are served by the Nationaal Archief (Dutch National Archives) through its IIIF image server; the manifests contain the address of each image. The Nationaal Archief's own website also gives access to the scans, through the inventory of the [archive of the Dutch East India Company (VOC), 1.04.02](https://www.nationaalarchief.nl/onderzoeken/archief/1.04.02).

## Search API

Content to be developed.

<!-- TODO: document any search API or query endpoint (e.g. full-text search, SPARQL endpoint for reference data and annotations) that will be offered, or state that there is none. -->

## MCP server

<!-- Sources: README and source code of https://github.com/globalise-huygens/globalise-mcp (version 1.0.0, retrieved 2026-12-13); https://mcp.globalise.nl/healthz reported version 1.0.0 on 2026-12-13. -->

The Globalise MCP server lets AI assistants and other clients that support the [Model Context Protocol](https://modelcontextprotocol.io) search and read the Globalise data. Instructions for users without a technical background, and advice on checking an assistant's answers, are on [Using Globalise with an AI assistant](/pages/learn-get-started/ai-assistant.md).

|             |                                                                                                                                                               |
| ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Address     | `https://mcp.globalise.nl/mcp`                                                                                                                                |
| Transport   | Streamable HTTP; stateless                                                                                                                                    |
| Access      | Read-only; no authentication                                                                                                                                  |
| Rate limit  | 60 tool calls per minute per client                                                                                                                           |
| Usage log   | Tool calls are kept for twelve months, without who made them; see the [privacy statement](/pages/footer/privacy.md#what-is-kept-when-you-use-an-ai-assistant) |
| Source code | <https://github.com/globalise-huygens/globalise-mcp>                                                                                                          |
| Version     | 1.0.0                                                                                                                                                         |

<!-- Address checked 2026-12-13: https://mcp.globalise.nl/healthz answers {"ok":true,"name":"globalise","version":"1.0.0"}. -->

<!-- TODO: check which clients work with the server (e.g. Claude, ChatGPT, Le Chat, Copilot, Cursor, VS Code), and list them here or on the AI assistant page. -->

**Tools.** The server offers thirteen tools:

| Tool                    | What it does                                                                                                                                                                                                                                                                                                                                                                  |
| ----------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `search_documents`      | Search in the documents with the query language of the portal's [search page](/pages/learn-get-started/searching-browsing/searching.md): words, phrases, wildcards, fuzzy matching, words near each other, persons, places, ships, organisations and polities by identifier or by name, thesaurus concepts with the concepts below them, events, dates, place of writing, language, inventory and document type, and words in the English translation (`translation:( … )`). Can be limited to a geographic region. Returns documents with highlighted snippets of the transcription and the translation, the places each document mentions, and viewer links. |
| `analyze_distribution`  | How a result set is spread over decades, places of writing, languages, places mentioned, document types and archive series, compared with the whole corpus                                                                                                                                                                                                                  |
| `map_documents`         | The places mentioned in a result set, or its places of writing, with coordinates, counts and rates per 1,000 documents; in clients that support MCP Apps, on an interactive map                                                                                                                                                                                             |
| `count_mentions`        | The number of occurrences of the search terms (not documents), with the spellings matched, mentions per decade relative to the size of the corpus, and the documents with most mentions. Exact up to a set number of documents, otherwise estimated from a sample with a 95% interval.                                                                                     |
| `corpus_statistics`     | Overview figures of the whole dataset: documents, scans, inventories, places of writing, languages, translations, reference records, and documents with tagged and linked mentions                                                                                                                                                                                          |
| `search_reference_data` | Persons, places, ships, organisations, polities, thesaurus concepts and currency and unit conversions, by any spelling and by classification, place and period, with the definition of each concept and the number of documents linked to each record                                                                                                                      |
| `explore_places`        | The geography of a place: coordinates, what it is part of, and the places within, overlapping or near it; or every place in a region, with document counts                                                                                                                                                                                                                  |
| `browse_concepts`       | The thesaurus as a tree: vocabularies, broader and narrower concepts, with the number of persons and documents linked to each                                                                                                                                                                                                                                               |
| `analyze_persons`       | Counts of person records by occupation, status, identity, relation, place or decade, with filters, cross-tabulation and sample persons                                                                                                                                                                                                                                      |
| `get_record`            | Any record by identifier or URI, summarised: names, classifications, dates, sources, linked records, its page on the portal and the documents linked to it                                                                                                                                                                                                                 |
| `get_document`          | A document's metadata, text (plain or with inline tags), what its text is linked to, its scans and the English translation of its pages; can find which scan contains a quoted passage                                                                                                                                                                                     |
| `get_scan`              | One scan: the normalised and diplomatic transcription, the English translation, annotations, IIIF image and viewer links, and the image itself, either the whole page or a crop around a quoted passage; in clients that support MCP Apps, in a scan viewer                                                                                                                 |
| `globalise_about`       | Background for the assistant: the data model, limitations, query syntax and a research workflow, with links to the pages on this website                                                                                                                                                                                                                                    |

The same background texts are also available as MCP resources (`globalise://docs/…`), and the prompt `research_question` starts a research session that follows the recommended workflow.

**The search is the portal's.** The query language and the way a query is compiled are taken over from the search page of the portal, so a query finds the same documents in both. The server checks this against the portal's own code and the examples of its manual. Where the server differs, the answer says so: a boost (`peper^2`) is left out, the earlier way of writing queries that the portal still accepts in old links (`near( … )`, `type:`, `placeId:`) is refused with what to write instead, and the server can search a region (`region`, or `within:<place>` in a query), which the portal cannot.

**Two options for the user.** A record given by identifier is by default found by the mentions that the data links to it (`match_records: "links"`, as a picked suggestion on the search page). With `match_records: "links_and_names"` it is also searched by the names of its record and the spellings linked to it, which finds unlinked mentions and homonyms. Plain words are searched as written unless `spelling_variants` is set; the variants then come from [query expansion](/pages/research-responsibly/data/technical-documentation.md#query-expansion), as on the search page. The answer gives the number of documents both ways (`record_matching`, `spelling_variants`), and the assistant is instructed to let the user choose.

**Search links and record pages.** Every search tool returns `search_on_globalise_nl`: the same search as a link to the search page, as the query to paste into the search bar, and as a Markdown link that shows the query as the search bar does. A region is not in the link and is listed in `not_in_link`; `differences` says whether the plain words were searched with their variants. Search answers also return `reference_data`, what the reference data records about the persons, places, ships, organisations, polities and concepts of the search, each with `object_card_url`, its page on the portal.

**Translations.** `get_scan` and `get_document` return the English machine translation of each page, with the model that made it and a viewer link that opens the scan with the translation next to it. They are labelled as unchecked machine translations. See [Translation](/pages/research-responsibly/ethics/bias-and-limitations.md#translation).

**Provenance.** Every response includes a `provenance` block with the services queried, the dated version of the search index (for example `annotated-documents.2026.12.10`) and the caveats that apply to that query, such as "a search by id finds only the mentions that the text links to that record". Search responses also show how names in the query were resolved to identifiers (`query_interpretation`) and, for searches that involve places, which places and mentions were taken into account (`place_search_explanation`). What could not be added to an answer, because a request failed, took too long or concerned a very long document, is listed (`left_out`, `not_added`, `not_counted`). Cite the index version together with document and scan identifiers: the search indices are rebuilt from time to time, and results can change.

**Limits.** A query can be up to 2,000 characters, with at most 30 wildcards or regular expressions. A tool call answers within 90 seconds. For documents of 300 scans or more, a search does not list mentions and places, and the records of a few very long documents are too large for the server to read.

**Data.** The server reads the same search indices as the portal and the persistent data at `id.globalise.nl`; with `spelling_variants` it sends the plain words of a query to the query expansion service. The images come from the Nationaal Archief's IIIF image server. All limitations of the data apply; see [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md). An AI assistant adds its own errors and interpretation, so check every claim against the scans and transcriptions.

**Running it yourself.** The server can also run locally over stdio, for example in Claude Desktop, Claude Code, Cursor or VS Code. It needs Node 26. See the [README](https://github.com/globalise-huygens/globalise-mcp#readme) for instructions.

<!-- TODO: once the package is published on npm, replace the local instructions with `npx -y @globalise/mcp`. -->

## Bulk downloads

Content to be developed.

<!-- TODO: describe how to download the complete data (transcriptions, annotations, documents, reference data) in bulk, and in which formats and versions. -->

Earlier versions of the transcriptions, and the datasets on which the reference data is based, are available on [DataverseNL](https://dataverse.nl/dataverse/globalise). See [Reference data & entity linking](/pages/research-responsibly/data/reference-data.md) for a list.

The documents identified by the Globalise project are available in the deposit [_GLOBALISE – Document Segmentation of the VOC Archives_](https://doi.org/10.34894/P826UY) on DataverseNL, as compressed CSV files with a codebook:

| File                            | Contents                                                                                                                        |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| `results/documents.csv.gz`      | All 508,448 documents, with their first and last scan, title and source of the title, dates, place, types and index identifiers |
| `results/document_scans.csv.gz` | The scans of each document                                                                                                      |
| `results/… - with scans.csv.gz` | The _Digitized Indexes_ with each entry's start and end scan                                                                    |

## Models and code

Content to be developed.

* The code and the fitted model of the document segmentation are in the [deposit](https://doi.org/10.34894/P826UY) described under _Bulk downloads_.
* Models (text recognition, named entity recognition, event detection) are available on [DataverseNL](https://dataverse.nl/dataverse/globalise) and [Hugging Face](https://huggingface.co/globalise).
* Code is available on GitHub, in the [globalise-huygens](https://github.com/globalise-huygens) organisation and, for text recognition and annotation conversion, the [knaw-huc](https://github.com/knaw-huc) organisation.

See [Technical documentation](/pages/research-responsibly/data/technical-documentation.md) for an overview per component.

## Long-term availability

Content to be developed.

<!-- TODO: explain who maintains the data after the end of the project (handover to Huygens Data & Collections), how long the identifiers and endpoints will remain available, and where archived copies are deposited. -->

## Questions and support

Content to be developed.

<!-- TODO: explain where technical users can ask questions or report problems with the data (e.g. contact page, GitHub issues). -->
