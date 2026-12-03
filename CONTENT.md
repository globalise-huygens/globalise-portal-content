# Globalise Portal Content Plan

This document is the editorial  plan for the Globalise research portal.

It records the pages that need to be produced, their purpose, intended audience, suggested content, responsibility and dependencies.

Research guides are included in the structure, but their substantive content will primarily be commissioned from external contributors.

## Status vocabulary

| Status      | Meaning                                          |
| ----------- | ------------------------------------------------ |
| `planned`   | Page identified but drafting has not started     |
| `draft`     | Initial content exists                           |
| `review`    | Ready for editorial and/or subject-matter review |
| `approved`  | Approved for publication                         |
| `published` | Live on the portal                               |
| `later`     | Useful, but not required for launch              |

## 1. Home

All Home content is in `pages/home.md`, the portal's landing page. HOME-02 to HOME-05 are sections of that file, each marked with an HTML comment carrying its ID. Elsewhere in this plan, a section's "landing page" is the `index.md` in its folder.

| ID      | Page                 | File                       | Purpose / key questions                                                                               | Suggested length      | Owner / source                         | Priority  | Status  | Dependencies         |
| ------- | -------------------- | -------------------------- | ----------------------------------------------------------------------------------------------------- | --------------------- | -------------------------------------- | --------- | ------- | -------------------- |
| HOME-01 | Home                 | `pages/home.md`            | What is Globalise? What can I search? Where should I start?                                           | 200 words + cards | Editorial team                         | Essential | draft   | Final UI             |
| HOME-02 | What can I search?   | Section of `pages/home.md` | What archival material, metadata, entities and other data can users search? What are the limitations? | 150 words         | Project team                      | Essential | draft   | Final data model & search index     |
| HOME-03 | Content warning      | Section of `pages/home.md`, links to Ethics | What kind of colonial material might users encounter?                                                 | 50 words          | Manjusha                  | Essential | draft   | none          |
| HOME-04 | Where to start       | Section of `pages/home.md` | Tiles linking to Explore, Research guides, Learn & get started, Research responsibly and About        | —                     | External contributors + editorial team | Essential | planned | Final UI |
| HOME-05 | Featured guides      | Section of `pages/home.md` | Demonstrate research applications through selected research guides (linked from the Research guides tile) | —                     | External contributors   + editorial team                | Essential | planned | Guide selection      |

## 2. Explore

Explore offers two routes into the material: tiles that open the data (the archive and the reference data), and research guides written by researchers. The former Collections and Themes are merged into Research guides.

| ID | Page | File | Purpose / key questions | Suggested length | Owner / source | Priority | Status | Dependencies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EXPLORE-01 | Explore | `pages/explore/index.md` | Orient users to the data entry points and the research guides | 100–300 | Editorial team | Recommended | draft | Final UI; guide selection |
| EXPLORE-02 | Explore the data | Component on `pages/explore/index.md` | Tiles linking to the Catalogue (the archive) and directly to the results tabs in Search for Places, Persons, Ships, Polities & rulers, Organisations and Thesaurus | One line per tile | Editorial team + development team | Essential | draft | Search URLs per entity type |

### 2.1 Research guides

| ID       | Page                     | File                                          | Purpose / key questions                                                                                   | Suggested length                                                    | Owner / source        | Priority  | Status  | Dependencies    |
| -------- | ------------------------ | --------------------------------------------- | --------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------- | --------------------- | --------- | ------- | --------------- |
| GUIDE-01 | Research guides overview | `pages/explore/research-guides/README.md`     | Explain what research guides are and how they support research                                            | 300–500 words                                                       | Editorial team        | Essential | draft   | Guide selection |
| GUIDE-02 | Individual guides        | `pages/explore/research-guides/...`           | How can Globalise be used to investigate this category of material (template `collection.md`) or this historical theme (template `theme.md`)? | 100–150 words + examples (category); ~1,000 words (theme) | External contributors | Essential | planned | Commissioning   |

#### Planned guides to a category of material

* TBA (Melinda)

Guides to a category of material should be treated as a content type rather than merely as static pages.

#### Possible guides to a historical theme

* Animal studies
* Cultural history
* Commodity history
* Diplomatic history
* Environmental history
* Food history
* Genealogical history
* Gender history
* Slavery history
* Social history
* History of science
* Medicine and health
* Technology
* Visual and material culture

The list is non-exhaustive.

