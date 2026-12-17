---
title: "Data model & ontologies"
subtitle: ""
summary: "How Globalise data is structured: identifiers, standards, the Globalise ontology and the event ontology."
type: "page"
slug: "data-model-and-ontologies"
status: "published"

authors: []
datePublished: "2026-12-10"
dateUpdated: "2026-11-16"

featured: false

hero:
  src: ""
  alt: ""
  caption: ""
  credit: ""
  source: ""
  licence: ""

related: ["globalise-data", "ontology", "event-ontology", "accessing-the-data", "technical-documentation", "reference-data"]
---

# Data model & ontologies

<!-- Sources: live data for inventory 1056 and scan NL-HaNA_1.04.02_1056_0125 (IIIF collection, manifest, annotation pages, inventory and document records), JSON-LD context https://objectstore.surf.nl/87435b768620494e8e911c83d1997f24:globalise-data/contexts/globalise.json, all retrieved 2026-10-01; README of https://github.com/globalise-huygens/ontology (private repository); event ontology wiki https://github.com/globalise-huygens/nlp-event-detection/wiki (version 3, last updated 12 August 2026). -->

This page is for readers who want to know how Globalise data is structured, for instance to reuse it in their own research or software. It describes the identifiers, the international standards the data follows, and the two ontologies that give the data its meaning: the Globalise ontology and the event ontology.

An **ontology** is a formal description of the kinds of things a dataset talks about (such as people, places, documents and events) and the relationships between them. Using an ontology makes it possible to combine and query information consistently, and to connect it with data from other projects.

## Identifiers

Every inventory, document, page and annotation page in Globalise has a persistent identifier, based on the Handle system (prefix `20.500.14722`). These identifiers resolve to the data via `https://id.globalise.nl/`. For example:

