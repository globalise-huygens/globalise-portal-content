---
title: "How the data was produced"
subtitle: ""
summary: "An overview of the pipeline from archival scans to transcriptions, translations, annotations and other Globalise data products."
type: "page"
slug: "how-the-data-was-produced"
status: "published"

authors: []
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

related: ["globalise-data", "technical-documentation", "data-model-and-ontologies", "reference-data", "bias-and-limitations"]
---

# How the data was produced

<!-- Sources: project website (https://globalise.huygens.knaw.nl/project_overview/); README of https://github.com/globalise-huygens/documents; Arnoult, Nijman & Van Wissen 2025 (https://doi.org/10.63744/DRbhWNTzqNzR) and https://github.com/globalise-huygens/finegrained-hist-ner; GloBERTise model card (https://huggingface.co/globalise/GloBERTise); Verkijk, Vossen & Sommerauer 2025 (https://doi.org/10.18653/v1/2025.findings-acl.1060); event ontology wiki (https://github.com/globalise-huygens/nlp-event-detection/wiki); provenance metadata in the annotation pages (retrieved 2026-10-01); Arno Bosse, "The Languages of GLOBALISE" (archived blog post); README of https://github.com/globalise-huygens/language-identification-data and counts computed from its data files (retrieved 2026-11-12). -->

<!-- TODO: check against the final pipeline (dependency "Final pipeline" in CONTENT.md). -->

This page describes, step by step, how almost 5 million scans of handwritten pages became the transcriptions, documents, annotations and translations on the portal. It is written for readers who want to understand the process without technical detail. Specifications, model versions and links to code are on the [Technical documentation](/pages/research-responsibly/data/technical-documentation.md) page.

Every step combines computational methods with the work of historians, and every step introduces its own errors and uncertainties. Errors made early in the process carry through to later steps: a word that was misread cannot be correctly recognised as a name. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md).

## 1. The scans

The process starts with the scans of the *Overgekomen Brieven en Papieren* (OBP; in English the Copied Letters series) made by the Nationaal Archief (Dutch National Archives): inventory numbers 1053–4454 and 7527–11024 of the archive of the Dutch East India Company (VOC), series 1.04.02. The Nationaal Archief also provides the descriptive information about each inventory, such as its title, dates and the settlements it concerns.

## 2. Recognising the layout and the text

The scans were transcribed with two pieces of open-source software developed at the KNAW Humanities Cluster:

* **Laypa** analyses the layout of each page. It finds the text regions on the page (such as paragraphs, headers and marginal notes) and the baselines of the individual lines of text.
* **Loghi** reads the handwriting in each line and turns it into text: handwritten text recognition (HTR).

