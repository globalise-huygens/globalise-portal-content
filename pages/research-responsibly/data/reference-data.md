---
title: "Reference data & entity linking"
subtitle: ""
summary: "How Globalise reference datasets were selected and constructed, and how annotations were linked to them."
type: "page"
slug: "reference-data"
status: "published"

authors: ["Manjusha Kuruppath", "Kay Pepping", "Brecht Nijman", "Lodewijk Petram"]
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

related: ["globalise-data", "how-the-data-was-produced", "data-model-and-ontologies", "browsing", "bias-and-limitations", "colonial-context"]
---

# Reference data & entity linking

<!-- Sources: Globalise datasets on DataverseNL (https://dataverse.nl/dataverse/globalise): descriptions, data envelopes and documentation, downloaded 2026-10-01; README of https://github.com/globalise-huygens/reference-data-pipeline; inventory record https://id.globalise.nl/hdl:20.500.14722/inventory:1056; "Mission, Research Themes and Guiding Questions" v1.0; Globalise Ethics Policy v2.0 (ethics report on the Places Dataset); export of the Globalise thesaurus from PoolParty (concepts.trig in the documents repository, file dated 2026-10-27, last concept scheme modified 2026-10-20); counts of records and concepts checked against the portal's search indexes (person-, place-, ship-, organization-, polity-, thesaurus- and conversion-objects, and annotated-documents.2026.12.10) on 2026-12-17. -->

<!-- TODO: this page depends on the final datasets (dependency "Final datasets" in CONTENT.md). -->

The archives of the Dutch East India Company (VOC) mention thousands of people, places, states and rulers, and ships, as well as goods, units of measure, occupations and groups of people. A keyword search can find a name, but it cannot tell you who someone was, where a place lay, or that *Bantam*, *Banten* and *Bantamm* are the same place. The Globalise project therefore compiled **reference data**: structured, curated information about the entities and concepts that appear in the archive. **Entity linking** connects the entities and concepts recognised in the text in the archive to this reference data.

## What reference data is

Reference data created by the project is information that supports research in the archive. This was compiled by historians on the project from source publications, secondary literature, the VOC archive, and from existing datasets created by other historians. The project reference data is of two kinds: records about **entities**, and definitions of **concepts**.

### Entities and concepts

**Entities** are individual things that existed: one particular place, person, state or ship. Each entity has its own record in a reference dataset, for example a place with its coordinates and name variants, or a polity with its rulers and the period of their rule. The town of Cochin, the kingdom of Kandy and a particular ship called *Amsterdam* are entities. Because different people, places and ships often had the same name, an important part of the work is telling them apart.

Globalise has reference data on the following types of entities:

* places
* polities and rulers
* persons
* organisations
* ships

**Concepts** are kinds of things: categories and terms rather than individuals. *Pepper* is a concept (a kind of goods), and so are the *pikol* (a unit of weight of about 60 kilograms), the rank of *opperkoopman* (chief merchant), the place type *fortification*, and ethnic, religious and caste categories such as those the VOC used to describe people. Concepts are defined in the [Globalise thesaurus](#the-globalise-thesaurus). Among them are:

* commodities
* units of weight, measure and currency
* ethnic, religious and caste categories
* occupations, ranks and titles
* types of places, organisations, ships and documents

Besides entities and concepts, the reference data has **conversions**: records of what a unit of money, weight or measure was worth in another unit, at a given place and time, according to the VOC (see [Weights, measures and currencies](#weights-measures-and-currencies)).

Entities and concepts work together. Entity records use concepts to describe entities: a place has a place type, a person can be described by an occupation, rank or status, a ship by its ship type, and a document by its document type. In the text, the named entity recognition model marks both kinds of words: names of persons, places and ships, which are linked to entity records, and words for commodities, professions, ship types, organisation types or ethnic and religious groups, which are linked to concepts in the thesaurus (see [How the data was produced](/pages/research-responsibly/data/production.md#4-recognising-entities)).

Reference data is curated, but it is not neutral. It reflects the sources it was built from and the choices and expertise of the people who made it. For example, the language competencies of the researchers have meant that English and Dutch language sources have been extensively used as compared to other language material. Because much of the data has been drawn from the colonial archives, and histories written based on the colonial archives, it tends to record colonial names, categories and perspectives more fully than local ones. The researchers devised ways to address these biases about which more can be read here: [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#reference-data) and [Colonial context](/pages/research-responsibly/ethics/colonial-context.md#place-names).

### The Globalise thesaurus

The Globalise thesaurus is a set of controlled vocabularies, each covering one domain, compiled by historians on the project. The concepts in this thesaurus principally help users comprehend the contents of the VOC archives. Each concept has a preferred label in Dutch, often also in English and other languages, and alternative labels for spelling variants and synonyms. Most concepts have a definition with a reference to its source, and concepts are arranged in hierarchies of broader and narrower terms: *pepper* falls under *spices* and, several levels up, under *food and live animals*. **As numerous concepts in the thesaurus have also been sourced from secondary literature relating more broadly to early modern Asia and southern Africa, not all concepts in the thesaurus appear in the archive.**

The thesaurus contains 9,336 concepts in the following vocabularies. A concept can belong to more than one vocabulary: more than 150 occupations, for example, also appear in the South Asia glossary. Similarly, many castes are also occupations.

| Vocabulary | Concepts | What it contains |
| --- | --- | --- |
| Commodities | 4,099 | Goods primarily traded by the VOC, arranged in the categories of the Standard International Trade Classification (SITC), such as food and live animals, crude materials, and manufactured goods. 1,633 concepts are not yet classified. The vocabulary also includes commodities listed and defined in scholarly historical literature on early modern Asia and southern Africa. A separate category covers people who appear on VOC lists of goods. |
| Occupations | 2,402 | Occupations grouped by field of activity (such as administration and government, law, maritime and military occupations), occupations with a VOC-specific meaning, and 986 ranks and titles. Arranged into categories primarily drawn from the Getty Art and Architecture thesaurus. |
| Ethnic, Religious and Caste categories | 598 | Ethnicities, demonyms (names for the inhabitants of a place), castes, religious groups and social strata |
| Person-related concepts | 564 | Forms of address, legal and social statuses (such as *enslaved* or *banneling*, exile), family and other relationships, and kinds of names (such as a ruler's regnal name) |
| Units of measure | 631 | Units of weight, volume, length and area, and currencies |
| Place types | 384 | Kinds of places in the built environment (buildings, settlements, trading posts, plantations), in the natural landscape (bodies of water, landforms), political and administrative divisions, and regions |
| Concepts related to organisations | 280 | Types of organisations by field (government, commerce, military and others), and relationships between organisations, such as *suborganisation of* or *successor to.* Arranged into categories primarily drawn from the Getty Art and Architecture thesaurus. |
| Ship types | 143 | European and Asian kinds of watercraft |
| Globalise document types | 132 | Types of documents by function (such as letters, reports, orders and daily journals), form, production and provenance, and types of documents from other traditions (such as a *fatwa* or a *cartaz*, a Portuguese shipping licence) |
| TANAP document classification | 149 | The categories that the TANAP (Towards a New Age of Partnership) project used to describe documents (in Dutch) |
| Calendrical systems | 77 | Islamic, Javanese Islamic, Malayalam, Sinhala and Tamil calendars, their months and some other concepts related to calendrical systems. |
| South Asia glossary and Japan glossary | 281 and 237 | Terms from these regions across domains: forms of address, ranks, commodities, coins, measures, documents and others |
| Not otherwise classified in this thesaurus | 418 | Terms collected from glossaries and other sources that do not fit or have not been allocated to the other vocabularies |
| Miscellaneous | 86 | Technical terms used in the data, such as the categories of the named entity recognition model, the types of text regions on a page, the two versions of the transcription, the classes of entities, and identifier types |
| Polity related concepts | 4 | Concepts used to create the GLOBALISE polities dataset: rulership, dynasty, elected monarchy and office |
| Necessary Reunions Places | 250 | Place types used to create a gazetteer of places in Kerala (India) in the Necessary Reunions Project |

#### Languages

Labels are given in more than 90 languages. Nearly 3,300 concepts have a label in a language other than Dutch or English, most often Japanese, Persian, Chinese, Arabic, Indonesian, Malay, Vietnamese, Javanese, Portuguese and Turkish.

#### Definitions

Definitions are mostly in English and Dutch and are drawn from dictionaries like the Woordenboek der Nederlandsche Taal, and glossaries related to the VOC and/or early modern Asia and southern Africa and external thesauri like the *Getty Art and Architecture Thesaurus*. Where the project has created or translated a definition, this is marked.

* **Sources.** Most definitions cite their source, with a reference to the project's Zotero library.
* **Links to other vocabularies.** Many concepts are linked to matching concepts in the Getty *Art & Architecture Thesaurus*, the *Cultuurhistorische Thesaurus* of the Rijksdienst voor het Cultureel Erfgoed, Wikidata and, for commodities, the SITC.
* **Offensive and contested terms.** Terms are recorded as they appear in the sources, including terms that are now offensive. Labels of 78 concepts are marked *[PROBLEMATIC TERM]*. For an extended discussion on the theme, see [Colonial context](/pages/research-responsibly/ethics/colonial-context.md#colonial-terminology-and-categories).

The thesaurus also groups types of concepts, from the vocabularies above, to form three collections:

| Collection | Concepts | What it contains |
| --- | --- | --- |
| Gendered concepts (female) | 38 | Concepts from the thesaurus that imply that they apply to people of the female gender |
| Gendered concepts (other) | 7 | Concepts which reference people whose genders go beyond, or do not fit into categorisations that are exclusively male or female |
| Commodities with ritual uses | 11 | Commodities that for some communities have uses related to faith and belief. This collection is incomplete and is chiefly intended as an example of alternative classifications possible with our thesaurus, that work beyond the Company’s paradigms and worldviews. |

You can [browse the thesaurus on the Globalise website](https://globalise.nl/thesaurus) and [download it from DataverseNL](https://doi.org/10.34894/55LFNA):

* Pepping, Kay; Pham, Thuy Dung; Kuruppath, Manjusha; Van Wissen, Leon; Brink, Femke; Nijman, Brecht; Smit, Renate; Vellinga, Henrike; Petram, Lodewijk; Van Rossum, Matthias; Rupesinghe, Nadeera; Mackenzie, Madison; Khusyairi, Johny; Bellarykar, Nikhil; Ravansar, Ramin; Hashemi, Moshen; Schlegel, Jona; Rabecca, Meenu; Aby, Anjana (2026). *GLOBALISE - Thesaurus*. <https://doi.org/10.34894/55LFNA>

Versions of some vocabularies have been published as datasets: commodities, ethnic, religious and caste categories, and document types (see below). See also [Data model & ontologies](/pages/research-responsibly/data/data-model.md#thesauri-and-vocabularies).

### Which name is shown: preferred labels

Every entity and concept has one **preferred label** per language, the name under which it is shown, and any number of **alternative labels**: other names, spellings and translations. The archive, the scholarly literature and present-day usage often name the same thing differently, so choosing the preferred label is an editorial decision. Alternative labels are recorded where possible so a search for a name that is not the preferred label still finds the entity or concept. This is important because entities in the VOC archives can be referenced by numerous labels that vary in spelling and name.

**Places: the modern name.** The preferred label of a place is usually the name by which it is known today, so that users can find it on present-day maps and in current literature. *Batavia* is therefore listed as *Jakarta*, *Ceylon* as *Sri Lanka*, *Formosa* as *Taiwan* and *Bantam* as *Banten*. The names the VOC used, and other historical and local names, are alternative labels. Following the project's ethics policy, the preferred label was chosen for findability, clarity and ethical considerations.

* **Sources.** Most preferred labels were taken from GeoNames, a widely used online gazetteer. Others come from Wikidata, the Getty *Thesaurus of Geographic Names*, the World Historical Gazetteer or scholarly literature on early modern Asia and southern Africa.
* **No modern name.** For places that no longer exist, or for which no modern name was found, the preferred label is taken from historical sources, such as the VOC archive or eighteenth-century Dutch maps. A remark in the dataset says so.
* **Places with the same name.** A short addition distinguishes them, such as a country, a type of place, or the years in which a fort existed: *Madura (Indonesia)*, as distinct from Madurai in India.
* **Limitations.** GeoNames is edited by its users, and it is not always clear where its information comes from or how far it reflects a Western view. To include other perspectives, researchers from India, Indonesia and Taiwan reviewed and added to the dataset on [places](#places).

**Polities**: name used in scholarly literature. Most preferred labels are the accepted names among historians for the polity in question. The preferred label is usually the name and spelling used by most recent historiography to refer to the polity. For creators of the dataset, this meant using the label used by the source that we employed to fill in the dataset.

**All other datasets** have used similar guidelines where the choice of preferred label has been source led, based on the first encountered name for the entity (in the archive, existing datasets or other sources), or the label by which the entity is best known in the present day. For more detailed information about how preferred and alternative labels were chosen, please consult the documentation of the respective datasets. Links to the datasets are in the table of [final reference datasets](#the-final-reference-datasets).

**Concepts: the term in the sources.** Every concept in the thesaurus has a preferred label in Dutch. This is usually the term as the VOC sources use it, in one standardised spelling: *fluit* (a type of ship), *vrijman* (a freed person, or an Asian Christian citizen), *opperkoopman*. At times, these labels are from the glossaries in the scholarly literature that were consulted. The other spellings or names for the same concept found in the sources are alternative labels (*fluijtschip*, *fluitschip*).

* **English.** About 73.5% of the concepts also have an English preferred label. This is either a translation (*huurling*, *mercenary*) or the form usual in English-language scholarship (*fluit*, *fluyt*).
* **Terms from other languages.** Where a term comes from another language, such as Japanese, Tamil, Sinhala, Malay or Persian, it also has a preferred label in that language, in Latin script (*tsūshin*, *Valankai*), occasionally with the original script as an alternative label. The Dutch and English labels are then usually the same term.
* **Terms with more than one meaning.** An addition in brackets distinguishes them. Square brackets give the domain (*mendelika [status]* and *mendelika [beroepen]*, occupations), round brackets the place or context to which a unit or office belongs (*fanam (Sacaram)*, *fiscal (Formosa)*).
* **Offensive terms.** The preferred label keeps the term from the sources, marked *[PROBLEMATIC TERM]* where it is offensive (see above).

## The final reference datasets

| Reference data | Kind | Final dataset | Number of records | Version and date | Download |
| --- | --- | --- | --- | --- | --- |
| Places | Entities | GLOBALISE - Places in the Dutch East India Company Archives (1602-1799) | 7,207 places | Version 4, December 2026 | [DataverseNL](https://doi.org/10.34894/UFFFNO) |
| Polities and rulers | Entities | GLOBALISE - Early Modern Polities in the Dutch East India Company Archives (1600-1815) | 277 polities and 3,121 rulers | Version 3, December 2026 | [DataverseNL](https://doi.org/10.34894/SIAUPO) |
| Persons | Entities | GLOBALISE - Person Reconstructions Dataset | 729,246 unique reconstructed persons. | Version 1, November 2026 | [DataverseNL](https://doi.org/10.34894/IVLA0S) |
| Ships | Entities | GLOBALISE – Ships and Shipping in the Dutch East India Company Records | 24,525 (partially) reconstructed ships | Version 1, December 2026 | [DataverseNL](https://doi.org/10.34894/QYC3WM) |
| Organisations | Entities | GLOBALISE - Organisations in the Dutch East India Company Archive | 270 organisational units | Version 1, November 2026 | [DataverseNL](https://doi.org/10.34894/2VNEUG) |
| Ethnicities, religious groups and castes | Concepts | GLOBALISE – Ethnicities, Religious Groups and Castes in the Archives of the Dutch East India Company (1602-1799) | 598 concepts | *To be added* | [DataverseNL](https://doi.org/10.34894/RI0KGV) |
| Commodities | Concepts | GLOBALISE Thesaurus – Commodities | 4,099 concepts | *To be added* | [DataverseNL](https://doi.org/10.34894/5PZPPK) |
| Weights, measures and currencies | Concepts and conversions | GLOBALISE - Weights, Measures and Currencies in the 17th and 18th-century Indian Ocean World | 2,069 unit conversions, 444 currency observations | Version 3, December 2026 | [DataverseNL](https://doi.org/10.34894/GDEPNF) |
| Thesaurus (all vocabularies) | Concepts | GLOBALISE - Thesaurus | 9,336 concepts | Version 1, December 2026 | [DataverseNL](https://doi.org/10.34894/55LFNA) |

<!-- TODO: fill in the versions and dates of the ethnicities and commodities datasets. Check whether these two are still published separately, or only as part of the thesaurus. Reconcile the number of ships: the dataset row says 24,525, the ship index of the portal has 23,395 records (2026-12-17). -->

<!-- The datasets are converted into RDF knowledge graphs and JSON-LD with the reference-data-pipeline (https://github.com/globalise-huygens/reference-data-pipeline), which has pipelines for places, persons, organisations, polities, ships, measurements and the thesaurus. -->

## The datasets they are based on

The final reference data is built from datasets that the Globalise project and its collaborators published while the project was under way. Each of these is available on [DataverseNL](https://dataverse.nl/dataverse/globalise) with detailed documentation: a description of the sources and methods, and a *data envelope* that sets out the dataset's scope, known biases and sensitive content. For details, consult the documentation of the individual datasets that can be accessed following the links to the datasets in the table above.

### What all reference datasets have in common

The documentation of the datasets points to a number of limitations that apply to almost all of them:

* **They reflect the VOC's view.** Most of the information comes from the VOC archives, from published selections of those archives such as the *Generale Missiven*, and from other sources concerned with the VOC. People, places and groups therefore appear mainly as far as they mattered to the Company, and descriptions (of place types, occupations, ethnic or religious groups) often reflect how Company personnel saw them, not how people saw themselves.
* **They are not complete.** None of the datasets lists all people, places, polities or commodities mentioned in the archive, let alone all those that existed in the regions where the VOC was active.
* **They rely on European-language sources.** Almost all sources used are in Dutch or English, and the creators preferred sources that were easily accessible.
* **Their definitions are not all-encompassing.** Where concepts have definitions, they are derived from the contexts of the source material they featured in. Concepts therefore can be understood in more varied and expansive ways than their definitions propose.
* **They contain sensitive and offensive content.** Names, place names and categories can be contested, and some labels and descriptions taken from the sources are offensive.

### Entities

#### Places

The dataset features places that have a high likelihood of being mentioned in the VOC archives. It gives the names by which places were and are known, the place coordinates, and type (such as a town, fort, river or island), taken from the place types in the thesaurus. The dataset features over 7000 unique places with around 14,800 spellings and variants.

**Based on:** the place names in the indexes of the published *Generale Missiven*, supplemented with information from the VOC archives, the online gazetteers GeoNames and the Atlas of Mutual Heritage, the multi-volume *Grote Atlas van de Verenigde Oost-Indische Compagnie*, other datasets such as the Exploring Slave Trade in Asia database and the Necessary Reunions gazetteer, early modern maps, secondary literature and place information generated from the project’s other datasets.

**What to expect:** Over 85% of the places in the dataset are in Asia, but the dataset also features places in Africa, Europe, Oceania and South America. Places that had little contact with the Company, or were of little interest to it, are likely to be missing. Place types often reflect a place's function for the VOC: a *residentie*, for instance, is a place where the Company had a trading office. 6,488 places in the dataset carry place type information. Some coordinates were filled in semi-automatically and have not all been checked by hand. Additionally, the coordinates present in sources like the Grote Atlas were converted to adhere to the present day conventions of recording coordinates.

On the portal, places are related to each other. A place can be **part of** another (a fort of a town, a town of a kingdom, a kingdom of a present-day region), and one name can have several records that **overlap**, one for each sense: Kozhikode, for example, has records for the city, the kingdom and the Company settlement. Only part of the places have such relationships, and the hierarchy mixes historical units, such as kingdoms and Company territories, with present-day administrative regions. These relationships are what the filter *Region* on the Places tab and a search for the places within a region use.

The portal has 7,365 place records: the places of the dataset and 157 present-day administrative regions, such as Kerala or Maluku, that group them. 6,902 records have coordinates, as a single point. Only 1,873 records are linked to mentions in the text. Text mentions are almost always linked to the main record of a place, not to its other senses, and never to the administrative regions.

* GLOBALISE – Places in the Dutch East India Company Archives (1602-1799). <https://doi.org/10.34894/UFFFNO> (the final version of the dataset)
* GLOBALISE Geographical Indices of the RGP General Missives. <https://doi.org/10.34894/PAHO7Q> (converts the indices of the General Missives into structured form which formed the basis of the creation of the Globalise Places Dataset)
* Necessary Reunions: Gazetteer of Place Names in Kerala (India) from Dutch Maps and Textual Archives of the Seventeenth and Eighteenth Centuries. <https://doi.org/10.34894/FN1DBL> (a source dataset for the Globalise places dataset)

#### Polities and rulers

The dataset records information about states and other political entities that chiefly existed between 1600 and 1815, with data about their rulerships and rulers, and the dates and locations associated with them. Polities in this dataset range from the well known ones like the Qing, Ottoman and Mughal empires to a profusion of lesser known polities from the Indonesian archipelago. This dataset will help to highlight and even redress the conspicuous gaps that exist in our historical awareness of the political landscape, principally of early modern Asia.

The dataset carries information about 277 polities (of which 259 are Asian, 10 European, 7 European companies and 1 African), 429 rulerships, and 3,121 rulers. Additionally, maritime Asia is better represented in the dataset as compared to mainland Asia, partly reflecting the VOC’s interaction with Asia in the period, and partly because of the nature of sources used to create the dataset.

On the portal, each polity has its type, its dynasties and its reigns. The rulers are also person records (see [Persons](#persons)), so a ruler can be found on the Persons tab and in the search. Concepts such as *elected monarchy* are in the thesaurus (*Polity related concepts*).

**Based on:** existing datasets and secondary literature, not on original research. The principal basis is Hans Hägerdal's *Kerajaan2 Indonesia*, a set of genealogies of more than 200 former princely states in present-day Indonesia, which Hägerdal compiled from archival research and literature since the 1990s.

**What to expect:** some polities are well documented, but for most of them even the specialist literature gives no complete list of rulers or precise dates. The dates when polities, rulerships and rulers began and ended can be uncertain or contested, and are often given as ranges. As can be expected, users can harvest significantly more information about early modern polities in the region than the dataset presently contains.

* GLOBALISE – Early Modern Polities in the Dutch East India Company Archives (1600-1815). <https://doi.org/10.34894/SIAUPO> (the final version of the dataset)
* Kerajaan2 Indonesia (Hans Hägerdal). <https://doi.org/10.34894/CBO80N> (the principal source for the GLOBALISE polities dataset).

#### Persons

The project aimed to describe the people who appear in the VOC archive, so that researchers can identify them, link them to other datasets and place them in context. Where relevant, the data also includes people who were not Company employees but lived under its control or dealt with it, such as rulers, enslaved people, free burghers, ship captains and traders. In practice, it is built from a number of separate sources, each of which covers a specific group of people:

| Dataset | Who is included | Main limitations |
| --- | --- | --- |
| [VOC Opvarenden (Enriched Workforce)](https://doi.org/10.5281/zenodo.10599527) | Company employees on muster records, 1633–1794, including soldiers and sailors | Only people who were employed by the Company; records lack names or dates in some cases; some observations lack a source link |
| [Namebooks of the Dutch East India Company (1730-1794)](https://doi.org/10.34894/MD59SC) | Higher-ranking VOC employees, from six printed lists of personnel (1730, 1738, 1751, 1760, 1779, 1794) | Only higher ranks, so no soldiers, sailors or other lower-ranking staff, who were more often non-European; only men; no employees in Batavia; the printed lists contain errors |
| [Non-Western people described in the General Missive footnotes](https://doi.org/10.34894/CGQ4J1) | Non-European individuals described in the editorial footnotes of the published *Generale Missiven* | Mainly rulers and officeholders; depends on the editors' choices of whom to annotate |
| [Japanese Individuals relevant to the Dutch East India Company Archives](https://doi.org/10.34894/PPUJZB) | Japanese people of the Tokugawa period, from interpreters at Deshima to shoguns | Biographies are fragmentary |
| [Overview of People in the TEPC Inventories (1673-1844)](https://doi.org/10.34894/K5BYMN) | Deceased people, their partners and the people they enslaved, in estate inventories of the Orphan Chamber at the Cape of Good Hope | Enslaved people are often grouped together and unnamed; other people in the inventories are not included; some volumes are missing |
| [Ministers in Ambon, Ternate & Banda, 1605-1791](https://doi.org/10.34894/TKHSH2) | Ministers (*predikanten*) employed by the VOC in the Moluccas, from biographies in a published source edition | Structured with the help of an AI tool, then checked by hand |
| [VOC Census Records of Cochin (1700-1775)](https://doi.org/10.34894/O12KME) | Heads of household in ten census years | Only heads of household; a selection of the census records |
| [VOC Census Records of Banda (1683-1742)](https://doi.org/10.34894/NQILHT) | People in four census years | A selection of the census records; transcription errors may remain |
| [Early Modern Polities (1600–1815)](https://doi.org/10.34894/SIAUPO) | Rulers of Asian, African and European polities in the VOC archives | Rulers only; regnal and posthumous names are not always marked as such |
| [European Trading Company Personnel](https://doi.org/10.34894/RRFRDB) | Individuals added from literature and primary sources to fill gaps |  |
| [Mozambique Slave Traders (1750–1897)](https://doi.org/10.34894/P1RERM) | People active in the slave trade at the Mozambique ports | Based on one compiled list (Capela), partially covers the 19th century |
| [Vrijburgers Kaap de Goede Hoop 1716](https://doi.org/10.34894/KGV6MB) | Civil and military VOC servants and their spouses at the Cape | One year; spouse relations and deaths are interpretations |
| [Monsoon Traders](https://doi.org/10.34894/SAENX2) | Captains and owners of non-European ships calling at Makassar | Only captains and owners; selection of years. |

Occupations, ranks, statuses and forms of address of persons are concepts in the thesaurus, and so are the ethnic, religious and caste categories (*identity*) and the family and other relationships (*relation*) recorded for some persons.

**What to expect:** The dataset contains 729,246 reconstructed persons, each represented by a unique URI that stands for the hypothesis that a set of observations refers to the same individual. 98.9% of persons come from a single source; 1.1% combine observations from two or more datasets. The level of detail varies a great deal: some persons have only a name and a date, while others have occupations, statuses, relations, births, deaths and links to external databases. Dates are exact where the source gives them, and otherwise given as earliest and latest possible dates. Links between datasets are hypotheses, so two observations under one URI may be different people, and one person may appear under several URIs. The data is uneven. Some groups, such as higher-ranking VOC officials and employees in the muster rolls, are covered systematically, while others appear only where a specific source happened to record them. In the sources used, enslaved people, women and people of lower status are often absent or recorded without a name.

#### Ships

**Based on:** the shipping dataset is built on a combination of existing datasets on ships and shipping related to the VOC.

| Dataset | What is included | Main limitations |
| --- | --- | --- |
| [Dutch-Asiatic Shipping (DAS) – Enriched Dataset](https://doi.org/10.34894/RJ7UEA) | A dataset of return voyages (voyages between Europe and Asia) of the VOC and its predecessors. Additional information about the ships was extracted from the remarks in the original data. | Only records ships involved in intercontinental voyages. |
| [Monsoon Traders](https://doi.org/10.34894/SAENX2) | Private shipping calling at Makassar in the eighteenth century. | Ships have only been partially resolved using ship type and the names of shipmasters and owners. |
| [Bookkeeper General Batavia (BGB)](https://bgb.huygens.knaw.nl/) |  | A strong bias towards shipping that comes through Batavia. Documentation is at the transportation level, ships have only been resolved where they link to DAS. |
| [Dutch Ships in Asian Waters in the 17th Century](https://doi.org/10.34894/5HGTCD) | Records ‘Dutch’ ships and voyages within the Indian Ocean as well as intercontinental voyages. |  |
| [General Seamuster Rolls VOC, 1691-1791](http://dutchshipsandsailors.nl/wp-content/uploads/2013/12/Database-Zeemonsterrollen-Schepenlijst-publieke-versie-1.0-Van-Rossum-2014.xlsx) | Records of musterings of VOC ships in Asia in the eighteenth century. | Ships have only been resolved where they link to DAS. |

**What to expect:** The dataset covers 24,525 partially resolved ships, representing 52,782 (sub-)voyages. It additionally covers name variations, limited information on ownership, and information regarding the building and destruction of the ships. The data is not fully resolved, as a result many ships will appear in the data in duplicate. Uncertain dates and gaps in the original databases are inherited. Kinds of ships are concepts in the thesaurus (*Ship types*).

The data has a strong bias towards ships of the VOC or ships sailing in their service, whereas the archive contains a much more diverse (though still biased) range of ships, including ships by other European trading companies, ships related to local polities and private ships belonging to merchants residing in the Indian Ocean world. Even within VOC shipping, intercontinental shipping and shipping around Batavia are likely overrepresented in this dataset.

#### Organisations

The project aimed to describe organisations and organisational units that structured the VOC archive. Where relevant to the Person reconstructions, the data also includes other organisations that appear in its archives. They include VOC settlements, administrative areas and governing bodies, as well as organisations such as the English East India Company in Bengal and the States-General.

**Based on:** the organisation of records in the VOC archives, the [GLOBALISE Namebooks dataset](https://doi.org/10.34894/MD59SC), the [GLOBALISE places dataset](https://doi.org/10.34894/UFFFNO), the [Atlas of Mutual Heritage](https://www.atlasofmutualheritage.nl/), and historical studies of the VOC and its administrative institutions. The latter includes *De Archieven van de Verenigde Oostindische Compagnie, 1602–1795* (Meilink-Roelofsz et al., 1992) and Niemeijer's introduction to *The Central Administration of the VOC Government and the Local Institutions of Batavia (1619–1811)*. Classifications, locations and relationships are documented using historical and archival sources.

**What to expect:** the dataset contains 270 organisational units. The level of detail varies: some units refer to individual settlements, while others cover broader geographical areas. The dataset includes names and some name variants, classifications, locations, relationships between organisations and references to external databases. Some information, particularly for organisations outside the VOC, is less comprehensive. For more name variants, it is recommended to make use of the connections to the GLOBALISE places dataset, WikiData and the Atlas of Mutual heritage. All these sources contain additional labels and information for the organisations.

* Pepping, Kay; Joseph, Lija; Kuruppath, Manjusha; Nijman, Brecht (2026). *GLOBALISE - Organisations in the Dutch East India Company Archive*. <https://doi.org/10.34894/2VNEUG>

### Concepts

#### Ethnicities, religious groups and castes

These concepts define and contextualise the ethnic, religious and caste categories that appear in the VOC archives. In the thesaurus they form the vocabulary *Ethnic, religious and caste categories* which comprises 599 concepts. Of these, 255 are classified as ethnicities, 122 as castes, and 110 as religious groups. The vocabulary also comprises 137 demonyms (social groups whose names bear relation to places), and 25 concepts related to social strata (indicative of levels in a social hierarchy).

**Based on:** labels from the VOC archives, from other datasets based on these archives from indexes of source publications, and glossaries of secondary works; definitions are mostly drawn from the glossaries of secondary works on the Indian Ocean world in the seventeenth and eighteenth centuries.

**What to expect:** most categories were assigned to people by the VOC, and rarely correspond to how people identified themselves. Many are linked to histories of colonial violence, enslavement and racism, and some are derogatory. The dataset is meant to help users understand these categories in the archive; the project advises against using it for other purposes. See also [Colonial context](/pages/research-responsibly/ethics/colonial-context.md#people-and-groups).

* GLOBALISE – Ethnicities, Religious Groups and Castes in the Archives of the Dutch East India Company (1602-1799). <https://doi.org/10.34894/RI0KGV>

#### Commodities

The commodities thesaurus defines goods traded by the VOC, and goods whose information was drawn from scholarly literature relevant to the period. It arranges them in a hierarchy of broader and narrower categories, based on the Standard International Trade Classification (SITC). The thesaurus features 4,100 concepts of which over 50% are classified and defined.

**Based on:** physical items in the shipping lists of the Bookkeeper-General in Batavia and the Monsoon Traders database, with definitions from secondary literature and broader categories from existing classifications. In addition, commodities listed in the glossaries of secondary sources relating to the histories of the early modern Indian Ocean World and their definitions also feature in the dataset.

**What to expect:** the thesaurus is mainly based on the VOC’s eighteenth-century shipping lists, so goods that were rarely shipped, were mainly traded in the seventeenth century, or fell outside the purview of the VOC are missing. Some definitions in the sources use outdated or offensive language; where possible, these were not adopted or were edited. Because the VOC also recorded people on its lists of goods, in some cases with a monetary value, the vocabulary has a separate category for them.

* GLOBALISE Thesaurus – Commodities. <https://doi.org/10.34894/5PZPPK>

#### Weights, measures and currencies

Weights, measures and currencies are described within the thesaurus as concepts as well as in an accompanying dataset of conversions and occurrences documented by the VOC. This was done in order to better represent the variety and variability of these concepts across space and time. It is recommended to not rely solely on the definitions within the thesaurus for calculating conversions.

The dataset contains 2,069 unit conversions (the size or value of measurement units according to the VOC), and 444 currency observations (what currencies were used where according to the VOC). On the portal, each conversion is a record of its own, with a card and a tab in the search (*Conversions*): from what amount of one unit to what amount of another, when and where.

<!-- TODO: the conversion index has 2,068 records (2026-12-17). Check whether the 444 currency observations are on the portal. -->

In the thesaurus they form the vocabulary *Units of measure* (631 concepts, 545 of which originated from the reference data. The others were included from secondary literature).

**Based on:** the *Uytrekening van de Goude en Silvere Munts Waardye*, documentation on currencies, weights and measures by the VOC, first published in 1689, as well as the *Memoriën van Munten, Maaten, en Gewigten*, an eighteenth-century VOC compilation (1764–1771) on the units in use in Batavia and other settlements, supplemented with the VOC Glossarium and other secondary literature.

**What to expect:** units as the VOC defined and understood them, in the eighteenth century, for the places covered by the source. The names are Dutch renderings of local terms, and for many lesser-known units the local name remains unknown. The list is not exhaustive, and the conversions in the source may contain errors. The VOC was likely to define units only within the narrow domain that was relevant for its own operations.

* GLOBALISE - Weights , Measures and Currencies in the 17th and 18th-century Indian Ocean World. <https://doi.org/10.34894/GDEPNF>

### Documents

Document descriptions and document types (see [How the data was produced](/pages/research-responsibly/data/production.md#3-identifying-documents)) are based on the following datasets. Individual documents are described in the indexes; document types are concepts in the thesaurus (*GLOBALISE document types* and *TANAP document classification*).

* GLOBALISE – Digitized Indexes of the Dutch East India Company OBP (1602-1799): document-level index entries from the [TANAP index](https://docs.globalise.huygens.knaw.nl/tanap/tanap-index-establishment-reconstructions/) and from typescript indexes in the Nationaal Archief (Dutch National Archives). The indexes do not cover all inventory numbers. <https://doi.org/10.34894/OP20NM>
* SKOS Thesauri for VOC Archival Document Classification: the TANAP document classification and a simplified GLOBALISE classification. <https://doi.org/10.34894/B2WBZZ>
* Overzicht van Generale Missiven in het archief van de VOC, 1.04.02: the *Generale Missiven* identified in the archive, 1618–1793. <https://doi.org/10.34894/SRDMFU>
* GLOBALISE – VOC Document Segmentation Dataset: manually segmented inventories, for training and evaluating document segmentation. <https://doi.org/10.34894/XAJ12C>
* Early Modern Dutch Colonial Court Records (Resilient Diversity project): court cases of the Councils of Justice of Batavia and the Cape of Good Hope, used as documents, with their titles, in volumes without an index. <https://doi.org/10.34894/S1BIHJ>

## How reference data appears on the portal

Reference data is already used to describe the archive itself. The description of each inventory, for instance, links the settlements it concerns to records in the places dataset: inventory 1056 is linked to Bantam, Siam, Timor, Japan, Ambon and other places.

On the portal, reference data appears in six places:

* **The catalogue.** [Catalogue](https://globalise.nl/catalog), in the menu at the top, has a tile for each type of record: persons, places, organisations, polities and rulers, ships, conversions and the thesaurus. A tile lists all the records of that type, which the filters narrow down. See [Browsing](/pages/learn-get-started/searching-browsing/browsing.md#the-catalogue).
* **The thesaurus.** [Thesaurus](https://globalise.nl/thesaurus), in the menu at the top, lists the 17 concept schemes, each with its definition. A scheme opens as a tree, from its broadest concepts down to the most specific ones. See [Browsing](/pages/learn-get-started/searching-browsing/browsing.md#the-thesaurus).
* **Cards.** Every person, place, ship, organisation, polity and conversion has a card with its names, details and sources, and every concept has a card with its labels, definitions and its place in the thesaurus. The card of a record lists the passages in the transcriptions that are linked to it. See [Browsing](/pages/learn-get-started/searching-browsing/browsing.md#records-people-places-ships-and-more).
* **The search.** One search looks in the documents and in the reference data at once. The tabs *Persons*, *Places*, *Ships*, *Organisations*, *Polities & rulers*, *Conversions* and *Concepts* list the records it finds. While you type, the search bar suggests records and concepts, and a record you pick finds the mentions linked to it, in any spelling. See [Searching](/pages/learn-get-started/searching-browsing/searching.md) and [Understanding results](/pages/learn-get-started/searching-browsing/results.md).
* **Filters.** Most filters take their values from the reference data: places, place types, occupations, statuses, ship types, document types and the schemes of the thesaurus. Places include the places within them, and concepts the concepts below them. See [Filters & facets](/pages/learn-get-started/searching-browsing/facets.md).
* **The viewer.** Words in the transcription that are linked to a record or concept are coloured. Point at one for a short card, with a link to the full card. See [Browsing](/pages/learn-get-started/searching-browsing/browsing.md#from-the-text-to-the-records).

## Entity linking

The named entity recognition model labels words in the text as, for example, a person's name or a location, but it does not know *which* person or place is meant. Entity linking is the step that connects such a mention to a record in the reference data: deciding, for example, that *Bantam* in a letter from 1614 refers to the polity or port of Banten on Java. Mentions of concepts are linked in the same way: a word such as *peper* or *opperkoopman* in the text is linked to the corresponding concept in the thesaurus.

This is difficult. Names are spelled in many different ways, transcriptions contain errors, the same name can refer to different people or places, and many entities that appear in the archive are not in the reference data at all.

<!-- Source for the figures in this section: entity statistics report on inventory_data.parquet and links_data.parquet (entity_statistics.md, dated 2026-11-29). -->

### Method

The Globalise project linked mentions in two complementary ways.

**Links made by historians.** The same word is often written in many ways in the archive, and many words occur thousands of times. Instead of linking every mention separately, the project grouped mentions by their spelling, gathered spelling variants into clusters, and had historians decide which record or concept each spelling or cluster refers to. Tools such as [OpenRefine](https://openrefine.org/) and [Lenticular Lens](https://lenticularlens.org/) were used for this. A decision made this way applies to every mention with that spelling. This method was used above all for concepts, such as occupations and titles, commodities, ship types and types of documents, and for organisations.

**Automatic linking.** An automatic entity linking pipeline developed in the project was then run on all mentions. It linked mentions that the historians had not covered, most of the links to places among them. Where it produced the same link as the historians, this was recorded (see [Evaluation](#evaluation)). Where the pipeline found more than one possible record and could not choose between them, it recorded the candidates but made no link.

<!-- TODO: confirm the description of the links made by historians (are links made per exact spelling, per cluster, and is context ever taken into account?), and describe how the nlp-entity-linking pipeline selects and ranks candidates. Relevant private repositories: nlp-entity-linking, entity-linking-reference-data. -->

Links to persons and ships were checked against dates: a link was kept only if the date of the document fits the period in which the person or ship is known from the reference data.

<!-- TODO: what happened to links to person and ship records without dates (or with only an earliest or latest date)? Were they kept or dropped? State this here, since it affects which people end up linked. -->

Almost all links (98%) state that the mention and the record or concept refer to the same thing. The others, all to concepts in the thesaurus, state that the closest concept is broader, narrower or only related, for example when a word names a kind of textile that is not in the thesaurus, but a more general category is.

Dates are handled separately. A language model fine-tuned by the project interpreted the date expressions recognised in the text. Dates are not linked to reference data.

<!-- TODO: describe what the date model produces (e.g. a normalised calendar date) and how it was trained. The linking_method is recorded as "gemma-4-12b-it-trained". -->

### Coverage

Not every mention could be linked. Leaving dates aside, about six in ten mentions recognised in the text are linked to a record in the reference data or a concept in the thesaurus. The share differs strongly per category:

| Category                                     | Mentions   | Linked |
| -------------------------------------------- | ---------: | -----: |
| Ship type                                    | 5,604,308  | 93%    |
| Profession, title                            | 21,005,385 | 83%    |
| Ethno-religious designation                  | 910,584    | 77%    |
| Document                                     | 8,436,572  | 77%    |
| Name of organisation                         | 6,648,039  | 73%    |
| Name of location                             | 15,186,485 | 69%    |
| (Civic) status                               | 1,218,632  | 68%    |
| Other person attributes                      | 9,261,150  | 65%    |
| Name of commodity                            | 17,141,484 | 64%    |
| Name of person                               | 16,437,105 | 14%    |
| Ship name                                    | 3,769,327  | 11%    |
| Commodity qualifier                          | 3,144,181  | 3%     |

<!-- TODO: adjectives derived from location names (LOC_ADJ) are left out of this table. The statistics report counts each of these 5,455,158 annotations twice (once as Place, once as PersistentItem), with inconsistent coverage figures (79.81% per class; 8.54% for PersistentItem). Clarify and add a row; the double count also inflates the totals in the statistics report (see the TODO on the technical documentation page), so exact overall totals are left out here until it is resolved. Quantities (CMTY_QUANT) do not appear in the statistics at all: check whether they are not linked, or missing from the export. -->

Words for concepts are linked well: the thesaurus was built with the archive in mind, and a limited number of terms account for most mentions. Names of persons and ships are linked much less often. The reference data covers only part of the people and ships that appear in the archive, and people and ships are harder to tell apart. Links point to 135,501 of the 729,246 person records (about one in five) and to 1,493 ship records. Many people who appear in the VOC records have no record at all. Some 12.5 million mentions, about half of them names of persons, had several possible records that the automatic pipeline could not choose between, and were left unlinked.

Measured by documents, 97.1% of documents have a mention linked to a place record, 75.1% to a person, 44.7% to an organisation, 24.7% to a ship and only 0.7% to a polity. Polities are usually tagged in the text as places or organisations, and are best searched by name.

A mention without a link therefore does not mean that nothing is known about that person, place or thing. It means that the project could not connect it to its reference data.

### Evaluation

Coverage says how many mentions are linked, not whether the links are correct. A quantitative evaluation of the accuracy of the links is not yet available.

<!-- TODO: add plain-language evaluation metrics for entity linking (e.g. precision per entity type on a hand-checked sample), and explain how users can see how a link was made in the portal. -->

There is one indication of consistency. About three quarters of the links made by historians (37.1 million of 49.1 million) were also produced by the automatic pipeline. Because the pipeline was trained on part of these links, this agreement mainly shows consistency, not correctness.

The most common sources of errors are:

* **Errors in the transcription and recognition.** A misread name can be linked to the wrong record or not at all, and a word the NER model labelled wrongly can be linked to a record of the wrong kind.
* **Same name, different referent.** A spelling can refer to different people, places or ships, and the same word can mean different things in different contexts. Where a spelling was linked as a whole, every mention with that spelling receives the same link, even where it means something else.
* **Gaps in the reference data.** Where the right record does not exist, a mention may be linked to a similar but wrong one.

For research that depends on links, for example counting mentions of a person or place, check a sample of the mentions against the scans.
