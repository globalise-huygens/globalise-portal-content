---
title: "Release notes"
subtitle: ""
summary: "A record of major changes to Globalise data, models and platform features."
type: "page"
slug: "release-notes"
status: "approved"

authors: []
datePublished: ""
dateUpdated: "2026-12-08"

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

### Version 1.0 (10 December 2026)

The first release of the Globalise portal, at the end of the Globalise project. It gives access to the almost 5 million pages of the *Overgekomen Brieven en Papieren* (OBP; in English the Copied Letters series) of the Dutch East India Company (VOC), with:

* transcriptions made with handwritten text recognition;
* the division of the OBP into documents, with titles, dates and document types;
* recognised entities (such as people, places, polities and ships), concepts and events, linked to reference data;
* English translations;
* search across the transcriptions, the document descriptions and annotations, and the reference data;
* documentation on the data, its production and its limitations.

<!-- TODO: add the exact launch date, the dated versions of the search indices, and the version of the transcriptions and models used (see the TODO in pages/research-responsibly/data/production.md). -->

## Globalise MCP server

### Version 1.0 (10 December 2026)

The first public release of the [Globalise MCP server](/pages/learn-get-started/ai-assistant.md), which lets AI assistants search and read the Globalise data. It uses the search indices of the portal as available on 10 December 2026. Each response states the dated version of the search index it was based on.

<!-- TODO: check the version number against the package (the prototype reported 0.1.0), and add the names of the search indices at launch (in the form annotated-documents.YYYY.MM.DD). -->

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