Both programs use models that have to be trained for a specific type of handwriting and layout. The Globalise project trained its own models on **ground truth**: pages that were transcribed by hand and carefully checked, partly by the project team. The ground truth and the models are published (see [Technical documentation](/pages/research-responsibly/data/technical-documentation.md#layout-analysis-and-text-recognition)).

The software can only read Latin script. Pages in, for instance, Chinese, Persian or Sinhala script produce meaningless strings of characters.

### Identifying languages

Once the pages had been transcribed, the language of each page was identified automatically. Every line in the main text of a page was examined in two ways: by recognising combinations of characters typical of a language, and by looking up its words in word lists for each language, including a list of historical Dutch made from transcriptions of VOC documents. Where the two disagreed, fixed rules decided. A language was recorded for a page only if it occurred on a substantial share of its lines. A name, a phrase or a loan word in another language therefore does not count. Marginal notes and headers were not taken into account.

Pages in non-Latin scripts could not be identified this way. The project found them by searching the transcriptions for the unusual strings of characters that the software produces for such scripts, and by leafing through volumes whose descriptions mention documents in other languages. About 180 pages were identified by hand in this way, in, for example, Sinhala, Chinese, Persian, Tamil and Malay in Arabic script, as well as a few in cipher.

Almost 97% of the pages turned out to be in Dutch only. For 3%, no language could be identified, mostly because they contain little or no running text. About 13,000 pages contain another language, most often French, English or Latin. These identifications have not been checked page by page: pages in another language are sometimes classified as Dutch or unknown. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#languages-and-scripts) and the [Technical documentation](/pages/research-responsibly/data/technical-documentation.md#language-identification).

Earlier versions of the transcriptions were published on DataverseNL in 2023 and 2024, and could be searched in a temporary transcriptions viewer.

<!-- TODO: state which version of the transcriptions (and which Laypa/Loghi models) the portal uses, and how it differs from the versions published on DataverseNL. The annotation pages on the portal were generated in September 2026 from "PageXML HTR output (generated by the GLOBALISE Loghi HTR model)". -->

## 3. Identifying documents

<!-- Sources for this section: README, METHODS and METRICS of the deposit (https://doi.org/10.34894/P826UY, draft of 6 November 2026); README of the documents repository, branch llm-definitive-doc (https://github.com/globalise-huygens/documents/blob/llm-definitive-doc/README.md); import log of the final segmentation (30 October 2026), its output file segments.csv and its database, queried 2026-11-06; cross-validated evaluation of the final model (evaluate-20261105b.log). -->

<!-- TODO: the segmentation has not yet been integrated into the portal (see issue #24). Check this section against the portal once it has been. -->

The VOC archive is organised in bound volumes (inventory numbers), and a single volume can contain hundreds of separate letters, reports, journals and lists. Where one document ends and the next begins is not recorded in a form a computer can use, so the Globalise project had to reconstruct it for all 6,914 inventory numbers. It did so with a **document segmentation model**, which combined the historical finding aids with what can be read on the pages themselves.

### What the model used

* **Historical finding aids.** Many volumes have a table of contents. The TANAP project used these to describe the individual documents in thousands of OBP volumes, creating the [TANAP index](https://docs.globalise.huygens.knaw.nl/tanap/tanap-index-establishment-reconstructions/). TANAP ran out of funding before it could describe all volumes. To fill part of the gap, the Globalise project digitised typescript tables of contents that the Nationaal Archief made after compiling its inventory of the VOC archive in the 1960s, and combined both into the [*Digitized Indexes of the Dutch East India Company OBP*](https://doi.org/10.34894/OP20NM). An index entry describes a document and gives the folio numbers on which it starts and ends.

  Together, the TANAP index and the typescripts cover all OBP volumes of the Amsterdam Chamber (inventory numbers 1053–4447), but only part of those of the Zeeland Chamber (7527–9179 and 10406–10435). For inventory numbers 9180–10405 and 10436–11024, documents can only be identified in other ways.

  Some documents appear in the indexes more than once, once for each settlement they were filed under. These entries were merged into one document, linked to all of its settlements (991 entries).

* **Signs on the pages.** For every scan, the model weighed the signs that a document begins or ends there: opening words (such as *Copia*, *Extract* or a salutation), closing formulas (such as *was geteekent*, or a place and date), signatures, blank pages, page and folio numbers, running headers and the dates in them, the layout of the page, and how much the text resembles that of the neighbouring scans. How much weight each sign gets was learned from 22 inventories in which members of the project team had identified the documents by hand (published as the [*VOC Document Segmentation Dataset*](https://doi.org/10.34894/XAJ12C)).
* **Documents identified by hand.** The *Generale Missiven*, the general letters from the Governor-General and Council in Batavia to the Gentlemen Seventeen, had already been identified by hand, in the [*Overzicht van Generale Missiven*](https://doi.org/10.34894/SRDMFU). These 933 letters were taken over as they are.
* **Court records.** For volumes of the Councils of Justice of Batavia and the Cape of Good Hope that have no index, the court cases recorded in the [*Early Modern Dutch Colonial Court Records*](https://doi.org/10.34894/S1BIHJ) dataset of the Resilient Diversity project were used as documents.

### How documents were found

Where a volume has index entries, the model first placed each entry, in the order of the index, on the scan where its document begins. In most cases it did so by finding the entry's folio numbers on the pages, or by counting on from the nearest numbered pages. Otherwise it matched the entry's description to the text, or chose the strongest signs of a new document between the entries placed before and after it. Registers of papers, lists of the documents a ship brought in, were recognised by the documents they list.

The model then went through the whole volume and decided where every document starts and ends. Documents that the index does not list, such as enclosures and appendices, became **parts** of the index entry they fall under. Where an index title announces a number of documents (*Vier brieven van Ternaten ...*, "four letters from Ternate"), the model looked for that many parts.

In volumes without an index, the model relied on the signs on the pages alone. It then cannot tell an enclosure from an independent document, so in these volumes every document stands on its own.

### The result

The segmentation produced 508,448 documents:

| | Documents |
| --- | --- |
| Documents with an entry in the indexes | 225,091 |
| Court cases | 2,609 |
| Documents not listed in any index | 123,552 |
| Parts of a larger document, such as enclosures | 157,196 |

Documents do not overlap: each scan belongs to at most one document, and a part belongs to exactly one larger document. Covers, blank pages, tables of contents and title pages at the start or end of a document, about 7% of the scans, belong to no document. Of the scans in documents, almost three quarters are in documents with an index entry (including their parts), just under a quarter in documents not listed in any index, and 3% in court cases.

Part of the archive exists in more than one version: a letter sent both to the Amsterdam and to the Zeeland Chamber, or an enclosure copied into another volume. Borrowing titles and boundaries from an indexed version for a volume without an index was tested, but proved unreliable; those volumes were segmented by the model itself.

### Titles

Every title records who made it:

* **Titles from the VOC.** Documents with an index entry, and *Generale Missiven* identified by hand, have the title that the VOC's own tables of contents gave them (225,104 documents). For 132 index entries the description is empty, so their documents have no title.
* **Court cases** are titled after the dataset they come from: the parties, the court, the place and the year, for example *[Advocaat-fiscaal van India mr. Adrianus Bergsma contra Jacobus Bunnegam en Pieter Hildernisse; Raad van Justitie, Batavia, 1733]* (2,669 documents, including the parts of cases).
* **Titles made by the Globalise project.** All other documents (280,543), including the parts of index entries, have a title inferred from their text, in the form *type, place, date*, for example *[Letter, Surat, 26 April 1723]*.

Titles that were not given by the VOC are shown in square brackets, to make clear that they are not historical titles.

The titles from the typescripts were read by OCR. In 919 of them the spacing and hyphenation were corrected (*Brie fje* became *Briefje*); their wording was not changed.

<!-- TODO: check where on the portal a user can find the source of a title (VOC, court records or inferred), and how a document's evidence (how it was found) is shown. Describe this here. -->

An inferred title is built as follows:

* The **type** comes from a classifier (see *Document types* below). Where the type is uncertain, the title starts with *Unknown document*. Registers of papers are titled *Register of papers*.
* The **place and date** are usually read from the closing formula at the end of the document (*Bantam den 16 maij 1743*), or else from the last full date on the last page or the date in the running header. The place is given as it is written, followed by its standard name in brackets where the two differ: *Bantam (Banten)*, *Batavia (Jakarta)*. The standard name is the preferred label in the Globalise places dataset (see [Which name is shown](/pages/research-responsibly/data/reference-data.md#which-name-is-shown-preferred-labels)). Places that could not be identified, and ships (*on board the ...*), are left out.
* The **sender, addressee and subject** are not part of the title. They could not be determined reliably, partly because translators and copyists sign documents too.

23,552 documents have no more than *[Unknown document]* as their title.

### Dates

Documents with an index entry have the dates of that entry. About 146,000 of the 226,000 index entries were dated in the enriched version of the index. For the others, the project read the dates from the entry's description, which dated about 27,000 more entries. Tested on entries whose dates were known, this agreed with the known begin and end dates in 97% of cases. Where a description gives a day and month but no year (*dato 14 September*), the year was worked out from the typescript and the neighbouring entries; this corrected the year of about 2,400 entries for which the enriched index had guessed it wrongly, sometimes by decades. About 41,500 entries still have no date, because their description contains none (*Journael ende grootboeck van de negotie*).

After the segmentation, the project checked the 1,499 dates that lay more than two years outside the years of the inventory or typescript against other evidence, such as the document's own text. Most were correct, often because the description refers to an older act or a longer period. The dates of 218 documents were corrected or removed, and 87 doubtful dates were left as they were.

Documents with an inferred title have the date of that title, and court cases the date of the case. In all, 81% of the documents have a date.

### Document types

Documents are also classified by type, such as letters, resolutions, journals or lists. The TANAP project assigned a category to every document it described, using a classification built from the perspective of the VOC. The Globalise project digitised this TANAP classification and created a simplified and normalised classification of its own, which is linked to the TANAP categories. Both classifications are published as thesauri: [SKOS Thesauri for VOC Archival Document Classification](https://doi.org/10.34894/B2WBZZ).

* Documents with an index entry have the TANAP category of that entry and the corresponding Globalise type.
* Court cases are classified as *court document*, and *Generale Missiven* without an index entry as *letter*.
* For other documents, a classifier trained on the documents with an index entry predicted the Globalise type from the opening of the first page and the end of the last page. It assigned a type only when it was sufficiently confident: tested on documents with a known type, it assigned one to 78% of them and was right for 84% of these.

In all, about 83% of the documents have a type.

<!-- TODO: explain how users can see and filter by document type on the portal. Coverage figures of the finding aids follow the TANAP index page (https://docs.globalise.huygens.knaw.nl/tanap/tanap-index-establishment-reconstructions/); the description of the Digitized Indexes dataset on DataverseNL gives slightly different ranges. Check and align. -->

### How reliable is it?

The model was tested on the 22 hand-segmented inventories, each time on an inventory it had not been trained on.

* **Placing index entries.** 79% of the index entries were placed on exactly the right scan, and 91% within one scan of it.
* **Finding where documents begin.** This is measured with the F1 score, which combines how many of the true document starts the model finds and how many of the starts it proposes are right (100 is perfect). For documents at the top level, that is, not counting parts, the model scored 81 out of 100 in volumes with an index and 53 in volumes without one. Allowing a margin of one scan, the scores are 91 and 66.
* **Finding parts.** Parts such as enclosures are harder to find. Counting the starts of parts as well, the model scored 69 with an index and 53 without one.
* **Long documents.** In the *Generale Missiven*, which are long documents identified by hand, the model found 89% of the starts where an index was available and 65% where it was not. Because these letters are much longer than most documents in the archive, this mainly shows how well the model handles long documents.

A few errors are typical:

* In about one in five cases where a document has a title page, the model starts the document on the title page instead of the first page of text.
* Where page numbers are missing or misread, documents not listed in the index can be cut too short or run on too long.
* In volumes without an index, enclosures appear as documents of their own.

Document boundaries and inferred titles are therefore model output, not established facts. For every document, the data records how it was found: which index entry it corresponds to, how that entry was placed, and which signs on the pages pointed to its beginning and end. When the exact extent of a document matters, check it against the scans.

The project also published the hand-segmented inventories as a dataset for training and evaluating such methods: the [*GLOBALISE – VOC Document Segmentation Dataset*](https://doi.org/10.34894/XAJ12C). Details of the model and its evaluation are in the [Technical documentation](/pages/research-responsibly/data/technical-documentation.md#document-identification). The resulting documents, the method, and the code and files needed to reproduce them are published in the deposit [*GLOBALISE – Document Segmentation of the VOC Archives*](https://doi.org/10.34894/P826UY).

## 4. Recognising entities

Named entity recognition (NER) finds words in the text that refer to people, places, commodities, ships, organisations, dates and documents, and labels them with one of 15 categories.

Standard NER tools recognise only persons, locations and organisations, and are trained on modern texts such as news. The Globalise project therefore developed its own set of categories with domain experts. Besides names of people, places, organisations and ships, it covers commodities, quantities, ship types, dates and documents. It also covers words that describe people without naming them: titles and professions, civic status (for example *slaaf*, enslaved person), and ethnic or religious designations. Many people in the archive, particularly those the VOC colonised or enslaved, appear only in this way. These labels give researchers a way to find them.

To make this possible, historians in the team first annotated documents by hand, following detailed guidelines. They worked in pairs, and a curator checked every document. The resulting dataset, described in a [paper by Arnoult, Nijman and Van Wissen (2025)](https://doi.org/10.63744/DRbhWNTzqNzR), contains about 8,000 annotated mentions in 26 documents from 1618 to 1782. Even trained annotators did not always agree: in about one case in ten they chose a different label. Some words can only be labelled correctly with knowledge that the text does not give. *Samarijnsche* looks like an adjective derived from a place name, but refers to the Zamorin, the ruler of Calicut.

These annotations were used to train a language model to recognise entities automatically. The NER model builds on **GloBERTise**, a language model that the Globalise project pre-trained from scratch on the transcriptions of the VOC archives. It is therefore adapted to early modern Dutch as written in the archive, including its many spelling variants and the errors introduced by text recognition. In tests, GloBERTise worked as well as a multilingual model four times its size, which made it feasible to process the whole corpus. The training data were supplemented with an existing annotated dataset of the *Generale Missiven* (documented in a 2021 paper by [Arnoult, Petram and Vossen](https://aclanthology.org/2021.latechclfl-1.3/)), using a method developed in the project that allows a dataset with fewer categories to be used. The trained model was then applied to the transcriptions of the whole corpus.

NER labels describe the form of a word in the text, not what it refers to. A place name is labelled as a location even if it refers to a state, and parts of a compound expression are labelled separately. Working out which person, place or polity a word refers to is a separate step: entity linking (step 6).

**How well does it work?** In a test on documents the models had not seen during training, the best model in the paper found about six in ten of the entities in the text (recall 63%), and about three in four of the entities it marked were correct (precision 78%). Results differ a great deal by category. Place names, ship types, commodities and organisations are recognised well. Generic words for people, such as *manspersoon* or *juffrouw*, are often missed, and commodity qualifiers such as colours and materials were not recognised at all in the test. The test covered only three documents with good transcriptions. On pages that were transcribed less well, results will be worse. The model used on the portal was trained afterwards on all annotated documents, so it has no separate test score of its own. Details are in the [Technical documentation](/pages/research-responsibly/data/technical-documentation.md#named-entity-recognition).

## 5. Recognising events

Event detection finds words that describe actions and situations, such as a ship arriving, goods being traded or a war beginning, and classifies them according to the Globalise **event ontology** (see [Data model & ontologies](/pages/research-responsibly/data/data-model.md#the-event-ontology)). As with entities, historians and computational linguists first annotated documents by hand, and these annotations were used to train event detection models. The models are trained to classify any mention of an event, regardless of how certain we are of whether the event actually happened or not (in "the ship left", "the ship did not leave" and "they said the ship might have left", we label "left" and "leave" in every sentence as a *Leaving* event).

The project tested many different language models for this task. Models pre-trained on modern or general text turned out to perform worse on early modern Dutch than a model pre-trained on the archive itself ([Verkijk, Vossen & Sommerauer 2025](https://doi.org/10.18653/v1/2025.findings-acl.1060)). Model output was also evaluated by external historians in workshops.

The recognised events that we showcase in the portal were labelled by a collection of nine machine learning models trained on top of our bespoke language model. These classifiers are described in [Verkijk & Vossen 2026](https://ceur-ws.org/Vol-4340/paper21.pdf). For more information on the event recognition process, see the [Technical documentation](/pages/research-responsibly/data/technical-documentation.md#event-detection--classification).

<!-- TODO: describe the event detection methodology (annotation, model training, inference, evaluation) once documentation is available. Relevant repositories: nlp-event-detection, nlp-event-lexical-approach, nlp-event-classifier-evaluation, nlp-event-external-machine-output-validation, nlp-event-inference (private). -->

## 6. Linking to reference data

<!-- Source for the figures: entity statistics report on inventory_data.parquet and links_data.parquet (entity_statistics.md, dated 2026-11-29). -->

Named entity recognition marks a word as, for example, a person's name or a commodity, but not *which* person or commodity is meant. Entity linking connects these mentions to a record in the Globalise reference data, such as a place, a person, a polity or a ship, or to a concept in the Globalise thesaurus, such as a commodity, an occupation or a ship type.

The project linked mentions in two ways. Historians decided, spelling by spelling, which record or concept frequent words and their spelling variants refer to, and that decision was applied to every mention with that spelling. An entity linking machine-learning model, trained on part of the manual links, then linked many of the remaining mentions, above all names of places. Links to persons and ships were kept only where the date of the document fits the period in which the person or ship is known.

Leaving dates aside, about six in ten of the mentions recognised in the text are linked. Words for concepts, such as occupations and ship types, are linked most often; names of persons (14%) and ships (11%) least, because the reference data covers only part of the people and ships in the archive. The accuracy of the links has not yet been measured. Links are model output or decisions applied in bulk, and they can be wrong.

The method, the coverage per category and the main sources of errors are described in [Reference data & entity linking](/pages/research-responsibly/data/reference-data.md#entity-linking).

## 7. Translating the text

<!-- Sources: README, prompt (prompts/translate_collection.md), scripts and run reports of https://github.com/globalise-huygens/globalise-translation-experiments (retrieved 2026-11-23); comparison of the curated runs with the published translations in two volumes of the Harta Karun series (ANRI & Corts Foundation, 2015 and 2016: Asian rulers, and the Kingdom of Siam). -->

<!-- TODO: the translation-experiments repository may not remain available. Once the translations, code and prompt have a permanent home (e.g. a dataset on DataverseNL or Zenodo), point to it here and in the Technical documentation instead of the repository. -->

<!-- TODO: add the figures for the final run: date, number of scans translated, skipped (blank, garbled, illegible) and translated again. -->

To help people with limited knowledge of (early modern) Dutch, the Globalise project translated the transcriptions into modern English with a large language model, Claude Haiku 5.5. The translation of a scan is shown in the viewer as a view of its own, next to the two views of the transcription.

The model did not translate page by page. Each inventory was translated as one continuous text, in portions of about 20 scans, so that a sentence or a letter running from one page onto the next was translated as a whole. With each portion, the model received:

* the text of the pages, rebuilt from the layout analysis so that notes in the margin are set apart from the running text, words hyphenated over a line break are joined, and headers repeated at the top of every page are left out;
* where documents begin, with their titles where these are known (step 3);
* the language of pages that are not (only) in Dutch (step 2);
* short explanations of words whose meaning in the VOC and Asian context is not obvious, such as ethnic, religious and caste categories, ranks and offices, ship types, textiles, units and coins, taken from the Globalise thesaurus and the entity annotations (steps 4 to 6);
* the standard spelling of place names, taken from the Globalise places dataset.

The model was instructed to translate everything, and to stay close to the original: its sentence structure, word order and formal phrasing. Names of people and ships are kept exactly as transcribed. Place names are given in the spelling the VOC records use most, never in a modern form, with the spelling of the source in square brackets, as in "Masulipatnam [Mazulipatn:]". Numbers, dates, currencies and units are kept as they are. Words for enslaved people are translated as "enslaved person" or "enslaved people"; other categories of people are translated literally, in their period meaning, without comment. Uncertain readings are marked *[uncertain: …]*, unreadable passages *[illegible]*.

Blank pages and pages whose transcription is only noise were not translated. Tables were translated as far as they contain words; a column of figures without words is replaced by *[no translation available for table contents]*.

Every translation was checked automatically: whether every scan was translated, and whether the English under a scan belongs to that page rather than to the page before or after it. Scans that failed these checks were translated again.

Annotations were not carried over to the translations.

The translations have not been checked by people. Their fluent English can sound more certain than the transcription allows, and can hide passages the model could not make sense of. The project compared a sample with published translations made by historians; see [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#translation). Details are in the [Technical documentation](/pages/research-responsibly/data/technical-documentation.md#machine-translation).

## 8. Publishing the results

Finally, the transcriptions, translations, entities and events were converted into a standard format for annotations on images and texts (W3C Web Annotations), organised per page, and published together with descriptions of the inventories and documents (as IIIF manifests). Each annotation file records how, when and with which software it was created. See [Data model & ontologies](/pages/research-responsibly/data/data-model.md) and [Accessing the data](/pages/research-responsibly/data/access.md).