## 3. Learn & Get Started

| ID | Page | File | Purpose / key questions | Suggested length | Owner / source | Priority | Status | Dependencies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| LEARN-01 | Learn & Get Started | `pages/learn-get-started/index.md` | Where does a new user begin? Orient users to the section | 200–400 | Editorial team | Essential | planned | Final UI |
| LEARN-02 | Searching & browsing | `pages/learn-get-started/searching-browsing/index.md` | Orient users to the search and browse guides | 100–300 | Editorial team | Essential | planned | Final search |
| LEARN-03 | Searching | `pages/learn-get-started/searching-browsing/searching.md` | How does full-text and structured search work? | 800–1,200 | Editorial team + developers | Essential | draft | Final search |
| LEARN-04 | Filters & facets | `pages/learn-get-started/searching-browsing/facets.md` | How do search and facets work together? | 500–800 | Editorial team + developers | Essential | planned | Final facets |
| LEARN-05 | Browsing | `pages/learn-get-started/searching-browsing/browsing.md` | How do users explore documents, entities, maps and other entry points? | 600–900 | Editorial team + developers | Essential | planned | Final UI |
| LEARN-06 | Understanding results | `pages/learn-get-started/searching-browsing/results.md` | What do result fields, highlights and rankings mean? | 600–900 | Project team + developers | Essential | planned | Final UI |
| LEARN-07 | Using Globalise with an AI assistant | `pages/learn-get-started/ai-assistant.md` | How do users connect an AI assistant to the Globalise MCP server? What can they ask, and how should they check the answers? | 600–900 | Editorial team + developers | Essential | draft | Final MCP server |
| LEARN-08 | Research workflow | `pages/learn-get-started/research-workflow.md` | How can a user move from a research question to archival evidence, inspecting scans, transcriptions, metadata and annotations along the way? | 700–1,000 | Project team | Recommended | planned | Examples |
| LEARN-09 | Citation guide | `pages/learn-get-started/citation.md` | How should documents, entities, datasets and portal output be cited? | 200 | Project team | Essential | draft | Persistent IDs |
| LEARN-10 | Licences & reuse | `pages/learn-get-started/licences.md` | What can users reuse and under what conditions? | 500–800 | Editorial team | Essential | draft | Licence decisions |

LEARN-03 to LEARN-06 sit under Searching & browsing (`searching-browsing/`).

### 3.1 Resources

| ID | Page | File | Purpose / key questions | Suggested length | Owner / source | Priority | Status | Dependencies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RES-01 | Resources | `pages/learn-get-started/resources/index.md` | Introduce the wider resource collection | 300–500 | Editorial team | Recommended | planned | — |
| RES-02 | Bibliography | `pages/learn-get-started/resources/bibliography.md` | Provide a curated reading list | Variable | Editorial team | Recommended | draft | Bibliography |
| RES-03 | Related projects & databases | `pages/learn-get-started/resources/related-projects.md` | Point users towards complementary resources | Variable | Editorial team | Recommended | draft | Curated list |
| RES-04 | Videos | `pages/learn-get-started/resources/videos.md` | Short videos introducing the VOC and Globalise | Variable | Manjusha / Melinda | Recommended | planned | Video production |

## 4. About Globalise

| ID | Page | File | Purpose / key questions | Suggested length | Owner / source | Priority | Status | Dependencies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ABOUT-01 | About Globalise | `pages/about/index.md` | Orient users to the project and its supporting pages | 300–500 | Editorial team | Essential | draft | — |
| ABOUT-02 | What is Globalise? | `pages/about/what-is-globalise.md` | What problem does Globalise address? What are its aims? | ~500 | Project team | Essential | draft | — |
| ABOUT-03 | Ambitions | `pages/about/ambitions.md` | Why Globalise? What were its ambitions around access and research, and what did it achieve and not? | 800–1,200 | Project team | Recommended | draft | — |
| ABOUT-08 | Position | `pages/about/position.md` | What is the project's position towards the VOC, its archives and colonial history? | 600–1,000 | Matthias van Rossum, Manjusha Kuruppath | Essential | planned | — |
| ABOUT-04 | Team & partners | `pages/about/team.md` | Who made Globalise and who collaborated? | 300–500 | Editorial team | Essential | draft | Final team list |
| ABOUT-05 | Archive | `pages/about/archive/index.md` | Preserve project documents and blog posts that record how Globalise developed | 300–500 + list | Editorial team | Recommended | draft | Archived pages (4.1) |
| ABOUT-06 | Methods | `pages/about/methods.md` | Give a high-level account of the transformation from archive to digital research data | 500–800 | Project team & developers | Essential | draft | Final pipeline |
| ABOUT-07 | Outputs | `pages/about/outputs.md` | Publications, presentations, reports, datasets, software and other outputs | Variable | Project team | Essential | draft | Final output list |