| Resource | Identifier |
| --- | --- |
| The collection | [`hdl:20.500.14722/inventory:collection`](https://id.globalise.nl/hdl:20.500.14722/inventory:collection) |
| An inventory (IIIF manifest) | [`hdl:20.500.14722/inventory:1056.manifest`](https://id.globalise.nl/hdl:20.500.14722/inventory:1056.manifest) |
| An inventory (description) | [`hdl:20.500.14722/inventory:1056`](https://id.globalise.nl/hdl:20.500.14722/inventory:1056) |
| A document (description) | [`hdl:20.500.14722/document:NL-HaNA_1.04.02_1056_0011-0013`](https://id.globalise.nl/hdl:20.500.14722/document:NL-HaNA_1.04.02_1056_0011-0013) |
| A page (IIIF canvas) | `hdl:20.500.14722/canvas:NL-HaNA_1.04.02_1056_0125` |
| Transcription of a page | [`hdl:20.500.14722/annotations:transcriptions:NL-HaNA_1.04.02_1056_0125`](https://id.globalise.nl/hdl:20.500.14722/annotations:transcriptions:NL-HaNA_1.04.02_1056_0125) |
| Entities on a page | [`hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125`](https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125) |
| Events on a page | [`hdl:20.500.14722/annotations:events:NL-HaNA_1.04.02_1056_0125`](https://id.globalise.nl/hdl:20.500.14722/annotations:events:NL-HaNA_1.04.02_1056_0125) |

Pages are identified by the file name of the scan made by the Nationaal Archief (Dutch National Archives): `NL-HaNA_1.04.02_1056_0125` is scan 0125 of inventory number 1056 in archive 1.04.02 of the Nationaal Archief (NL-HaNA). Documents are identified by their first and last scan.

To retrieve the machine-readable JSON-LD representation of a resource, either append `.json` to its URL or send an `Accept` header (such as `Accept: application/ld+json` or `Accept: application/json`):

```bash
curl -L https://id.globalise.nl/hdl:20.500.14722/person:Person_1.json
curl -L -H "Accept: application/ld+json" https://id.globalise.nl/hdl:20.500.14722/person:Person_1
```

<!-- TODO: confirm that the hdl: identifiers are registered as persistent Handles (and how they resolve via hdl.handle.net), and how long they are guaranteed to remain resolvable (handover to Huygens Data & Collections). -->

## Standards

Globalise data follows established international standards, so that it can be used with existing tools.

* **IIIF** (International Image Interoperability Framework). The collection, the inventories and the documents are published as [IIIF Presentation](https://iiif.io/api/presentation/3.0/) resources. The collection lists all inventories. Each inventory is a *manifest*, in which every scan is a *canvas*, and the documents within an inventory are *ranges* that group canvases into a table of contents. The images themselves are served by the Nationaal Archief through the [IIIF Image API](https://iiif.io/api/image/).
* **Web Annotation.** Transcriptions, entities and events are published as [W3C Web Annotations](https://www.w3.org/TR/annotation-model/), grouped in one annotation page per scan and per type. Annotations on the transcription point to areas of the image (as polygons). Entity and event annotations point to words in the normalised page text, and also to the corresponding words in the diplomatic transcription and to the area of the image where they appear.
* **Linked Art and CIDOC CRM.** The entire Globalise data model is based on the [CIDOC Conceptual Reference Model](https://www.cidoc-crm.org/) (CIDOC CRM), an ontology widely used for cultural heritage, implemented in the form of [Linked Art](https://linked.art/), a JSON-LD profile of CIDOC CRM. Descriptions of inventories, documents, entities and events follow this Linked Art / CIDOC CRM foundation, while some general terms, such as types of identifiers and units, come from the Getty [Art & Architecture Thesaurus](https://www.getty.edu/research/tools/vocabularies/aat/).

## The Globalise ontology (GLOBo)

Because the entire data model is grounded in [CIDOC CRM](https://www.cidoc-crm.org/) (via [Linked Art](https://linked.art/)), most of the semantic modelling is drawn from CIDOC CRM itself and two specialised extensions developed by [Takin.solutions](https://www.takinsolutions.com/) (in collaboration with the Swiss Art Research Infrastructure, SARI):

* **[AAAo](https://ontology.swissartresearch.net/aaao/) (Art and Architectural Argumentation Ontology)** — a CIDOC CRM extension designed to record and trace historical developments, speech acts, declarative acquisitions, and context-bound social or institutional facts derived from primary and secondary sources.
* **[PWRo](https://ontology.swissartresearch.net/pwro/) (Power, War, Religion and Relations Ontology)** — a domain-specific CIDOC CRM extension for modelling complex historical, social and political relationships, such as sovereignty.

Where these ontologies do not cover concepts specific to the archives of the Dutch East India Company (VOC), the Globalise ontology, **GLOBo**, extends [CIDOC CRM](https://www.cidoc-crm.org), [AAAo](https://ontology.swissartresearch.net/aaao/) and [PWRo](https://ontology.swissartresearch.net/pwro/) with additional classes and properties—for example, for commodities, financial exchanges, payments and purchases, units and values of exchange, internal states and changes, attestations and successor statuses.

GLOBo was developed by the Globalise project together with [Takin.solutions](https://www.takinsolutions.com/), using the OntoME tool. Its namespace is `https://w3id.org/globalise/ontology/` (prefix `globo`). Version 1.1 is the current release. The definitions of all classes and properties are on the [Globalise ontology](/pages/research-responsibly/data/ontology.md) page, and the machine-readable files are available in [Turtle](https://id.globalise.nl/hdl:20.500.14722/ontology/globalise-ontology-v1.1.ttl) and [JSON-LD](https://id.globalise.nl/hdl:20.500.14722/ontology/globalise-ontology-v1.1.json).

### How GLOBo is used

GLOBo classes and properties are used alongside CIDOC CRM, AAAo and PWRo across the Linked Art data—including entity annotations, event annotations and reference data—so that historical information from the VOC archives (such as commodities, exchange units, financial exchanges, payments, purchases, internal states and changes, attestations and sovereign succession) can be represented and queried in a single unified graph.

## The event ontology

Events are classified according to the Globalise event ontology. It builds on the Circumstantial Event Ontology (CEO). The definitions of all event classes, grouped into the seven categories used on the portal, are on the [Event ontology](/pages/research-responsibly/data/event-ontology.md) page. The [event ontology wiki](https://github.com/globalise-huygens/nlp-event-detection/wiki) links to the guidelines for annotators.

The ontology distinguishes between:

* **static events**: situations that hold for some time, such as [*BeingAtAPlace*](/pages/research-responsibly/data/event-ontology.md#BeingAtAPlace), [*HavingInPossession*](/pages/research-responsibly/data/event-ontology.md#HavingInPossession), [*BeingInARelationship*](/pages/research-responsibly/data/event-ontology.md#BeingInARelationship), [*BeingLeader*](/pages/research-responsibly/data/event-ontology.md#BeingLeader), [*BeingEmployed*](/pages/research-responsibly/data/event-ontology.md#BeingEmployed), [*BeingInConflict*](/pages/research-responsibly/data/event-ontology.md#BeingInConflict), [*BeingDead*](/pages/research-responsibly/data/event-ontology.md#BeingDead) or [*Illness or injury*](/pages/research-responsibly/data/event-ontology.md#HavingAMedicalCondition);
* **dynamic events**: events that change such a situation. For example, [*Leaving*](/pages/research-responsibly/data/event-ontology.md#Leaving), [*Arriving*](/pages/research-responsibly/data/event-ontology.md#Arriving), [*Voyage*](/pages/research-responsibly/data/event-ontology.md#Voyage) and [*Transportation*](/pages/research-responsibly/data/event-ontology.md#Transportation), which are kinds of [*Translocation*](/pages/research-responsibly/data/event-ontology.md#Translocation) events, which changes where someone or something is; [*Buying*](/pages/research-responsibly/data/event-ontology.md#Buying), [*Selling*](/pages/research-responsibly/data/event-ontology.md#Selling) and [*Trade*](/pages/research-responsibly/data/event-ontology.md#Trade) change who possesses something.

The dynamic events are organised in a taxonomy, and relations between dynamic and static events are formally defined in the computer-readable version of the ontology and on the [ontology page](/pages/research-responsibly/data/event-ontology.md). 

For a more elaborate description of the creation of our event data, read:
* [our paper on the event ontology design](https://ceur-ws.org/Vol-3558/paper3332.pdf) for more information on the design of the event ontology;
* [our paper on the annotation process](https://aclanthology.org/2024.vardial-1.15.pdf) for more information on how we performed human annotations of events;
* [our paper on the evaluation of our base model](https://aclanthology.org/2025.findings-acl.1060.pdf), for more information on how we pre-trained the base model used for entity and event detection and a thorough comparison with other models;
* [our paper on computer annotation](https://ceur-ws.org/Vol-4340/paper21.pdf) to read about the system we used to label all event classes in the data

On the portal, every event annotation is classified with an event type from this ontology. In the data, the type currently links to its definition in the wiki.

<!-- TODO: once the w3id URIs for event classes (e.g. https://w3id.org/globalise/BeingAtAPlace) redirect to the Event ontology page, update this sentence and the event annotations to use them. -->

<!-- TODO: the event ontology is documented in a GitHub wiki, which is not versioned as a release. Consider publishing a citable, versioned version. -->

## Thesauri and vocabularies

For general classification terms (`classified_as`), Globalise reuses concepts from the Getty [Art & Architecture Thesaurus (AAT)](https://www.getty.edu/research/tools/vocabularies/aat/), a structured, controlled vocabulary maintained by the Getty Research Institute covering concepts for art, architecture, and cultural heritage—such as identifier types, document roles, and descriptive qualifiers. Examples used in Globalise records include:

* [`aat:300404012`](http://vocab.getty.edu/aat/300404012) (*unique identifier*)
* [`aat:300417204`](http://vocab.getty.edu/aat/300417204) (*original title*)
* [`aat:300435416`](http://vocab.getty.edu/aat/300435416) (*description*)

When a needed concept did not exist in the Getty AAT—or needed to be specific to the VOC archives and Globalise's annotation pipeline—we added it to our own [Globalise thesaurus](https://globalise.nl/thesaurus), a thesaurus adhering to the [SKOS](https://www.w3.org/2004/02/skos/) model. This covers controlled vocabularies for text region types, named-entity categories, document types, and reference data concepts such as commodities, units of measure, occupations and place types. Examples from the Globalise thesaurus include:

* [`thesaurus:f697aeb6-24f7-443a-992a-dd494b350f38`](https://id.globalise.nl/hdl:20.500.14722/thesaurus:f697aeb6-24f7-443a-992a-dd494b350f38) (*source date*, used on `TimeSpan`s in reference records)
* [`thesaurus:dd75b00e-81b5-4681-9e39-a93caf787b54`](https://id.globalise.nl/hdl:20.500.14722/thesaurus:dd75b00e-81b5-4681-9e39-a93caf787b54) (*Resolution*, a VOC document type)
* [`thesaurus:cmty_quant`](https://id.globalise.nl/hdl:20.500.14722/thesaurus:cmty_quant) (*Quantity*, a named-entity category)

For an overview of its vocabularies, see [The Globalise thesaurus](/pages/research-responsibly/data/reference-data.md#the-globalise-thesaurus) on the Reference data page.

## Provenance

Each annotation page records how it was created: the type of process (for example, the creation of Web Annotations from the output of the Globalise HTR or NER model), the date and time, and a link to the version of the software used. Inventory and document descriptions include references to their sources, such as links to the Nationaal Archief's inventory and identifiers in the TANAP index.

## Examples

The examples below are taken from the [Globalise Dataset Catalog](https://objectstore.surf.nl/87435b768620494e8e911c83d1997f24:globalise-data/objects/catalog.json) and the resources it links to.

### Dataset catalog

The catalog (`catalog.json`) is a Hydra `Collection` that serves as the entry point to all entity, thesaurus, inventory, document and IIIF collections:

```json
{
  "@context": "http://www.w3.org/ns/hydra/context.jsonld",
  "@id": "https://id.globalise.nl/hdl:20.500.14722/catalog.json",
  "@type": "Collection",
  "title": "Globalise Dataset Catalog",
  "member": [
    {
      "@id": "https://id.globalise.nl/hdl:20.500.14722/person:index/page-1.json",
      "title": "Person Collection"
    },
    {
      "@id": "https://id.globalise.nl/hdl:20.500.14722/occurrence:index/page-1.json",
      "title": "Occurrence Collection"
    },
    {
      "@id": "https://id.globalise.nl/hdl:20.500.14722/inventory:collection",
      "title": "Inventory IIIF Collection"
    }
  ]
}
```

### IIIF resources (collection, manifest and canvas)

The `Inventory IIIF Collection` (`inventory:collection`) groups all inventory manifests using both the Linked Art and IIIF Presentation 3.0 contexts. Each inventory manifest contains `Canvas` items with a `painting` annotation pointing to the Nationaal Archief IIIF Image API, and an `annotations` array linking to the scan's text ranges, transcriptions and events:

```json
{
  "@context": [
    "https://linked.art/ns/v1/linked-art.json",
    "http://iiif.io/api/extension/navplace/context.json",
    "http://iiif.io/api/presentation/3/context.json"
  ],
  "id": "https://id.globalise.nl/hdl:20.500.14722/inventory:1056.manifest",
  "type": "Manifest",
  "label": { "en": ["Inventory 1056"] },
  "items": [
    {
      "id": "https://id.globalise.nl/hdl:20.500.14722/canvas:NL-HaNA_1.04.02_1056_0001",
      "type": "Canvas",
      "label": { "en": ["NL-HaNA_1.04.02_1056_0001"] },
      "height": 4490,
      "width": 3159,
      "items": [
        {
          "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:painting:NL-HaNA_1.04.02_1056_0001",
          "type": "AnnotationPage",
          "items": [
            {
              "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:painting:NL-HaNA_1.04.02_1056_0001#annotation",
              "type": "Annotation",
              "motivation": "painting",
              "body": {
                "id": "https://service.archief.nl/iipsrv?IIIF=/0b/1a/2b/bf/5d/b2/40/8d/87/e7/69/7a/40/23/36/f4/aa42cb59-9f83-4359-9828-3fd43a9a2031.jp2/full/max/0/default.jpg",
                "type": "Image",
                "format": "image/jpeg"
              },
              "target": "https://id.globalise.nl/hdl:20.500.14722/canvas:NL-HaNA_1.04.02_1056_0001"
            }
          ]
        }
      ],
      "annotations": [
        {
          "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:transcriptions:NL-HaNA_1.04.02_1056_0001",
          "type": "AnnotationPage",
          "label": { "en": ["Transcriptions of scan NL-HaNA_1.04.02_1056_0001"] }
        },
        {
          "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:events:NL-HaNA_1.04.02_1056_0001",
          "type": "AnnotationPage",
          "label": { "en": ["Events identified on scan NL-HaNA_1.04.02_1056_0001"] }
        }
      ]
    }
  ]
}
```

### Entity annotations and their links

Entity annotations are published per scan as W3C Web Annotation `AnnotationPage`s using the Linked Art, Globalise and Web Annotation contexts. Each annotation's `target` array links the mention simultaneously to the normalised page text (`TextQuoteSelector` and `TextPositionSelector`), the individual word transcription annotation, the diplomatic HTR text, the IIIF Image API region, and the IIIF `Canvas` (`FragmentSelector`).

Depending on the entity type, the `body` models the recognised entity using CIDOC CRM and AAAo constructs—such as a `Dimension`, a `ClassificatoryStatus`, or an `AppellativeStatus`—and records entity-linking results using `SimilarityStatus`:

#### `Dimension` (with full `target` links)

```json
{
  "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125#annotation:631",
  "type": ["Annotation", "DigitalObject"],
  "motivation": "classifying",
  "body": [
    {
      "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125#dimension:012346",
      "type": "Dimension",
      "timespan": {
        "type": "TimeSpan",
        "end_of_the_begin": "1614-12-31T23:59:59Z",
        "begin_of_the_end": "1614-01-01T00:00:00Z"
      },
      "classified_as": {
        "id": "ner:cmty_quant",
        "type": "Type",
        "_label": "Quantity"
      },
      "value": "21"
    }
  ],
  "target": [
    {
      "type": "SpecificResource",
      "source": {
        "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:transcriptions:NL-HaNA_1.04.02_1056_0125#page-normalized",
        "type": ["DigitalObject", "Annotation"]
      },
      "selector": [
        { "type": "TextQuoteSelector", "exact": "21", "prefix": "voorders ", "suffix": " solutie banck pr" },
        { "type": "TextPositionSelector", "start": 26, "end": 28 }
      ]
    },
    {
      "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:transcriptions:NL-HaNA_1.04.02_1056_0125#word_7613a455-5401-4c2b-9b12-f02fbc4d11e0",
      "type": "Annotation",
      "partOf": {
        "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:transcriptions:NL-HaNA_1.04.02_1056_0125",
        "type": "AnnotationPage"
      }
    },
    {
      "type": "SpecificResource",
      "source": {
        "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:transcriptions:NL-HaNA_1.04.02_1056_0125#page-htr",
        "type": ["DigitalObject", "Annotation"]
      },
      "selector": [
        { "type": "TextQuoteSelector", "exact": "21", "prefix": "voorders ", "suffix": " solutie banck pr" },
        { "type": "TextPositionSelector", "start": 117, "end": 119 }
      ]
    },
    {
      "type": "SpecificResource",
      "source": {
        "id": "https://id.globalise.nl/hdl:20.500.14722/canvas:NL-HaNA_1.04.02_1056_0125",
        "type": "Canvas",
        "partOf": {
          "id": "https://id.globalise.nl/hdl:20.500.14722/inventory:1056.manifest",
          "type": "Manifest"
        }
      },
      "selector": {
        "type": "FragmentSelector",
        "conformsTo": "http://www.w3.org/TR/media-frags/",
        "value": "xywh=172,3440,55,53"
      }
    }
  ]
}
```

#### `ClassificatoryStatus` with `SimilarityStatus`

```json
{
  "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125#annotation:632",
  "type": ["Annotation", "DigitalObject"],
  "motivation": "classifying",
  "body": [
    {
      "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125#classificatory_status:012348",
      "type": "ClassificatoryStatus",
      "classified_as": { "id": "ner:doc", "type": "Type", "_label": "Document" },
      "label": "solutie",
      "has_classificatory_subject": {
        "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125#humanmadeobject:012347",
        "type": "HumanMadeObject",
        "_label": "solutie"
      },
      "ascribes_classification_relation": {
        "id": "http://www.cidoc-crm.org/cidoc-crm/P2_has_type",
        "type": "Type",
        "_label": "P2 has type"
      },
      "ascribes_classification": {
        "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125#concept:012347",
        "type": "Concept",
        "_label": "solutie",
        "is_similarity_subject_of": [
          {
            "type": "SimilarityStatus",
            "_label": "Concept",
            "ascribes_similarity_target": {
              "id": "https://id.globalise.nl/hdl:20.500.14722/thesaurus:dd75b00e-81b5-4681-9e39-a93caf787b54",
              "type": "Concept",
              "_label": "Resolution"
            },
            "ascribes_similarity_relation": "la:equivalent",
            "assigned_by": {
              "type": "AttributeAssignment",
              "carried_out_by": {
                "type": "Group",
                "id": "https://id.globalise.nl/team/",
                "_label": "Globalise project team"
              },
              "referred_to_by": [
                {
                  "type": "LinguisticObject",
                  "content": "Matched using https://github.com/globalise-huygens/nlp-entity-linking (ner_tag=DOC, similarity=1.0, mgenre_label=Resolution, match=exact)"
                }
              ]
            }
          }
        ]
      }
    }
  ]
}
```

#### `AppellativeStatus` with `SimilarityStatus`

```json
{
  "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125#annotation:633",
  "type": ["Annotation", "DigitalObject"],
  "motivation": "classifying",
  "body": [
    {
      "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125#appellative_status:012349",
      "type": "AppellativeStatus",
      "classified_as": { "id": "ner:per_name", "type": "Type", "_label": "Name of Person" },
      "label": "Hendric Brauwer",
      "has_appellative_subject": {
        "id": "https://id.globalise.nl/hdl:20.500.14722/annotations:entities:NL-HaNA_1.04.02_1056_0125#person:012350",
        "type": "Person",
        "_label": "Hendric Brauwer",
        "is_similarity_subject_of": [
          {
            "type": "SimilarityStatus",
            "_label": "Person",
            "ascribes_similarity_relation": "la:equivalent",
            "assigned_by": {
              "type": "AttributeAssignment",
              "carried_out_by": {
                "type": "Group",
                "id": "https://id.globalise.nl/team/",
                "_label": "Globalise project team"
              },
              "referred_to_by": [
                {
                  "type": "LinguisticObject",
                  "content": "Matched using https://github.com/globalise-huygens/nlp-entity-linking (disambiguation=disambiguation:Hendrik_Brauwer, ner_tag=PER_NAME, similarity=0.7965646198973191, mgenre_label=Hendricus Brauwer (Person), match=fuzzy)"
                }
              ]
            }
          }
        ]
      },
      "ascribes_appellative_relation": {
        "id": "http://www.cidoc-crm.org/cidoc-crm/P1_is_identified_by",
        "type": "Type",
        "_label": "P1 is identified by"
      },
      "ascribes_appellation": {
        "type": "Name",
        "content": "Hendric Brauwer"
      }
    }
  ]
}
```

### Reference entities (Linked Art and AAAo)

Entities in the reference collections (such as `person:Person_1` from the Person Collection) are modelled in Linked Art / CIDOC CRM and use AAAo constructs such as `ClassificatoryStatus` (`is_classificatory_subject_of`) to record time-bound attributes, while `subject_of` links to an `AnnotationCollection` of corpus mentions:

```json
{
  "@context": "https://id.globalise.nl/hdl:20.500.14722/contexts/globalise.json",
  "id": "https://id.globalise.nl/hdl:20.500.14722/person:Person_1",
  "type": "Person",
  "_label": "Person Identified by Person_1",
  "subject_of": [
    {
      "id": "https://id.globalise.nl/hdl:20.500.14722/person:Person_1.annotations",
      "type": ["DigitalObject", "AnnotationCollection"],
      "_label": "Corpus mentions of Person Identified by Person_1"
    }
  ],
  "identified_by": [
    {
      "type": "Identifier",
      "content": "Person_1",
      "classified_as": [
        { "id": "http://vocab.getty.edu/aat/300404012", "type": "Type", "_label": "unique identifier" }
      ]
    }
  ],
  "is_classificatory_subject_of": [
    {
      "type": "ClassificatoryStatus",
      "identified_by": [
        { "type": "Name", "content": "Male" }
      ],
      "timespan": {
        "type": "TimeSpan",
        "identified_by": [{ "type": "Name", "content": "1730" }]
      }
    }
  ]
}
```
