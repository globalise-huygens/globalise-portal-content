---
title: "Technical documentation"
subtitle: ""
summary: "Detailed documentation of models, tools, pipelines and technical decisions."
type: "page"
slug: "technical-documentation"
status: "published"

authors: ["Lodewijk Petram", "Leon van Wissen", "Stella Verkijk", "Sophie Arnoult"]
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

related: ["how-the-data-was-produced", "data-model-and-ontologies", "accessing-the-data", "outputs"]
---

# Technical documentation

<!-- Sources: DataverseNL dataset records (via DataCite, retrieved 2026-10-01); GitHub repositories of globalise-huygens and knaw-huc; Hugging Face model cards of the globalise organisation; NER guidelines (https://github.com/globalise-huygens/finegrained-hist-ner/blob/main/docs/ner-guidelines.md); provenance metadata in the annotation pages; publications listed in /assets/references/references.bib. -->

<!-- TODO: this page depends on the final documentation (dependency "Documentation" in CONTENT.md). Confirm for each component which version was used to produce the data on the portal. -->

This page brings together the technical details of each step described in [How the data was produced](/pages/research-responsibly/data/production.md): the software, models, training data, code and publications. It is intended for researchers and developers who want to evaluate, reproduce or reuse the work.

## Layout analysis and text recognition

| Component                                                          | Description                                                     | Link                                |
| ------------------------------------------------------------------ | --------------------------------------------------------------- | ----------------------------------- |
| Laypa                                                              | Layout analysis software (KNAW Humanities Cluster)              | <https://github.com/knaw-huc/laypa> |
| Loghi                                                              | Handwritten text recognition software (KNAW Humanities Cluster) | <https://github.com/knaw-huc/loghi> |
| GLOBALISE Laypa Baseline Model – August 2023                       | Model for detecting text lines                                  | <https://doi.org/10.34894/JPS8TB>   |
| GLOBALISE Laypa Region Model – August 2023                         | Model for detecting and classifying text regions                | <https://doi.org/10.34894/E4CGBF>   |
| GLOBALISE Loghi Handwritten Text Recognition Model – August 2023   | Model for recognising handwriting                               | <https://doi.org/10.34894/HHM4TE>   |
| GLOBALISE Ground Truth for Handwritten Text and Layout Recognition | Training and evaluation data                                    | <https://doi.org/10.34894/IQ0YMT>   |
| VOC transcriptions v2 – GLOBALISE                                  | Earlier published version of the transcriptions (2024)          | <https://doi.org/10.34894/50ZYWS>   |

The transcriptions on the portal are those of [*VOC transcriptions v2*](https://doi.org/10.34894/50ZYWS), made with the GLOBALISE Loghi model of August 2023. The datasets on DataverseNL describe the models in detail: the [text recognition model](https://doi.org/10.34894/HHM4TE) (including its hyperparameters), the [baseline](https://doi.org/10.34894/JPS8TB) and [region](https://doi.org/10.34894/E4CGBF) models, the [ground truth](https://doi.org/10.34894/IQ0YMT) they were trained on, and the datasheet of the [transcriptions](https://doi.org/10.34894/50ZYWS).

<!-- TODO: state whether the transcriptions on the portal will be published as a new dataset version. -->

### Evaluation of text recognition

<!-- Sources: CERberus evaluation of March 2024 (figures supplied by Leon van Wissen); htr-quality analysis of the LAHTeR classifications of the v1 (May 2023) and v2 (September 2023) transcriptions, https://github.com/globalise-huygens/htr-quality (private repository, retrieved 2026-11-30). The shares per period are unweighted averages of the shares per inventory number, by the first year of the inventory number. -->

**Character error rate.** The quality of automatic transcriptions is usually expressed as the character error rate (CER). An automatic transcription is compared with a transcription of the same text that was checked by hand. The CER is the number of characters that would have to be added, removed or replaced to make the two match, divided by the number of characters in the checked transcription. A CER of 5% means that on average 5 of every 100 characters are wrong.

In March 2024, the project measured the quality of the transcriptions in the portal on pages from its ground truth, using the evaluation tool CERberus [@Haverals2024]. These transcriptions were made with the [GLOBALISE Loghi Handwritten Text Recognition Model – August 2023](https://doi.org/10.34894/HHM4TE). Its CER was 7.57%. When only the letters a to z are compared, so that errors in capitalisation, punctuation and digits are ignored, its CER was 3.31%. A large part of the errors therefore concerns capitals, punctuation and digits rather than the letters themselves. The test pages were part of the ground truth on which the model was trained, so these scores are probably somewhat better than they would be on unseen pages.

For comparison, the same pages were also transcribed with Transkribus, a commercial platform, using its model Dutchess I. It made fewer errors, with a CER of 3.07%, but on letters alone the difference was small: 2.67%. The project did not use Transkribus for cost reasons: transcribing almost 5 million pages with it would have been far more expensive. Loghi also has the advantage of being open source, unlike Transkribus: anyone can inspect, run and adapt the software, and the project's models and ground truth are published openly, so that the transcriptions can be reproduced and improved by others.

The Globalise model was made by training a generic Loghi model further on the project's own ground truth. That generic model had a CER of 8.34%, or 4.12% on letters alone, so the extra training clearly helped, although part of the gain may come from the test pages having been among the training material.

A CER is a way of putting a number on quality, and no more than that. Every error counts the same, whether it is a missing comma or a misread letter in a name, and the number does not tell you whether a text is usable. In practice, the transcriptions of ordinary pages of running text are good enough for a human reader, and for modern language models, to follow. Most problems occur on pages with a more difficult layout: tables, lists and, sometimes, notes in the margin.

**Quality of each page.** A CER requires a checked transcription, so it can only be measured on a sample. To gauge the quality of all pages, the project also ran the HTR quality classifier [@Schnober2023] developed in the LAHTeR project ([Research Software Directory](https://research-software-directory.org/software/htr-quality-classifier)), based on a method by Schneider and Maurer [@Schneider2022]. It needs no checked transcription. Instead, it judges the text of a page itself, for example by how many of its words occur in a dictionary of historical Dutch and how many character sequences are implausible, and classifies the page as empty, good, mediocre or bad. It was applied to every scan of the transcriptions.

For the transcription version used in this portal, about nine in ten pages with text were classed as good, fewer than one in ten as mediocre, and about 0.2% as bad. Quality was lowest in the early seventeenth century: in inventory numbers from before 1650, about one in five pages with text was classed as mediocre, against about one in fifteen around 1700–1750. These classes give an indication, not a measurement: the classifier was built for Dutch, and it is a model with its own errors.

A plain-language summary of what this means for users is on [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#evaluation-of-text-recognition).

### Language identification

<!-- Sources: README of https://github.com/globalise-huygens/language-identification-data (data last regenerated 4 July 2025); README, Makefile and lexicons of the langdetect pipeline and scripts/gt_classify_language.py in https://github.com/knaw-huc/globalise-tools (retrieved 2026-11-12); counts computed from pages.lang.tsv, non-latin.scripts.tsv and corrections.lang.tsv on 2026-11-12; Arno Bosse, "The Languages of GLOBALISE" (archived blog post). -->

| Component                    | Description                                                                                                                                     | Link                                                                         |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Language identification data | Language(s) per page, lists of pages with a non-Dutch or unknown language (with their text), pages in non-Latin scripts, and manual corrections | <https://github.com/globalise-huygens/language-identification-data>          |
| langdetect pipeline          | Pipeline that produced the automatic identifications, part of globalise-tools                                                                   | <https://github.com/knaw-huc/globalise-tools/tree/main/pipelines/langdetect> |
| lingua-cli                   | Command-line wrapper around [lingua-rs](https://github.com/pemistahl/lingua-rs), language detection with character n-gram models                | <https://github.com/proycon/lingua-cli>                                      |
| lexmatch                     | Language detection by lexicon lookup                                                                                                            | <https://github.com/proycon/lexmatch>                                        |

The language of each page was identified from its transcription, line by line. Only lines in **paragraph** regions were used. Text in other regions, such as marginal notes, headers, signatures, catchwords and page numbers, was set aside, because on most pages the paragraphs hold nearly all of the text.

**Two classifications per line.** Each line was classified in two ways, restricted to ten languages known to occur in the corpus: Dutch, English, French, German, Latin, Italian, Portuguese, Spanish, Danish and Malay in Latin script.

* **lingua** recognises a language from typical combinations of characters. It returns the most likely language and a confidence score. Its models were trained on modern texts; Malay was detected with its model for Indonesian.
* **lexmatch** looks up each word of at least three characters in a word list per language, and returns the share of the line's words found in each list. Dutch has two lists: one of historical Dutch derived from [ground truth transcriptions of documents of the Dutch East India Company (VOC)](https://zenodo.org/record/6414086), and one of modern Dutch. The Latin list contains the most common Latin words; the other lists contain the 10,000 most frequent words in that language in the OpenSubtitles 2018 corpus (via [FrequencyWords](https://github.com/hermitdave/FrequencyWords)). The [lexicons](https://github.com/knaw-huc/globalise-tools/tree/main/pipelines/langdetect/lexicons) are published with the pipeline.

**Reconciling the two.** The two results were combined with a fixed set of rules ([gt_classify_language.py](https://github.com/knaw-huc/globalise-tools/blob/main/scripts/gt_classify_language.py)), applied in this order:

1. A line with six letters or fewer is too short to classify and counts as unknown.
2. If the character model's language is among the best lexicon matches and its confidence is at least 0.5, the models agree and that language is assigned.
3. If the best lexicon match is Dutch with a score of at least 0.5, the line is Dutch, whatever the character model says. This keeps Dutch lines with many French or Latin loan words from being classified as French or Latin.
4. If the character model says Dutch and the lexicon score is at most 0.5, the line is Dutch.
5. A line consisting of a single word that is not Dutch counts as unknown, so that a name or a single foreign word does not make a line non-Dutch.
6. If the character model's confidence is at least 0.9 and higher than the lexicon score, its language is assigned.
7. If the lexicon score is at least 0.5 and at least as high as the character model's confidence, the best lexicon match is assigned.
8. Otherwise the line counts as unknown.

**From lines to pages.** For each paragraph region, a language was assigned if it accounts for at least a quarter of the region's lines, with lines classified as unknown included in the count. A language other than Dutch must in addition occur on at least three lines. The first rule allows a region to be assigned two languages, for example when it has Dutch and French in parallel columns. The second keeps short phrases from counting. A page receives every language assigned to any of its paragraph regions, and *unknown* if none was assigned. Languages are recorded as [ISO 639-3](https://en.wikipedia.org/wiki/List_of_ISO_639_language_codes) codes.

**Non-Latin scripts and manual corrections.** The automatic method cannot identify languages in non-Latin scripts, because Loghi cannot read them. On such pages, Loghi produces Latin characters that look similar, such as digits, and otherwise falls back on rare letters and symbols, such as ꝝ, ȼ or ꝕ. The project searched the transcriptions for unusual combinations of such characters and leafed through volumes whose inventory descriptions mention documents in other languages. The pages found this way are listed in `non-latin.scripts.tsv` (186 pages, including 8 in cipher). A separate list, `corrections.lang.tsv`, contains 884 manual corrections and additions to the automatic identifications. Both are merged into the published `pages.lang.tsv`.

**Results.** `pages.lang.tsv` covers 4,498,686 pages in 6,914 inventory numbers.

| Language(s) of a page                  |     Pages | Share |
| -------------------------------------- | --------: | ----: |
| Dutch only                             | 4,349,193 | 96.7% |
| Unknown                                |   136,427 |  3.0% |
| At least one language other than Dutch |    13,066 |  0.3% |

Pages with each language, alone or together with others: French 5,604; English 3,600; Latin 2,202; Portuguese 583; Malay (Latin and Arabic script) 507; Spanish 273; German 139; Sinhala 113; Danish 31; Chinese 20; Italian 18; Persian 8; Tamil 8; cipher 8; Japanese 6; Bengali 3; Gujarati 2; Buginese 2; Church Slavonic 2; Hebrew 1; Ancient Greek 1.

**Reliability.** The identifications have only been tested qualitatively; there is no quantitative evaluation. Arno Bosse checked a sample of scans by hand, and reviewed every scan listed in `non-latin.scripts.tsv` and `corrections.lang.tsv`. According to these checks, precision is very high: Dutch pages are rarely classified as non-Dutch, and non-Dutch pages are almost always assigned the right language. Recall is lower: some pages in other languages are classified as Dutch or unknown, for instance individual pages within a French document. Most unknown pages contain too little text, such as blank pages between documents; others are tables with mostly numbers, or pages bound upside down or sideways. The list of non-Latin-script pages is not exhaustive. Because any threshold for mixed-language pages is a choice, `nondutch-pages.lang.tsv` and `unknown-pages.lang.tsv` include the text of the paragraph regions and a link to each page, so that researchers can apply their own criteria.

**Credits.** Bram Buitendijk, Maarten van Gompel and Arno Bosse (KNAW Humanities Cluster).

<!-- TODO: the identifications were made on the PageXML of the earlier transcriptions (last regenerated 4 July 2025, "after receiving new pagexml data"). Check whether they match the transcriptions on the portal (annotation pages generated September 2026), and whether the pipeline will be run again. Also explain why pages.lang.tsv covers 4,498,686 pages while the corpus has about 4.8 million scans. -->

<!-- TODO: state whether and how the portal shows the language of a page and allows filtering by language, and whether the language data will be deposited on DataverseNL. -->

## Document identification

| Component                                                                     | Description                                                                                                                      | Link                                                                                      |
| ----------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Globalise documents                                                           | Database and scripts for identifying documents, and for exporting the IIIF collection and manifests                              | <https://github.com/globalise-huygens/documents>                                          |
| TANAP index and establishment reconstructions                                 | Introduction to the TANAP index, its coverage, and document lists per VOC establishment (Renate Smit, 2025)                      | <https://docs.globalise.huygens.knaw.nl/tanap/tanap-index-establishment-reconstructions/> |
| GLOBALISE – Document Segmentation of the VOC Archives                         | The resulting documents, the evaluation, the method, and the code and inputs needed to reproduce them (5.7 GB)                   | <https://doi.org/10.34894/P826UY>                                                         |
| GLOBALISE – Digitized Indexes of the Dutch East India Company OBP (1602-1799) | Document-level index entries from the TANAP and Nationaal Archief (Dutch National Archives) finding aids (version 4.0 used)                                | <https://doi.org/10.34894/OP20NM>                                                         |
| Early Modern Dutch Colonial Court Records (Resilient Diversity project)       | Court cases of the Councils of Justice of Batavia and the Cape, used as documents in volumes without an index (version 3.0 used) | <https://doi.org/10.34894/S1BIHJ>                                                         |
| Overzicht van Generale Missiven in het archief van de VOC                     | The *Generale Missiven* identified by hand (version 5.0 used, with corrected first and last scans of 3 missives)                 | <https://doi.org/10.34894/SRDMFU>                                                         |
| GLOBALISE – VOC Document Segmentation Dataset                                 | Dataset for training and evaluating document segmentation (version 3.0 used)                                                     | <https://doi.org/10.34894/XAJ12C>                                                         |
| SKOS Thesauri for VOC Archival Document Classification                        | Document types: the TANAP classification and the Globalise classification (version 1.0 used)                                     | <https://doi.org/10.34894/B2WBZZ>                                                         |

Publication: Schnober et al. (2024), *Page Embeddings: Extracting and Classifying Historical Documents with Generic Vector Representations* (`Schnober2024` in the bibliography).

### The segmentation model

The documents were identified with a single segmentation model, applied to all 6,914 inventory numbers and stored as the method *Segmentation model* (final run and import: 30 October 2026). A plain-language summary and the counts per kind of document are on [How the data was produced](/pages/research-responsibly/data/production.md#3-identifying-documents).

**Inputs.**

* The index entries of the *Digitized Indexes* (TANAP index and Nationaal Archief typescripts), combined with the corrected TANAP list in the physical order of the volumes. The *Digitized Indexes* list some documents more than once, once for each settlement the indexers filed them under (in inventory 3558, OBP 95419 under *Batavia* and 95420 under *Japan* describe the same report). Entries in the same inventory with the same description, folios and dates were merged into one document, linked to all of their settlements and index identifiers (991 entries in 943 groups).
* The 933 [*Generale Missiven*](https://doi.org/10.34894/SRDMFU) identified by hand, which override the model (start, extent, title and dates).
* The court cases of the [*Early Modern Dutch Colonial Court Records*](https://doi.org/10.34894/S1BIHJ) (Resilient Diversity project), used for *Raad van Justitie* volumes without an index. A case with a start and end scan is a fixed document, and the ranges of the individual accused are its parts.
* The HTR text and the PageXML layout of [*VOC transcriptions v2*](https://doi.org/10.34894/50ZYWS) (version 1.0), the page metadata of every scan (folio numbers, headers, signatures, blank pages), and GloBERTise page embeddings. The embeddings cover 95% of the scans; nearly all scans without one are blank.
* As ground truth, the 22 inventories segmented by hand, published as the [*GLOBALISE – VOC Document Segmentation Dataset*](https://doi.org/10.34894/XAJ12C): documents, parts, documents sharing a scan, and the types of non-document pages.

**Method.**

1. **Scan features.** Predictors describe every scan:
   * opening and closing formulas in the text, and a closing followed by a new opening on the same page;
   * how well the text matches an index entry's description;
   * blank pages, text length, and text that recurs on nearby scans (such as a small sheet scanned on top of a larger page);
   * position in the inventory and signature marks;
   * page and folio numbers, cleaned of misreadings, stamps and restarts of the numbering;
   * running headers and header dates, language changes and marginalia;
   * page layout from the PageXML: where text starts and stops, gaps, headings and catch-words;
   * GloBERTise page embeddings: kNN start scores, similarity with the neighbouring scans, and linear probes for first, last and non-document pages.
2. **Scan models.** Four logistic regressions turn the features into scores per scan. Each answers one question:
   * **start:** does a document, or a part of one, begin on this scan?
   * **end:** does a document end on this scan?
   * **same scan:** given that a document starts here, does the previous one end on this same scan? This is typical of copy-books, in which one letter ends halfway down a page and the next copy begins below it.
   * **non-document:** is the scan a cover, blank page, table of contents, title page or other page outside the documents?

   Each regression combines 72 features of the scan itself with the same features of its neighbours, because a boundary is often recognised by what lies next to it. For example, a start is likely after a scan that ends with a closing formula, or is followed by a blank page. The weights were fitted on the 22 hand-segmented inventories. A missing feature, such as the layout of a scan without PageXML, counts as neutral.

   The result is a score per scan for each question, expressed as log-odds: 0 means a 50% chance, +2 about 88%, and −2 about 12%. Among the strongest signals are:
   * for a start: text beginning at the very top of the page, and text that differs from that of the previous scan (measured with the embeddings);
   * for an end: the page numbering starting again on the next scan;
   * for both: being near the start or end of the inventory, where covers and indexes are bound.

   On their own, these scores treat each scan separately. A **length prior** adds how plausible a document of a given length is, learned from the documents in the hand-segmented inventories (most are short: half have three scans or fewer). It discourages, for example, splitting a long letter into many short pieces on weak evidence.

3. **Index alignment.** The index lists the documents of a volume in the order in which they are bound, so their start scans must follow that order: the alignment is *monotone*. It works in two steps.

   First, for every entry, the model lists up to 20 candidate start scans, each with a score:
   * **exact:** a scan whose page or folio number equals the entry's start folio, with a correction for entries starting on the verso of a leaf;
   * **interpolated:** scans near the position estimated from the nearest numbered pages, scoring less the further they are from it (the number of scans per folio is estimated per volume, as it differs between paginated and foliated volumes and between single and double scans);
   * **text:** scans whose opening words match the entry's description;
   * **register:** for registers of papers, pages recognised by the entries they list.

   Each candidate's score also includes the scan's start score from the scan models, and whether the date in the running header agrees with the entry's date.

   Second, the model chooses one candidate for each entry so that the entries never go backwards in the volume and the total score is highest. Choosing each entry's best candidate on its own would let a single misread folio number pull an entry far out of place. Instead, the total also scores each pair of consecutive entries:
   * **span:** how well the number of scans between them fits the number of folios that the index gives the first one;
   * **shared scan:** a cost when both start on the same scan (a letter and its enclosures can, but this costs more the further apart their folios are in the index, and is ruled out after an entry that covers more than one folio);
   * **skipped entry:** a cost for every entry left without a place, so that entries are only skipped when no candidate fits.

   Trying all combinations would be impossible for volumes with hundreds of entries. A *dynamic programme* finds the best one efficiently: it works through the entries in order and keeps, for every candidate of the current entry, only the best placement of the entries before it.

   Entries without a usable candidate are then placed between their placed neighbours, on the strongest start evidence, drawn towards the position their own folio implies. Titles that announce a number of documents (*Vier brieven van Ternaten ...*; 6.6% of the index titles) make the model look for that many parts: it finds 71% of the starts inside such entries, against 57% without this.

4. **Segmentation.** A second dynamic programme divides the whole volume into documents and stretches of non-document scans. Of all possible divisions, it chooses the one with the highest total score. The total adds up:
   * for every document, the start score of its first scan, the end score of its last scan and the length prior;
   * for every boundary, the same-scan score: the next document starts on the same scan, on the next scan, or after non-document scans;
   * for every scan outside the documents, the non-document score.

   The placed index entries are fixed starts, a document never starts on a blank scan, and only blank scans (or scans that mostly repeat text from nearby scans) may lie outside documents.

   Because the whole division is scored at once, a single strong signal is not always enough for a boundary. In one case, a scan had a start probability of 79% (+1.32), but the previous scan had an end probability of only 54% (+0.17). Splitting the 32-scan document there into documents of 12 and 20 scans cost 1.91 in the length prior, so the split lost by 0.42 and was not made.

   Documents are then labelled as index entries, court cases, unindexed documents, or parts. A part is a document that falls within the page range of the preceding index entry, such as an enclosure or appendix. Index entries are never parts of each other. Title pages lie outside documents, as in the hand-segmented inventories.

**Evaluation.** The model was cross-validated on the 22 hand-segmented inventories, which hold 2,532 document starts: each inventory was scored with a model fitted on the other 21, including the embedding probes. The *Generale Missiven* (920 letters in 545 inventories) were used for evaluation only, and scored by the model fitted on all 22 inventories. With an exact scan match (±1 scan in brackets):

|                                                 | With index    | Without index |
| ----------------------------------------------- | ------------- | ------------- |
| Top-level starts, F1                            | 80.6 (91.3)   | 53.0 (66.0)   |
| All starts, including parts, F1                 | 69.2 (78.2)   | 53.4 (64.0)   |
| All ends, F1                                    | 63.6 (77.1)   | 52.2 (63.8)   |
| End correct, given a correct start              | 66.8% (80.6%) | 58.3% (70.6%) |
| Same-scan boundaries, F1                        | 89.3          | 90.0          |
| Non-document scans, F1                          | 69.2          | 67.9          |
| *Generale Missiven*: starts found               | 88.9% (94.0%) | 64.9% (70.4%) |
| *Generale Missiven*: false starts per 100 scans | 0.14          | 0.15          |

* **Index entries placed on the right scan.** 79.4% in the hand-segmented inventories (91.2% within one scan), and 76.3% in the *Generale Missiven* (81.9%).
* **Baseline.** For comparison, a baseline that splits on blank pages and signatures finds 71.7% of the starts of the *Generale Missiven*, with 0.35 false starts per 100 scans.
* **Parts without an index.** In the hand-segmented inventories, some documents are parts of others, such as enclosures. Without an index, the model has no way to tell this, so when it correctly finds where an enclosure begins, it reports that as the start of an ordinary document. Strictly, the top-level score would count such a start as a false start, although the start itself is right. These starts (373) are therefore not counted in the top-level score without an index. Counted as errors, the F1 score would be 47.0 instead of 53.0.
* **Title pages.** The model still starts a document on its title page in about one in five cases.
* **Choice of test set.** The *Generale Missiven* are much longer than most documents (median 49 scans, against a median of 3 in the hand-segmented inventories and in the archive as a whole), so they mainly test long documents. Models were therefore chosen on the hand-segmented inventories.

**Titles, dates and types.**

* **Who made the title.** Every document records the source of its title (`title_source`): `VOC` (an index entry, or a *Generale Missive* identified by hand), `Resilient Diversity` (court cases) or `inferred`. Titles not given by the VOC are stored in square brackets.
* **Inferred titles** take the form *type, place, date*.
  * The type comes from a classifier on the opening of the first page and the end of the last page, trained on documents with an index entry. Cross-validated, it is right for 84% of the documents, and assigns a type to 78% of them at a confidence threshold of 0.5.
  * Place and date come from the closing formula on the last page or the page before, read with the Globalise entity annotations; failing that, from the last full date on the last page or the date in the running header.
  * Places are first matched to the **VOC gazetteer**: the Globalise dataset on the [organisational structure of the VOC](https://doi.org/10.34894/2VNEUG). It lists the Company's offices and establishments (247 in all, such as the *comptoir* of Surat or the government of Ambon), with their names and spelling variants, their place in the hierarchy of the Company and, by period, the place where they were located (as a GLOB identifier of the places dataset). The closing formula of a letter usually names such an office (*Gamron*, *Cochin*). A place is matched to an exact label of the gazetteer, then to an exact name or variant in the [Globalise places dataset](https://doi.org/10.34894/UFFFNO) (version 3.0), and finally to the closest gazetteer label, to allow for misreadings. It is shown as written, with the preferred label of the places dataset in brackets: *Batavia (Jakarta)*.

  <!-- TODO: the organisational structure dataset (https://doi.org/10.34894/2VNEUG) has not yet been published on DataverseNL; check the link once it has. -->

* **Dates of index entries.** Where the enriched index has no date, dates were parsed from the entry's description. On entries whose dates were known, the parser agreed with them for 97% of begin and end dates. Missing years of dates such as *dato 14 September* were inferred from the typescript's year and the neighbouring entries; with years hidden as a test, this was right in 99.3% of cases with a receipt date and 92.1% without.
* **Checks of dates after the segmentation.** Dates that lay more than two years outside the years of the inventory or typescript (1,499) were checked against evidence independent of the entry's description: the document's own text, the previous entry for *Dito* entries, and the years of the typescript and inventory. Of these, 1,194 were kept (mostly periods covered, or older acts the description names), 217 were corrected, 1 was cleared, and 87 were flagged and left alone. This changed the dates of 218 documents and of the index entries they took them from.
* **Cleaning of titles after the segmentation.** The titles from the typescripts were read by OCR. Their spacing and hyphenation were corrected (*Brie fje* → *Briefje*, *No-vember* → *November*) in 919 documents and the index entries they took them from; their wording was not changed. The segmentation itself read the uncorrected dates and titles, so its boundaries are not affected.
* **Identifiers.** Each document is linked to its Globalise document type (and, for index entries, the TANAP type), to its index identifiers (OBP, TANAP, typescript, and OBP NT, the Nationaal Archief's new detailed finding aid), and to the place as a GLOB identifier of the Globalise places dataset (`place_glob_id`). A few places of inferred titles are missing from the places dataset and have no GLOB identifier.
* **Evidence.** How the model found each document is stored with it as JSON evidence. This covers the index placement, the page numbers and dates read, the start and end probabilities, and their main reasons.

**Data, code and reproducibility.** Everything is in the deposit [*GLOBALISE – Document Segmentation of the VOC Archives*](https://doi.org/10.34894/P826UY):

* the results, with a codebook: the documents, their scans, the direct output of the segmentation, the inferred titles, and the records of the date and title corrections;
* the Digitized Indexes with each entry's start and end scan;
* the full evaluation output and its definitions;
* a description of the method, including the approaches that were tried and dropped;
* the code and the fitted model, the part of the documents database that the method reads, the transcriptions, the page layout, and the page embeddings or the features computed from them.

Run from the deposit and two published datasets on 6 November 2026, the code reproduced all 636,542 segments with identical boundaries, and the inferred titles and the evaluation exactly. Embeddings computed again from the sources differ slightly, so a segmentation from the sources is close to these results, but not identical.

**Credits.** The segmentation was made in the Globalise project by Lodewijk Petram, with Renate Smit (the ground truth of the hand-segmented inventories and the Globalise document classification), Kay Pepping (the digitisation of the typescripts, the ground truth of the *Generale Missiven*, and segmentation scripts), Leon van Wissen (segmentation scripts and the documents database), Brecht Nijman (segmentation scripts) and Marijn Koolen (the embedding pipeline).

<!-- TODO: the globalise-huygens/documents repository, linked in the table above, will not be kept. The scripts that export the IIIF collection and manifests are not in the deposit: decide where they will be kept, and update the link. -->

<!-- TODO: check where on the portal a user can find the source of a title (title_source) and the evidence of a document, and refer to it here. -->

<!-- Sources: README, METHODS and METRICS of the deposit (https://doi.org/10.34894/P826UY, draft of 6 November 2026), README of the documents repository (branch llm-definitive-doc), cross-validated evaluation of the final model (evaluate-20261105b.log, 5 November 2026), and its database, queried 2026-11-06. -->

## GloBERTise

We created our own encoder: GloBERTise. GloBERTise is an encoder language model with a RoBERTa architecture, pre-trained from scratch on transcriptions of the VOC archives, and therefore specialised in early modern Dutch as used in the archive. It is the basis for the entity and event recognition models, and produced text embeddings for the document segmentation module.

| Component         | Link                                                   |
| ----------------- | ------------------------------------------------------ |
| Model             | <https://huggingface.co/globalise/GloBERTise>          |
| Pre-training code | <https://github.com/globalise-huygens/GloBERTise>      |
| Evaluation code   | <https://github.com/globalise-huygens/GloBERTise-eval> |

Publications: Verkijk, Vossen & Sommerauer (2025), *Language Models Lack Temporal Generalization and Bigger is Not Better* (`Verkijk2025`); Verkijk & Vossen (2026), *Out-Of-Tune rather than Fine-Tuned* (`Verkijk2026a`).

Different from some other historical encoder models, we did not filter out any noisy data from the pre-training dataset. We wanted the model to be familiar with the kind of noise it can come across in downstream tasks. Specific information on the paramater settings can be found in our [pre-training code repository](https://github.com/globalise-huygens/GloBERTise). There are several advantages of working with a domain-specific encoder model like GloBERTise. Firstly, it showed to perform better on our downstream tasks than any other models we tested. We show this in [our publication on event detection](https://aclanthology.org/2025.findings-acl.1060.pdf), [our publication on named entity recognition](https://anthology.ach.org/volumes/vol0003/fine-grained-named-entity-recognition-for-east/10.63744@DRbhWNTzqNzR.pdf), [our publication on embedding evaluation](https://aclanthology.org/2026.loreslm-1.45.pdf) and our intern's [master's thesis on semantic role labelling](https://home.cltl.labs.vu.nl/static/data/theses/thesis_Hannah_Goossens_2025.pdf)). Secondly, it is much more lightweight than larger multilingual encoder models (and, of course, than generative LLMs), which is relevant when running inference with a model on five million scans. Thirdly, only using the archival texts as pre-training data ensures that we know for certain that any biases the model adopted from the data come from the archives. For more information about this, read the [page on Bias & Limitations](/pages/research-responsibly/ethics/bias-and-limitations.md). Creating GloBERTise allowed us to create completely sovereign technology for our event and entity recognition. 

## Named entity recognition

The NER model labels tokens in the normalised page text with one of 15 categories:

| Label      | Description                                                   | Example              |
| ---------- | ------------------------------------------------------------- | -------------------- |
| PER_NAME   | Name of person                                                | Tilling              |
| PRF        | Profession, title                                             | Conincx              |
| STATUS     | (Civic) status                                                | veduwe, slaaf        |
| PER_ATTR   | Other person attributes                                       | manspersoon          |
| LOC_NAME   | Name of location                                              | Sumatra              |
| LOC_ADJ    | Adjective derived from a location name                        | Ternaats             |
| ETH_REL    | Ethno-religious designation, not derived from a location name | Moor, alfoerees      |
| CMTY_NAME  | Name of commodity                                             | peper                |
| CMTY_QUAL  | Commodity qualifier, such as colour or processing             | gemeen gebleekt      |
| CMTY_QUANT | Quantity                                                      | 840 pikol            |
| SHIP       | Ship name                                                     | Abigail              |
| SHIP_TYPE  | Ship type                                                     | jacht                |
| ORG        | Name of organisation                                          | Compagnie, Comptoir  |
| DATE       | Date                                                          | 14e, ultimo Februari |
| DOC        | Document                                                      | Jongste, brief       |

The labels and examples are taken from the annotation guidelines. Some labels (STATUS, ETH_REL) capture categories used in the sources themselves, including colonial designations of status and ethnicity; see [Colonial context](/pages/research-responsibly/ethics/colonial-context.md#colonial-terminology-and-categories).

| Component                                | Link                                                                                         |
| ---------------------------------------- | -------------------------------------------------------------------------------------------- |
| Annotation guidelines                    | <https://github.com/globalise-huygens/finegrained-hist-ner/blob/main/docs/ner-guidelines.md> |
| Annotations, training and inference code | <https://github.com/globalise-huygens/finegrained-hist-ner>                                  |
| Inference model used on the corpus       | <https://huggingface.co/globalise/globalise-NER>                                             |
| Training dataset (train A+B)             | <https://huggingface.co/datasets/globalise/globalise_NER_token_classification_dataset>       |
| Development model (train A+B)            | <https://huggingface.co/globalise/globalise_NER_token_classification>                        |
| Development model (train A+B+vocgm)      | <https://huggingface.co/globalise/globalise_vocgm_NER_token_classification>                  |

Publication: Arnoult, Nijman & Van Wissen (2025), *Fine-grained Named-Entity Recognition for the East-India Company domain* [@Arnoult2025].

<!-- Sources for the subsections below: Arnoult, Nijman & Van Wissen 2025 (https://doi.org/10.63744/DRbhWNTzqNzR), sections 2–5 and tables 2–9; for the inference model: README, cfg/train_for_inference.yaml, cfg/inference_invnr.yaml, dvc.yaml and the file lists of data/annotations/*.zip in https://github.com/globalise-huygens/finegrained-hist-ner (commit of 19 January 2026, retrieved 2026-12-03). -->

### The label set

The label set was developed by historians in the project together with domain experts. It goes beyond the usual categories of person, location and organisation in two ways [@Arnoult2025]:

* **Other things of historical importance.** Commodities (CMTY_NAME, CMTY_QUAL, CMTY_QUANT), ships (SHIP, SHIP_TYPE) and documents (DOC) are labelled as well.
* **People who are not named.** Colonial subjects are much less often mentioned by name in the VOC sources than Company servants, and more often by their status, title, profession or origin. The labels PRF, STATUS, PER_ATTR and ETH_REL were added so that these people can also be found in the text.

A pilot round with four annotators started from 21 labels. This was reduced to 15 by merging several of the person labels and by dropping the distinction between locations and polities. Whether a place name refers to a place or to a state is decided later, at the [entity linking](#entity-linking) stage.

Each word or phrase gets only one label, and compound expressions are split into their parts:

```text
[Mousabeeck]PER_NAME, [Ambassadeur]PRF den [Conincks]PRF van [Persia]LOC_NAME
een [deens]LOC_ADJ [comp„s]ORG [scheepje]SHIP_TYPE
```

(Musa Beg, Ambassador to the King of Persia; a small Danish Company ship.)

### Annotated data

Historians who already knew the archive or similar sources annotated 26 documents from the OBP, dated 1618 to 1782, in the annotation tool INCEpTION. The documents were chosen from those where the layout and text had been recognised well, so that headings, paragraphs and margin notes were clearly separated. After the pilot, annotators worked in pairs, and a curator checked every document.

Agreement between annotators on the labels rose from about 80% to about 90% after the guidelines had been clarified, even as new annotators joined. Disagreement remained where the right label depends on knowledge that the text itself does not give. *Samarijnsche* (of the Zamorin, the ruler of Calicut) is a title (PRF), but can easily be taken for an adjective derived from a place name (LOC_ADJ). *Tidoorsche* (from Tidore) is LOC_ADJ, whereas *Alfoerese*, a colonially applied ethnic category rather than a place, is ETH_REL. Annotators could consult glossaries and the reference data.

For training, the text was split into tokens with spaCy (`nl_core_news_lg`) and cut into sequences of at most 240 tokens. The punctuation of the sources is too irregular to split them into sentences reliably.

In the paper, the annotations were divided into two sets:

* **Set A** was split at random into training data (*train A*, about 3,900 entity mentions) and validation data.
* **Set B** was split by document into training data (*train B*) and a test set of three documents with 888 entity mentions.

Together, train A and train B contain about 5,900 entity mentions. Set B contains more person-related and fewer commodity-related mentions than set A.

### Choice of base model

Five pretrained language models were fine-tuned on train A and compared. Validation scores are the mean of three runs. Test scores were measured on the three held-out documents, counting whole entities.

| Base model                        | Parameters | Validation micro-F1 | Test micro-F1 |
| --------------------------------- | ---------: | ------------------: | ------------: |
| GloBERTise                        |       125M |                81.8 |          66.6 |
| Multilingual BERT, distilled      |       135M |                72.3 |          53.6 |
| Multilingual BERT                 |       177M |                77.6 |          57.4 |
| XLM-RoBERTa base                  |       277M |                77.1 |          55.1 |
| XLM-RoBERTa large                 |       558M |                81.1 |          65.9 |

The F1 score combines precision (the share of the entities found by the model that are correct) and recall (the share of the entities in the text that the model found). GloBERTise scored as well as XLM-RoBERTa large on the validation data and slightly better on the test documents, at less than a quarter of its size. It also learned faster (best result after 15 training epochs, against 29 to 40 for the other models). Because a smaller model is much cheaper to run on almost 5 million pages, GloBERTise was used as the basis for the NER models. GysBERT, a model trained on historical Dutch, was not tested, because much of its training data is literary text from outside the domain.

### Adding external training data

The voc-gm-ner corpus [@Arnoult2021] contains about 18,700 annotated entity mentions in the *Generale Missiven*, letters from the Governor-General and Council in Batavia to the Gentlemen Seventeen. Its text comes from OCR of the printed edition rather than from HTR, and part of it consists of 20th-century editorial notes. The corpus uses only six of the 15 Globalise labels: PER_NAME, LOC_NAME, LOC_ADJ, ETH_REL, ORG and SHIP. Simply adding it to the training data would teach the model that commodities, professions, dates and the other nine categories are not entities, because they are unlabelled there.

The authors therefore introduced **class-agnostic co-training**. For sequences from voc-gm-ner, the probability that the model gives to the nine labels that the corpus does not use is added to the probability of "no entity" before the error is computed. In this way, the model is not penalised for recognising, say, a profession in a sentence where voc-gm-ner leaves it unlabelled.

| Training data               | Test precision | Test recall | Test micro-F1 | Test macro-F1 |
| --------------------------- | -------------: | ----------: | ------------: | ------------: |
| Train A                     |           72.2 |        61.9 |          66.6 |          60.8 |
| Train A + B                 |           74.5 |        65.3 |          69.0 |          63.6 |
| Train A + B + voc-gm-ner    |           77.7 |        63.1 |          69.7 |          64.7 |

More annotated data from the project and the external data both improved the model. The external data mainly increased precision: the model makes fewer false identifications but misses somewhat more entities. On the validation data, the best model reached a micro-F1 of 85.8, much higher than on the test documents. The difference shows how sensitive the scores are to differences between documents.

### Scores per category

Test scores per label for the model trained on train A + B + voc-gm-ner. The first six labels were also present in voc-gm-ner.

| Label      | Test mentions | Precision | Recall |   F1 |
| ---------- | ------------: | --------: | -----: | ---: |
| LOC_NAME   |            92 |      91.4 |   92.4 | 91.9 |
| SHIP       |            14 |      84.6 |   78.6 | 81.5 |
| ORG        |           110 |      85.7 |   76.4 | 80.8 |
| PER_NAME   |            46 |      71.4 |   76.1 | 73.7 |
| LOC_ADJ    |            18 |      58.3 |   77.8 | 66.7 |
| ETH_REL    |            11 |      75.0 |   27.3 | 40.0 |
| SHIP_TYPE  |            21 |      86.4 |   90.5 | 88.4 |
| CMTY_NAME  |            45 |      97.2 |   77.8 | 86.4 |
| PRF        |           175 |      70.6 |   81.1 | 75.5 |
| STATUS     |            27 |      69.0 |   74.1 | 71.4 |
| DATE       |            37 |      61.9 |   72.2 | 66.7 |
| CMTY_QUANT |            14 |      63.6 |   50.0 | 56.0 |
| DOC        |            71 |      73.8 |   44.3 | 55.4 |
| PER_ATTR   |           203 |      85.5 |   23.2 | 36.4 |
| CMTY_QUAL  |             4 |       0.0 |    0.0 |  0.0 |

Several categories occur only a few times in the test documents, so their scores are uncertain. Place names, ship types, commodities and organisations are recognised best. PER_ATTR (generic words for people, such as *manspersoon* or *juffrouw*, and family relations) has the lowest recall: the model found fewer than one in four of these words. This category is relatively rare in the training data but frequent in the test documents, and its low recall accounts for most of the gap between precision and recall overall. Commodity qualifiers (CMTY_QUAL) were not recognised at all in the test documents. The lower score for ships compared with the model trained without voc-gm-ner (F1 92.3) may be due to the editorial notes in that corpus, from which about three quarters of its ship names come.

### The model used on the corpus

The model used for inference, [globalise/globalise-NER](https://huggingface.co/globalise/globalise-NER), was trained on all annotated documents from the *Overgekomen Brieven en Papieren* (OBP; in English the Copied Letters series), that is, the training, validation and test data of sets A and B, together with the training data of voc-gm-ner (historical text only, without the editorial notes). The model is based on GloBERTise, and fine-tuned for 40 epochs with class-agnostic co-training.

Because all annotated documents were used for training, there is no held-out evaluation of this model. The scores of the model trained on train A + B + voc-gm-ner are the best available indication of its quality.

## Event detection & classification

Event detection and classification is done with nine models fine-tuned on GloBERTise. Each fine-tuned model has jointly learned to detect and classify. We use nine different models where each model is an expert on a subset of the event categories defined for this task (since there are 75 in total). This combination of classifiers detect which words refer to an event and assign an event type from the [event ontology](/pages/research-responsibly/data/data-model.md#the-event-ontology) to them.

| Component                                         | Link                                                                                            |
| ------------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| Event ontology and annotation guidelines          | <https://github.com/globalise-huygens/nlp-event-detection/wiki>                                 |
| Collection of event classifier models             | <https://huggingface.co/collections/StellaVerkijk/robe-event-classifiers-for-globalise>         |
| Pilot code                                        | <https://github.com/globalise-huygens/nlp-event-detection>                                      |
| Lexical approach to event detection               | <https://github.com/globalise-huygens/nlp-event-lexical-approach>                               |
| Evaluation of event classifiers                   | <https://github.com/globalise-huygens/nlp-event-classifier-evaluation>                          |
| Validation of model output by external historians | <https://github.com/globalise-huygens/nlp-event-external-machine-output-validation>             |

Publications: Verkijk & Vossen (2023), *Sunken Ships Shan't Sail: Ontology Design for Reconstructing Events in the Dutch East India Company Archives* (`Verkijk2023a`); Verkijk, Sommerauer & Vossen (2024), *Studying Language Variation Considering the Re-Usability of Modern Theories, Tools and Resources for Annotating Explicit and Implicit Events in Centuries Old Text* (`Verkijk2024`); Verkijk, Vossen & Sommerauer (2025), *Language Models Lack Temporal Generalisation and Bigger is Not Better* (`Verkijk2025`); Verkijk & Vossen (2026), *ROBE: Reversed-Order-Biased-Experts for Extracting Extreme Long-tail Events from Historical Texts* (`Verkijk2026b`).

### Methodology and evaluation

The event extraction models were developed in four main steps: collecting training data through human-annotation, pre-training and fine-tuning models, evaluation, and inference. We will elaborate on each step in the following subsections.

#### Annotation

Human-annotation was a process of several years. We first defined the event classes we wanted to extract and formulated a 12-page annotation guideline. This guideline was sharpened at different moments in the annotation process. The event classes we defined were gathered in an ontology that allows for automatic inference between event classes. Any references to events were labelled, regardless of whether we think they actually happened or not (in "the ship did not leave", we still label "leave" as a _Leaving_ event). Annotation was done in teams of two expert historians. We calculated inter-annotator-agreement (IAA) on event detection & classification at three different moments in the annotation process. We used the following metric to calculate IAA:

Ā = ½ (A^xy / S^x + A^xy / S^y)

where _A^xy_ is the number of spans both teams labeled with the same event class (using span overlap, not exact span matching), _S^x_ is the total number of spans annotated with an event class by one annotator team and _S^y_ is the total number of spans annotated with an event class by the other annotator team. We calculate the ratio of agreed upon annotations for both teams. The average of these two ratios is our final agreement score. See the Table underneath for the average agreement scores on event detection + classification (Det. + Class.) and class agreement scores (Class.) between teams in different annotation rounds (R = Round). Agreement was based on partial span overlap. _Before Resolution_ means we apply strict event type matching (if one team annotates _Translocation_ and the other _Transportation_ we count it as no agreement) and _After Resolution_ means we apply the relationships between events as defined as the ontology as a less strict event type matching scheme (we count _Translocation_ and _Transportation_ as a case of agreement because they are only one step away from each other in the taxonomic relations as defined in the ontology). For more elaborate information on our annotation process, we refer to [our paper](https://aclanthology.org/2024.vardial-1.15.pdf)


|                   | **Det. + Class.** |         | **Class.** |     |
|-------------------|-------------------|---------|------------|-----|
|                   | R2                | R3      | R2         | R3  |
| Before Resolution | .49               | .57     | .70        | .68 |
| After Resolution  | .55               | .72     | .78        | .86 |


In total, we annotated 280 scans by hand that served as training data. We annotated 18 scans that served as test data. For the test data, two to four different teams annotated each scan independently from each other. We then adjudicated the annotations by taking the majority vote where possible, and otherwise by reconsidering the annotation guidelines and consulting historians once again.


#### Pre-training and fine-tuning models

We pre-trained our own bespoke encoder model that served as the basis for our event extraction module: GloBERTise. This model is described in [its own section](#globertise) on this page.

We then fine-tuned GloBERTise with the human-annotated data. This was done by adopting a new methodology that we developed to protect the long-tail, which we call _Reversed-Order-Biased Experts_ (ROBE). Our data has an extremely large long-tail. Of the 76 classes that are featured in the training data, 62 have a representation of less than 100 tokens, while the top class (Communication) has a representation of 794 tokens. Therefore, we decided to train 9 different classifiers. 8 of them are experts trained only on a subset of the total group of event classes. We have five experts that were trained on subsets of events that were grouped according to their representation in the training data. For example, we have an expert on the least frequent classes in the training data (with a representation of 10-30 tokens), an expert for the events with a representation of 30-100, etcetera. We also have three experts that were trained on events that were grouped on semantically similar events, because some events might have very different representations but might still be semantically similar. This semantic similarity might help the model find the less represented events in that category. As such, we have an expert for events related to possession, an expert for events related to translocation and an expert for events related to violence, conflict and oppression. We then write a heuristic rule that defines which classifier gets priority over which other classifiers. The classifier (expert) trained on the events that have the least amount of representation in the training data get priority over all others. The expert trained on events related to violence, conflict and oppression gets the second highest priority. The classifier with the lowest priority was one fine-tuned on all events simultaneously. More about this method can be found in [our paper](https://ceur-ws.org/Vol-4340/paper21.pdf).

#### Evaluation

Before testing our final implementation, we also tested different pre-trained models on the task of event detection (not classifying triggers but only detecting them). This test was done when we only had part of the training data available: 107 scans. We performed 15-fold cross-validation on this data to evaluate and we repeated our experiment over 5 seeds. GloBERTise outperforms all others, as shown in the following table:

|              |GysBERT | GysBERT-v2 | XLM-R | BERTje | RobBERT | mBERT | GloBERTise | CRF  | lexicon  |
|--------------|--------|------------|-------|--------|---------|-------|------------|------|----------|
| P-event      | 0.69   | 0.71       | 0.62  | 0.64   | 0.63    | 0.63  | 0.69       | 0.57 | **0.83** |
| R-event      | 0.40   | 0.39       | 0.39  | 0.36   | 0.37    | 0.43  | **0.50**   | 0.30 | 0.22     |
| F1-event     | 0.49   | 0.48       | 0.46  | 0.45   | 0.45    | 0.50  | **0.56**   | 0.39 | 0.34     |
| mention acc. | 0.55   | 0.53       | 0.52  | 0.47   | 0.50    | 0.57  | **0.64**   | 0.40 | 0.34     |

*Scores on detecting events, averaged over data folds and seeds. The best score in each row is in bold. Original table in [@Verkijk2025].*

We also tested different implementations of ROBE. These models were trained with all available training data (280 scans) and tested on the dedicated test data (18 scans). We recognise this test sample is very small, and therefore might not be conclusive. The ROBE+ implementation performed best, which is the one we applied to the complete archive.

|     |**Lexicon** | | | **EtE** | | | **EtE+synth** | | | **ROBE** | | | **ROBE+** | | | |
|-----|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
|     | P | R | F1 | P | R | F1 | P | R | F1 | P | R | F1 | P | R | F1 | Supp. |
| overall | **0.69** | 0.14 | 0.23 | 0.29 | *0.20* | 0.24 | 0.42 | 0.19 | 0.26 | *0.45* | *0.20* | **0.28** | 0.31 | **0.25** | 0.27 | 626 |
| translocation | **0.77** | 0.25 | 0.38 | 0.66 | 0.59 | 0.62 | *0.75* | 0.49 | 0.59 | 0.74 | 0.51 | 0.60 | 0.66 | **0.65** | **0.65** | 208 |
| violence | **1.00** | 0.03 | 0.05 | 0.20 | 0.04 | 0.07 | *0.40* | *0.08* | *0.14* | 0.38 | *0.08* | 0.13 | 0.31 | **0.12** | **0.18** | 73 |

*Scores on classifying events (P = precision, R = recall, Supp. = support, the number of events in the test data). The best score in each row is in bold, the second best in italics. Original table in [Verkijk & Vossen 2026](https://ceur-ws.org/Vol-4340/paper21.pdf).*


We also asked external historians to evaluate our event labels in two iterations of a workshop we hosted. A total of 15 people validated 907 non-unique predictions, and found them to be useful 77% of the time.

#### Inference

We ran the ROBE+ classifiers on all 5 million scans on the Snellius national supercomputer, hosted by SURF. We were given compute under grant numbers EINF-11854 and EINF-18858.

<!-- TODO: document the full event detection methodology (annotation, training data, models used for the portal data, inference, evaluation). Confirm which models produced the event annotations on the portal. -->

## Entity linking

<!-- Source: entity statistics report on inventory_data.parquet and links_data.parquet (entity_statistics.md, dated 2026-11-29). -->

<!-- TODO: document the code and evaluation. Relevant repositories are currently private (nlp-entity-linking, entity-linking-reference-data). -->

Links are stored separately from the entity annotations, one row per link, with the annotation, the target URI, the linking method, the type of match and comments. Targets are either entity records (prefixes `person:`, `ship:`, `place:`, `group:`, `polity:`) or thesaurus concepts (`thesaurus:`). All URIs are normalised to `https://id.globalise.nl`, and links to thesaurus concepts that were later merged or deleted are redirected to the current concept. Links to persons and ships are filtered against the date range of the archival document.

**Totals.** The statistics report gives 131,153,055 entity annotations on 4,388,188 scans in 6,914 inventories, and 97,219,533 link rows. This total counts the 5,455,158 adjectives derived from location names twice, so the number of distinct annotations is about 125.7 million. 70,218,480 annotations resolve to an entity or concept URI.

<!-- TODO: the per-category counts (108,763,252) + 2 × LOC_ADJ (10,910,316) + dates (11,433,783) = 131,107,351, within 45,704 of the reported total, so the total almost certainly counts LOC_ADJ twice. Check whether the 70,218,480 resolved annotations include LOC_ADJ twice as well (79.81% as Place, 8.54% as PersistentItem would be about 4.8 million), and what the remaining 45,704 annotations are. Then restore a percentage. --> Another 23,951,753 rows have no URI: 11,433,783 are interpreted dates, and the rest are candidates from the automatic pipeline that could not be disambiguated, with the candidates recorded in the comments.

**Linking methods.**

| Method                             | Link rows  | Entity types                                                    | Also found by `nlp-entity-linking` |
| ---------------------------------- | ---------: | --------------------------------------------------------------- | ---------------------------------: |
| `nlp-entity-linking`               | 36,656,231 | Persons, places, objects, commodities, organisations            | –                                  |
| Manual linking (fuzzy cluster)     | 18,191,406 | All except dates                                                | 9,570,193                          |
| OpenRefine                         | 13,681,366 | Person-related terms only                                       | 11,867,241                         |
| `gemma-4-12b-it-trained`           | 11,433,782 | Dates only                                                      | –                                  |
| LenticularLens                     | 9,940,550  | Mainly objects (documents, ships) and commodities               | 9,691,209                          |
| Manual linking                     | 7,086,696  | Mainly persons and places                                       | 5,876,699                          |
| Other (three smaller methods)      | 229,502    | Mainly persons                                                  | 125,012                            |

When `nlp-entity-linking` matched an annotation that already had a link to the same URI, the existing row was kept and the agreement recorded in its comments; it did not add a row.

<!-- TODO: explain the methods "definitive_linking" and "cluster_propagation", and the difference between "Manual linking" and "manual". -->

**Types of match.** Of the 73,267,780 rows with a URI, 98.38% are `la:equivalent`. The remaining rows link to thesaurus concepts with `skos:broadMatch` (906,432), `skos:narrowMatch` (163,828), `skos:closeMatch` (100,424), `skos:relatedMatch` (15,053) or `skos:exactMatch` (3,456).

**Targets.**

| Target type                     | Link rows  | Distinct targets |
| ------------------------------- | ---------: | ---------------: |
| Thesaurus concepts              | 53,996,123 | 4,068            |
| Places                          | 13,538,997 | 1,904            |
| Organisations (`group:`)        | 2,949,070  | 93               |
| Persons                         | 2,372,105  | 135,501          |
| Ships                           | 408,252    | 1,493            |
| Polities                        | 3,229      | 32               |
| No URI (dates, unresolved)      | 23,951,753 | –                |

**Coverage per category.** The share of annotations that resolve to a URI, per NER category, is given in [Reference data & entity linking](/pages/research-responsibly/data/reference-data.md#coverage).

## Reference data

| Component               | Description                                                      | Link                                                                                      |
| ----------------------- | ---------------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Reference data pipeline | Converts dataset workbooks into RDF knowledge graphs and JSON-LD | <https://github.com/globalise-huygens/reference-data-pipeline>                            |
| Source datasets         | Datasets on DataverseNL                                          | See [Reference data & entity linking](/pages/research-responsibly/data/reference-data.md) |

## Machine translation

<!-- Sources: README, prompt (prompts/translate_collection.md), scripts (translate_collection.py, page_filters.py, pagexml_text.py, running_headers.py, term_matcher.py, place_matcher.py, page_shift.py) and run reports of https://github.com/globalise-huygens/globalise-translation-experiments (retrieved 2026-11-23); curated-translations/matches.csv in the same repository. -->

<!-- TODO: the translation-experiments repository may not remain available. Replace the links to it with a permanent location for the translations, the code, the prompt and the glossary files (e.g. DataverseNL or Zenodo), and add the dataset to the table below. -->

<!-- TODO: add the figures for the final run (date, scans translated, skipped, retried, overlaid by redo runs) and confirm the settings used for it (effort, thinking). -->

| Component            | Description                                                                                                               | Link                                                                                                                                                  |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| Claude Haiku 5.5     | Large language model used for the translation; thinking off, effort `high`, requests sent through the Message Batches API | <https://www.anthropic.com/claude>                                                                                                                    |
| Translation pipeline | Scripts that prepare the text, glossary and requests, and check and collect the results                                   | <https://github.com/globalise-huygens/globalise-translation-experiments>                                                                              |
| Translation prompt   | The instructions given to the model                                                                                       | [`prompts/translate_collection.md`](https://github.com/globalise-huygens/globalise-translation-experiments/blob/main/prompts/translate_collection.md) |

**Units of translation.** Each inventory was translated as one continuous sequence of scans, in requests of up to 40,000 characters (about 20 scans). A request is closed where a document begins once it is half full, so the model sees whole letters and resolutions where possible. Each request carries the end of the previous page as context (not translated), marks where documents begin (with their titles, from the [document segmentation](#document-identification)) and the language of scans that are not (only) Dutch (from the [language identification](#language-identification)). The model returns one translation per scan.

**Page text.** The text was rebuilt from the PageXML rather than taken from the normalised page text, in which the lines of a marginal note are sometimes merged into the paragraph next to it, so that notes end up in the middle of a sentence. Per page, lines that share a left and right edge form columns; the column with the most text is the main block, and lines beside it form margin notes, which are sent after the main text of the scan. Double scans are split at the gutter. Page numbers, catchwords and signature marks are left out, and words hyphenated over a line break are joined. This was checked on two random samples of 300 inventories (1,500 scans each): margin notes on prose pages come out right; complex layouts, such as two-column registers and accounts, are the weak spot.

**Running headers.** Copy books repeat the source and date of a letter at the top of every page ("Van Siam onder den 8=e Januarij 1704:"). Such headers were removed before translation: a short line counts as a header when a nearly identical line (allowing for transcription errors) occurs on one of the three scans before or after it. In a sample of 400 inventories (275,000 scans), 25–30% of the scans had one. In the test set described below, about 94% of the copy-book headers were removed.

**Page filters.** Only pages without usable text were skipped: blank pages (fewer than 20 characters) and pages of garbled text (of the words, fewer than 25% have four or more letters, and fewer than 10 such words in all). In two test inventories, 37 of 385 (VOC 3773) and 127 of 1,112 scans (VOC 3598) were skipped, nearly all blank. Pages that the model could only render as *[illegible]* were marked as skipped too. Tables, accounts and lists were translated: headings, labels and entries are translated, bare columns of figures are not.

**Glossary.** In each request, words whose meaning in the VOC and Asian context may not be obvious are marked, and explained in a glossary with their Dutch and English label and a short definition. The terms come from:

* the [Globalise thesaurus](/pages/research-responsibly/data/reference-data.md), matched against the page text with fuzzy matching that allows for spelling variants, inflection and transcription errors: all ethnic, religious and caste categories, and the unfamiliar terms among commodities, ship types, occupations, units of measure and financial terms;
* the entity annotations that link a word to the thesaurus, which add spellings the matcher misses (47.0 million linked annotations in 6,913 inventories, 41.9 million of them to 1,709 distinct concepts; export of 16 November 2026). Most links were made after the translations were generated, so the glossaries draw on far fewer links than the final data contains (see [Entity linking](#entity-linking));
* lists reviewed by the project: which concepts to explain, corrections of English labels and definitions, links that are often wrong, and terms the thesaurus lacks.

Place names are matched against the [Globalise places dataset](/pages/research-responsibly/data/reference-data.md). A capitalised spelling variant of a known place is glossed with its standard name: the spelling the VOC corpus uses most, not the modern name. Forts, buildings, Dutch town names (in the corpus mostly ship names) and names shared by different places are not used. Person names are never normalised.

**Output and checks.** For each scan, the model returns the first five words of the scan's transcription (`begins`) and the English (`english`). The pipeline checks that every scan is present and that the `begins` anchor fits this page rather than another page in the request. A second check compares the words that survive translation unchanged (numbers, names, terms kept in the source's spelling) with the transcription of the scan and of the two pages on either side, to find English that belongs to a neighbouring page (a "shift") or that runs on into the next page (an "overlap"). Scans that fail a check are translated again, if necessary on their own, with the English of the neighbouring pages given for orientation only.

The output is one English text per scan, with the model and the time of translation.

### Evaluation of the translations

There are no quantitative measures of translation quality. The project compared the translations with published translations made by historians, from two volumes in the *Harta Karun* series of the Arsip Nasional Republik Indonesia (ANRI) and the Corts Foundation, which give the Dutch text and an English translation of letters from Asian rulers to the High Government in Batavia:

* Hendrik E. Niemeijer et al., *The Diplomatic Correspondence between Asian Rulers and Batavia Castle during the 17th and 18th centuries: The Digital Reconstruction of a Lost Treasure* (Arsip Nasional Republik Indonesia (ANRI) & The Corts Foundation, 2015): three letters, from the Susuhunan of Mataram, the Sultan of Maguindanao and the King of Bone (1697–1700);
* Hendrik E. Niemeijer et al., *The Diplomatic Correspondence between The Kingdom of Siam and The Castle of Batavia during the 17th and 18th centuries* (Arsip Nasional Republik Indonesia (ANRI) & The Corts Foundation, 2016): eight letters from the kings of Siam and their Phrakhlang (1668–1769).

Copies of these eleven letters were found in fourteen places in the Globalise collection, together 195 scans. Several of the Siam letters are given in modernised spelling in the publication, which makes a word-by-word comparison with the transcription harder.

<!-- TODO: add links to the two Harta Karun volumes. -->

The machine translations are somewhat weaker than the published ones. The model fails on some difficult syntax, and it lacks the context the historians had, so some names of places and people are wrong; this is mostly a consequence of errors in the transcription. On the other hand, the machine translation is more literal and follows the original closely, which makes it easier to compare with the scan.

The check for English under the wrong page flagged between 2.4% and 10.0% of the scans in the test runs, and between 2.4% and 5.1% in the runs on the diplomatic letters. Of 30 flagged scans checked by hand, about nine in ten were real shifts or overlaps. Flagged scans were translated again, but the check does not find every case.

## Publishing annotations

The transcriptions, entities and events are converted into W3C Web Annotations with scripts in the [globalise-tools](https://github.com/knaw-huc/globalise-tools) repository of the KNAW Humanities Cluster. The annotation pages on the portal record the exact version of the script used. See [Data model & ontologies](/pages/research-responsibly/data/data-model.md).

<!-- TODO: describe how the translations are published (e.g. as Web Annotations per scan, like the transcriptions) and with which script, once this is decided. -->

## Query expansion

<!-- Sources: Kweepeer README, PLAN.md and man pages kweepeer(1) and kweepeer(5) (https://codeberg.org/proycon/kweepeer, retrieved 2026-11-13); issue globalise-huygens/glob-portal-infomodel#97; module list and responses of https://kweepeer.globalise.nl, retrieved 2026-11-13. -->

| Component                      | Description                                                                                      | Link                                   |
| ------------------------------ | ------------------------------------------------------------------------------------------------ | -------------------------------------- |
| Kweepeer                       | Interactive query expansion service (KNAW Humanities Cluster), written in Rust; licence AGPL-3.0 | <https://codeberg.org/proycon/kweepeer> |
| Kweepeer service for Globalise | The instance used by the portal                                                                  | <https://kweepeer.globalise.nl>        |
| GiGaNT-Hilex                   | Historical lexicon of Dutch of the Instituut voor de Nederlandse Taal (IvdNT)                    | <https://ivdnt.org/corpora-lexica/gigant/> |
| Globalise word embeddings      | Word embeddings trained on the transcriptions of the VOC archives                                | <!-- TODO: add link -->                |

<!-- TODO: confirm which embeddings model the service uses (possibly derived from the GLOBALISE Word2vec Experiment, https://doi.org/10.5281/zenodo.15038313), how it was trained and on which version of the transcriptions, and add a link. The Kweepeer repository (https://codeberg.org/proycon/kweepeer, checked 2026-12-17) does not say: it only shows that the module reads a model in finalfusion format (.fifu, as made with finalfrontier), and the service lists it as "Globalise Word Embeddings". Ask Maarten van Gompel. -->

To help researchers deal with the spelling variation in the archive, the portal expands the words in a search with other spellings and word forms. The suggestions come from **Kweepeer** (from *kweepeer*, Dutch for quince), a query expansion service developed for Globalise by Maarten van Gompel at the KNAW Humanities Cluster. How users work with the expansions is described under [Searching](/pages/learn-get-started/searching-browsing/searching.md#spelling-variants-and-query-expansion).

**How it works.** The portal sends the words of a search to Kweepeer as a query in Lucene syntax. Kweepeer parses the query, looks up each word in its expansion modules, and returns the suggestions per word and per module, together with a template of the query in which each word can be replaced by its expansions. Kweepeer does not search the index itself. The portal shows the suggestions to the user, builds the final query from the original words and the expansions the user keeps, and sends it to the search index. Each word is replaced by a disjunction of the word and its expansions (an *OR* query), so that the structure of the original query, such as *AND* between words, is kept. Words that refer to entities from the reference data, chosen from the suggestions while typing, are not sent to Kweepeer.

**Modules.** Kweepeer can combine several kinds of expansion: lookup in lists of variants, spelling variants within a given edit distance, anagram hashing with [analiticcl](https://github.com/proycon/analiticcl), and semantic similarity with word embeddings. Several of these were tested during development. The project chose the two modules that gave the most relevant results for the VOC archives, and only these are enabled in the service the portal uses:

* **GiGaNT-Hilex** (`inthislex`). Historical spellings and inflected forms of Dutch words from [GiGaNT-Hilex](https://ivdnt.org/corpora-lexica/gigant/), the historical lexicon of the Instituut voor de Nederlandse Taal (IvdNT). Kweepeer does not consult the lexicon online: the service loads a static file of word forms taken from it and looks up each word in that file. It returns every form listed for a word, which can be more than twenty (for example 21 for *nagel*), and nothing for words that are not in the file. The same word list was used earlier in Nederlab and Golden Agents; the IvdNT gave permission for its use in Globalise.
* **Globalise word embeddings** (`embeddings`, a finalfusion module). A model of word vectors trained on the transcriptions of the VOC archives. For each word, the module returns the ten words whose vectors are closest to it, with their similarity scores. The number is a setting of the service (`k = 10`, the default). Because the model was trained on the automatic transcriptions, its nearest neighbours include spelling variants that occur in the archive, transcription errors, case variants and words with punctuation attached, but also words that occur in similar contexts without meaning the same, such as *buskruidt* (gunpowder) for *kruidnagel* (clove).

**Control by the user.** Because both modules can suggest unwanted forms, the expansions are not applied silently. The user can switch expansion on and off for each word, for each module, and for each expanded form.

**Credits.** Maarten van Gompel (Digital Infrastructure department, KNAW Humanities Cluster) and Robert Goené (Clean Code).

<!-- TODO: add the people who integrated Kweepeer into the portal. -->

## The portal

| Component                 | Description                                                                                                       | Link                                                             |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Globalise research portal | Source code of the portal                                                                                         | <https://github.com/globalise-huygens/globalise-research-portal> |
| Kweepeer                  | Query expansion service. See [Query expansion](#query-expansion)                                                  | <https://codeberg.org/proycon/kweepeer>                           |
| Globalise MCP server      | Model Context Protocol server that gives AI assistants read-only access to the search indices and persistent data | <https://github.com/globalise-huygens/globalise-mcp>             |

The MCP server is designed to run as a separate service next to the portal, so that heavy use by AI assistants does not slow down the portal itself. It queries the same search indices. To limit the load on them, it caches responses for 15 minutes, limits the number of simultaneous requests and the time a request may wait for its turn, applies timeouts, limits the length and complexity of queries, caps the size of result sets, and limits each client to 60 tool calls per minute. See [Accessing the data](/pages/research-responsibly/data/access.md#mcp-server).

<!-- TODO: add a short description of the portal's technical architecture (search index, hosting) once final. -->