All About pages sit directly under `pages/about/`, and the About landing page (ABOUT-01) links to each of them. In the navigation they are ordered: What is Globalise?, Ambitions, Position, Methods, Outputs, Team & partners, Archive.

### 4.1 Archive

Archived pages are reproduced verbatim from the former project website (blog posts) and documentation website (project documents). Editorial work is limited to front matter, an archive notice, a one-sentence author bio, image metadata and checking image rights. See the archive landing page for details.

| ID      | Page | File | Purpose / key questions | Suggested length | Owner / source | Priority | Status | Dependencies |
| ------- | ---- | ---- | ----------------------- | ---------------- | -------------- | -------- | ------ | ------------ |
| ARCH-01 | Mission, Research Themes and Guiding Questions | `pages/about/archive/mission-research-themes.md` | Full project statement (v1.0, 2024), reproduced verbatim from docs.globalise.huygens.knaw.nl | Existing text | Matthias van Rossum, Manjusha Kuruppath | Recommended | draft | Licence: CC BY 4.0 |
| ARCH-29 | GLOBALISE Ethics Policy | `pages/about/archive/ethics-policy.md` | Full ethics policy (v2.0, 2025), reproduced verbatim from docs.globalise.huygens.knaw.nl | Existing text | Mrinalini Luthra, Amber Zijlma | Recommended | draft | Licence: CC BY 4.0 |
| ARCH-02 | Looking back on a successful kickoff meeting (2022-05-23) | `pages/about/archive/blog/looking-back-on-a-successful-kickoff-meeting.md` | Archived blog post, reproduced verbatim | Existing text | Merve Tosun | Recommended | draft | Image rights check |
| ARCH-03 | Rediscovering Early Modern Polities: First Thoughts on Dataset Creation (2022-06-30) | `pages/about/archive/blog/rediscovering-early-modern-polities-first-thoughts-on-dataset-creation.md` | Archived blog post, reproduced verbatim | Existing text | Manjusha Kuruppath | Recommended | draft | Image rights check |
| ARCH-04 | Automatic Event Detection in Early Modern Dutch (VOC) documents: the Annotation Phase (2022-10-04) | `pages/about/archive/blog/automatic-event-detection-in-early-modern-dutch-voc-documents-the-annotation-phase.md` | Archived blog post, reproduced verbatim | Existing text | Stella Verkijk | Recommended | draft | Image rights check |
| ARCH-05 | The (Ground) Truth is out there: an introduction to GLOBALISE’s use of Handwritten Text Recognition (2022-12-13) | `pages/about/archive/blog/the-ground-truth-is-out-there-an-introduction-to-globalises-use-of-handwritten-text-recognition.md` | Archived blog post, reproduced verbatim | Existing text | Maartje Hids and Kay Pepping | Recommended | draft | Image rights check |
| ARCH-06 | Aligning GLOBALISE with Researchers’ Needs (2023-03-01) | `pages/about/archive/blog/aligning-globalise-with-researchers-needs.md` | Archived blog post, reproduced verbatim | Existing text | Merve Tosun | Recommended | draft | Image rights check |
| ARCH-07 | Textile Taxonomies – GLOBALISE’s efforts in defining traded textiles in the Indian Ocean Region (2023-04-05) | `pages/about/archive/blog/textile-taxonomies-globalises-efforts-in-defining-traded-textiles-in-the-indian-ocean-region.md` | Archived blog post, reproduced verbatim | Existing text | Henrike Vellinga | Recommended | draft | Image rights check |
| ARCH-08 | Old Maps, New Discoveries: A Datasprint’s Digital Exploration (2023-11-06) | `pages/about/archive/blog/old-maps-new-discoveries-a-datasprints-digital-exploration.md` | Archived blog post, reproduced verbatim | Existing text | Leon van Wissen | Recommended | draft | Image rights check |
| ARCH-09 | An interactive design collaboration with the University of Utrecht (2024-01-29) | `pages/about/archive/blog/an-interactive-design-collaboration-with-the-university-of-utrecht.md` | Archived blog post, reproduced verbatim | Existing text | Arno Bosse | Recommended | draft | Image rights check |
| ARCH-10 | Thesaurus Treasures: Why We’re Creating a Hierarchical Lexicon of Commodities (2024-02-15) | `pages/about/archive/blog/thesaurus-treasures-why-were-creating-a-hierarchical-lexicon-of-commodities.md` | Archived blog post, reproduced verbatim | Existing text | Kay Pepping | Recommended | draft | Image rights check |
| ARCH-11 | Unearthing Insights at the GLOBALISE Commodity Data Sprint (2024-04-02) | `pages/about/archive/blog/unearthing-insights-at-the-globalise-commodity-data-sprint.md` | Archived blog post, reproduced verbatim | Existing text | Kay Pepping | Recommended | draft | Image rights check |
| ARCH-12 | From ABC to VOC Volume: Utilizing Traditional Finding Aids for the GLOBALISE Infrastructure (2024-06-20) | `pages/about/archive/blog/from-abc-to-voc-volume-utilizing-traditional-finding-aids-for-the-globalise-infrastructure.md` | Archived blog post, reproduced verbatim | Existing text | Renate Smit | Recommended | draft | Image rights check |
| ARCH-13 | Closeness at a Distance? The Port Town Paradox (2024-10-25) | `pages/about/archive/blog/closeness-at-a-distance-the-port-town-paradox.md` | Archived blog post, reproduced verbatim | Existing text | Marc Widmer | Recommended | draft | Image rights check |
| ARCH-14 | The Languages of GLOBALISE (2024-12-11) | `pages/about/archive/blog/the-languages-of-globalise.md` | Archived blog post, reproduced verbatim | Existing text | Arno Bosse | Recommended | draft | Image rights check |
| ARCH-15 | Towards Creating Meaningful Infrastructures for Colonial Archives (2025-03-04) | `pages/about/archive/blog/towards-creating-meaningful-infrastructures-for-colonial-archives.md` | Archived blog post, reproduced verbatim | Existing text | Renate Smit | Recommended | draft | Image rights check |
| ARCH-16 | Yes okay – but what were they doing? (2025-04-07) | `pages/about/archive/blog/yes-okay-but-what-were-they-doing.md` | Archived blog post, reproduced verbatim | Existing text | Stella Verkijk | Recommended | draft | Image rights check |
| ARCH-17 | Incognito Royalty on the Princes Roijael (2025-05-29) | `pages/about/archive/blog/incognito-royalty-on-the-princes-roijael.md` | Archived blog post, reproduced verbatim | Existing text | Ann Heylen | Recommended | draft | Image rights check |
| ARCH-18 | Transcriptions Viewer How-to Guide (2025-07-03) | `pages/about/archive/blog/transcriptions-viewer-how-to-guide.md` | Archived blog post, reproduced verbatim | Existing text | Melinda Susanto | Recommended | draft | Image rights check |
| ARCH-19 | A Gazetteer for the Dutch East India Company Archives: The GLOBALISE Places Dataset (2025-08-01) | `pages/about/archive/blog/a-gazetteer-for-the-dutch-east-india-company-archives-the-globalise-places-dataset.md` | Archived blog post, reproduced verbatim | Existing text | Dung Pham | Recommended | draft | Image rights check |
| ARCH-20 | When Archives Break Hearts (2025-08-08) | `pages/about/archive/blog/when-archives-break-hearts.md` | Archived blog post, reproduced verbatim | Existing text | Asawari Luthra | Recommended | draft | Image rights check |
| ARCH-21 | Guide to finding places in the GLOBALISE corpus of VOC documents (2025-11-05) | `pages/about/archive/blog/guide-to-finding-places-in-the-globalise-corpus-of-voc-documents.md` | Archived blog post, reproduced verbatim | Existing text | Nikhil Bellarykar | Recommended | draft | Image rights check |
| ARCH-22 | Echoes of genocidal erasure: a reflection on historical ‘voices’ and digital infrastructure for colonial archives (2025-12-19) | `pages/about/archive/blog/echoes-of-genocidal-erasure.md` | Archived blog post, reproduced verbatim | Existing text | Matthias van Rossum | Recommended | draft | Image rights check |
| ARCH-23 | Looking Back and Ahead: Access and Research in a Changing Archive (2025-12-30) | `pages/about/archive/blog/looking-back-and-ahead-access-and-research-in-a-changing-archive.md` | Archived blog post, reproduced verbatim | Existing text | Tara Huveneers | Recommended | draft | Image rights check |
| ARCH-24 | Digging deeper in the VOC archives, without the right keywords (2026-02-04) | `pages/about/archive/blog/digging-deeper-in-the-voc-archives-without-the-right-keywords.md` | Archived blog post, reproduced verbatim | Existing text | Arlette Verdonk | Recommended | draft | Image rights check |
| ARCH-25 | Cataplasma and Lienteria: Medical Terms in the VOC Archives (2026-03-27) | `pages/about/archive/blog/cataplasma-and-lienteria-medical-terms-in-the-voc-archives.md` | Archived blog post, reproduced verbatim | Existing text | Linda Robertus | Recommended | draft | Image rights check |
| ARCH-26 | Building Bridges: Archives as Spaces of Reconnection (2026-04-09) | `pages/about/archive/blog/building-bridges-archives-as-spaces-of-reconnection.md` | Archived blog post, reproduced verbatim | Existing text | Tara Huveneers | Recommended | draft | Image rights check |
| ARCH-27 | From acts of resistance and feminist theory to tortoiseshell trade and 17th-century currency – (not) everything I learnt at the GLOBALISE conference (2026-04-16) | `pages/about/archive/blog/not-everything-i-learnt-at-the-globalise-conference.md` | Archived blog post, reproduced verbatim | Existing text | Lina de Swaaf | Recommended | draft | Image rights check |
| ARCH-28 | Documenting the Indonesian princely states (2026-04-21) | `pages/about/archive/blog/documenting-the-indonesian-princely-states.md` | Archived blog post, reproduced verbatim | Existing text | Hans Hägerdal | Recommended | draft | Image rights check |

