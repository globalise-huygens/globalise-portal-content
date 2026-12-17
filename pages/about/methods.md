---
title: "Methods"
subtitle: ""
summary: "An introduction to how scans of handwritten documents were turned into searchable, annotated text."
type: "page"
slug: "methods"
status: "published"

authors: ["Lodewijk Petram"]
datePublished: "2026-12-10"
dateUpdated: "2026-12-08"

featured: false

hero:
  src: ""
  alt: ""
  caption: ""
  credit: ""
  source: ""
  licence: ""

related: ["what-is-globalise", "outputs", "bias-and-limitations"]
---

# Methods

<!-- Sources: https://globalise.huygens.knaw.nl/project_overview/ ; https://docs.globalise.huygens.knaw.nl/mission/mission_researchthemes/ ; dataset and model list on https://globalise.huygens.knaw.nl/output/ (consulted 2026-10-01). -->

<!-- TODO: check against the final pipeline (dependency in CONTENT.md) before publication, in particular the steps described under "Bringing it together" and anything on the MCP server. -->

This page gives an introduction to how almost 5 million scanned pages of handwritten documents became the material you can search and explore on this portal. Each step involved both computational methods and the work of historians, and each step introduced its own uncertainties. For detailed technical documentation, see [How the data was produced](/pages/research-responsibly/data/production.md) and [Technical documentation](/pages/research-responsibly/data/technical-documentation.md).

## 1. From scans to text

The starting point was the set of high-quality scans of the *Overgekomen Brieven en Papieren* (OBP; in English the Copied Letters series) made by the Nationaal Archief (Dutch National Archives).

These scans were transcribed automatically using **handwritten text recognition (HTR)**: software that recognises handwriting on an image and turns it into machine-readable text. The Globalise project used Loghi, open-source transcription software, developed by the Digital Infrastructure department of the KNAW Humanities Cluster [@VanKoert2024]. Loghi first applied a Laypa model [@Klut2023] to analyse the layout of each page, detecting text regions and the lines of text within them, and then transcribed each line.

To train the transcription and layout recognition models, the project created **ground truth**: a set of pages transcribed and checked by hand, from which the software learned what the handwriting looks like. Additionally, ground truth from other projects was used. The ground truth produced within the project and the trained models have been published openly (see [Outputs](/pages/about/outputs.md)).

Automatic transcriptions are not perfect. In a test, about one in every thirteen characters in the transcriptions on the portal was wrong. Ordinary running text is usually readable, but tables, lists and notes in the margin are transcribed less well (see [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#evaluation-of-text-recognition)). The software also could not read non-Latin scripts, such as Chinese, Persian or Sinhala (see [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md)). When you read a transcription on this portal, always compare it with the scan if the exact wording matters.

## 2. From pages to documents

The OBP was bound into volumes, and a single volume usually contains many separate separate letters, reports and documents. The Globalise project identified where these documents begin and end with a segmentation model. For every page, the model weighed the signs of a new document, such as opening and closing formulas, signatures, page numbers, blank pages and the layout of the page. Where a volume has a historical index, compiled by the Dutch East India Company (VOC), the model placed each index entry on the page where its document begins, and additionally identified subdocuments not listed in the index. The result was about 508,000 documents in all 6,914 volumes. Documents with an index entry keep the title the VOC gave them; the project inferred titles for the others from their text, and a classifier predicted their type. See [How the data was produced](/pages/research-responsibly/data/production.md#3-identifying-documents).

## 3. Recognising entities, concepts and events

Next, the project identified **entities** (such as people, places, polities, ships), **concepts** (such as commodities, professions, ehtnicities) and **events** (actions and occurrences, such as attacks, voyages or deaths).

The project first trained its own language model, GloBERTise, on the transcriptions of the OBP, so that it learned the early modern Dutch of the VOC archives, including its spelling variation and transcription errors. Historians and computational linguists in the team then annotated a sample of documents by hand, using the annotation tool INCEpTION. These manual annotations were used to fine-tune GloBERTise for two tasks, recognising entities and recognising events, and to evaluate the results. The fine-tuned models then recognised entities and events across the whole corpus.

Given the size of the archive, the entity and event annotations across the corpus were produced by these models and could only partly be checked by hand. Treat them as suggestions made by a model, not as established facts: they will contain errors and omissions.

## 4. Reference data and thesauri

Alongside this computational work, historians in the team compiled **reference data**: structured datasets with information collected from source publications, secondary literature and the archive itself. These datasets include polities and their rulers, places, people, and weights and measures in the Indian Ocean world. Each records name variants and spellings.

The project also developed a **thesaurus** with definitions of concepts found in the archive, such as ethnic and religious groups, and hundreds of types of traded textiles and other commodities. This work was done together with colleagues from around the world.

Reference data was curated and checked by people, but it is not neutral. It reflects choices about what to include and how to classify, and it is shaped by the sources and literature it was built from.

## 5. Bringing it together

Finally, entities and events recognised in the text were **linked** to the reference data, so that a mention of a ruler in a document can be connected to what is known about that ruler. The project used an [**ontology**](/pages/research-responsibly/data/data-model.md), a formal model of the kinds of entities and events and the relationships between them, to structure this information so that it can be queried in combination.

<!-- TODO: confirm if (/how) provenance (manual / model / user) is visible in the portal interface, and add info on this if needed. -->

## 6. Translating into English

To make the archive more accessible to people who do not read early modern Dutch, the transcriptions were translated into modern English with a large language model. The model translated each volume as a continuous text, so that sentences and letters running over several pages were translated as a whole. It was given what the earlier steps had produced: where documents begin, the language of each page, explanations of VOC and Asian terms from the thesauri, and the standard spelling of place names from the reference data. It was instructed to stay close to the original and to keep names of people as written.

The translations are shown in the viewer next to the transcription. They have not been checked by people. Because they turn an often noisy transcription into smooth, grammatical English, they can sound more certain than the transcription allows: where the model could not make sense of a passage, it may smooth it over or give a plausible reading without saying so. A fluent translation is not necessarily a correct one. Check the scan before relying on a translation. See [How the data was produced](/pages/research-responsibly/data/production.md#7-translating-the-text) and [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#translation).

## Limitations

Every step above can introduce errors, and errors in earlier steps carry through to later ones: for example, a misread name cannot be correctly linked. The archive itself is also incomplete and one-sided. It records what VOC officials saw, heard and thought worth reporting. The section on [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md) discusses these issues in detail.