## 5. Research responsibly

| ID | Page | File | Purpose / key questions | Suggested length | Owner / source | Priority | Status | Dependencies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| RR-01 | Research responsibly | `pages/research-responsibly/index.md` | Orient users to Ethics & Colonial Context, the VOC archives guide and Data & Documentation | 100–300 | Editorial team | Recommended | planned | — |
| RR-02 | Guide to the VOC archives | `pages/research-responsibly/voc-archives-guide.md` | Provide historical orientation for users unfamiliar with the VOC and its archives | 500–1,000 | Manjusha | Essential | planned | Existing guide |

### 5.1 Ethics & Colonial Context

| ID | Page | File | Purpose / key questions | Suggested length | Owner / source | Priority | Status | Dependencies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ETHICS-01 | Ethics & Colonial Context | `pages/research-responsibly/ethics/index.md` | Explain why critical interpretation is essential | 300–500 | Manjusha / editorial team | Essential | draft | — |
| ETHICS-02 | Ethics policy | `pages/research-responsibly/ethics/policy.md` | What ethical principles guided Globalise, and how were they put into practice? Full text archived as ARCH-29 | Summary + reflection | Manjusha / editorial team | Essential | draft | Existing ethics text on https://docs.globalise.huygens.knaw.nl/ethics/policy/ |
| ETHICS-03 | Colonial context | `pages/research-responsibly/ethics/colonial-context.md` | How should users understand colonial terminology, categories and archival structures? | 800–1,200 | Manjusha / Matthias | Essential | draft | Ethics review |
| ETHICS-04 | Bias & limitations | `pages/research-responsibly/ethics/bias-and-limitations.md` | What is missing, distorted or uncertain in the archive and computational processing? | 1,000–1,500 | Project team | Essential | draft | Final models |
| ETHICS-05 | Responsible use | `pages/research-responsibly/ethics/responsible-use.md` | How should users interpret and reuse Globalise material? | 500–800 | Project team | Recommended | draft | Ethics review |

### 5.2 Data & Documentation

| ID | Page | File | Purpose / key questions | Suggested length | Owner / source | Priority | Status | Dependencies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DATA-01 | Data & Documentation | `pages/research-responsibly/data/index.md` | Orient users to the documentation section | 300–500 | Editorial team | Essential | draft | — |
| DATA-02 | What's in the data | `pages/research-responsibly/data/overview.md` | What do users see on the portal (scans, transcriptions, entities, events, documents), and what is it based on? | 700–1,000 | Editorial team | Essential | draft | Final data model |
| DATA-03 | How the data was produced | `pages/research-responsibly/data/production.md` | How does archival material become Globalise data? | 1,000–1,500 | Leon / project team | Essential | draft | Final pipeline |
| DATA-04 | Reference data & entity linking | `pages/research-responsibly/data/reference-data.md` | How were reference datasets selected and constructed, and how were annotations linked to them? | 700–1,200 | Contextualisation team | Recommended | draft | Final datasets |
| DATA-05 | Data model & ontologies | `pages/research-responsibly/data/data-model.md` | How is the data structured? Identifiers, standards (IIIF, Web Annotation, Linked Art), Globalise ontology (GLOBo), event ontology | 800–1,200 | Leon / project team | Essential | draft | Final data model; public ontology release |
| DATA-08 | Event ontology | `pages/research-responsibly/data/event-ontology.md` | What do the event classes mean? Human-readable definitions (EN/NL) of all event classes, grouped in the portal's seven categories; target of the w3id URIs for event classes | Reference (74 classes) | Stella | Essential | draft | Final event categories (glob-portal-infomodel#149); w3id redirects; ontology .ttl release |
| DATA-06 | Technical documentation | `pages/research-responsibly/data/technical-documentation.md` | Detailed models, tools, pipelines and technical specifications | Variable | Project team | Essential | draft | Documentation |
| DATA-07 | Accessing the data | `pages/research-responsibly/data/access.md` | How can users access the data through the API, the MCP server and bulk downloads? | 600–900 | Leon | Essential | draft | Final infrastructure |

## 6. Footer

All footer pages live in `pages/footer/`.

| ID | Page | File | Purpose / key questions | Suggested length | Owner / source | Priority | Status | Dependencies |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FOOTER-01 | Contact & feedback | `pages/footer/contact.md` | Who can users contact and how can they report problems? | 300–500 | Editorial team | Essential | planned | Post-project arrangements |
| FOOTER-02 | Release notes | `pages/footer/release-notes.md` | What changed in data, models and platform? | Ongoing | Editorial team | Recommended | draft | Release process |
| FOOTER-03 | Privacy | `pages/footer/privacy.md` | Explain applicable processing of personal data | — | Huygens/KNAW | Essential | planned | Institutional guidance |
| FOOTER-04 | Cookies | `pages/footer/cookies.md` | Explain cookies and analytics | — | Huygens/KNAW | Essential | planned | Analytics decision |
| FOOTER-05 | Accessibility statement | `pages/footer/accessibility.md` | Explain accessibility commitments, limitations and reporting route | — | Huygens/KNAW + Globalise | Essential | planned | Accessibility audit |
| FOOTER-06 | Disclaimer | `pages/footer/disclaimer.md` | Explain responsibility and limitations | — | Huygens/KNAW | Essential | planned | Legal review |
| FOOTER-07 | Colophon | `pages/footer/colophon.md` | Credit people, institutions, software, datasets, licences and funding | — | Project team | Essential | planned | Final credits |

## Cross-cutting content

Some information should not live on only one page.

### Content warning

A concise warning should appear prominently on Home (the landing page, `pages/home.md`) and where users encounter potentially sensitive archival material. It should link to the fuller explanation under Research responsibly › Ethics & Colonial Context.

### Citation

Citation guidance (LEARN-09) should be available from the Learn section and linked from document, entity and data views where relevant.

### Bias and limitations (optional)

Relevant limitations could be linked contextually from search results, document/entity views and data documentation rather than being confined to the Ethics section.

### Licensing

Licence information should be visible wherever downloads or reusable data are offered.

### Related content

The `related` metadata field should be used to connect Collections, Themes, Resources and supporting documentation.

## Editorial architecture

The portal should make three different user needs visible:

### Learning to use Globalise

**Learn & Get Started** (including Resources)

“How do I operate the tool?”

### Understanding Globalise

**About Globalise + Research responsibly (Ethics & Colonial Context, Data & Documentation)**

“What is this data, how was it produced, and what does it mean?”

### Researching with Globalise

**Explore (Collections + Themes)**

“How can I use this material to investigate historical questions?”

## Future additions

The following may be added later rather than being treated as launch-critical:

* Teaching resources
* Interviews
* Additional videos
* More Collections
* More Themes
* Advanced technical documentation
* Additional research workflows
* Community-contributed content
