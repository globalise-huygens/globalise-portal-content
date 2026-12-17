---
title: "Globalise Ontology"
subtitle: ""
summary: "Definitions of the classes and properties in the Globalise Ontology (GLOBo), extending CIDOC CRM, AAAo and PWRo for the VOC archives."
type: "page"
slug: "ontology"
status: "published"

authors: []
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

related:
  [
    "data-model-and-ontologies",
    "event-ontology",
    "globalise-data",
    "how-the-data-was-produced",
    "technical-documentation",
  ]
---

# Globalise Ontology (GLOBo)

<!-- Every class and property has an explicit anchor (<a id="..."></a>) matching its exact local name in the .ttl file so persistent w3id.org URIs can redirect to this page. -->

This page defines the classes and properties of the **Globalise Ontology (GLOBo)** (version 1.1). GLOBo extends [CIDOC CRM](https://www.cidoc-crm.org/) (`crm`), [AAAo](https://ontology.swissartresearch.net/aaao/) (`aaao`) and [PWRo](https://ontology.swissartresearch.net/pwro/) (`pwro`) to represent historical information from the VOC archives that standard ontologies cannot express on their own, such as financial exchanges, exchange values, commodities, exchange units, payments, purchases, internal states and changes, attestations and successor statuses.

The ontology namespace is `https://w3id.org/globalise/ontology/` (prefix `globo`) and was developed by [Takin.solutions](https://www.takinsolutions.com/) for the Globalise project. It defines **10 classes** (`G1`–`G10`) and **26 properties** (`GR1`–`GR13` and their inverses `GR1i`–`GR13i`).

To download the complete ontology, see the [Turtle](https://id.globalise.nl/hdl:20.500.14722/ontology/globalise-ontology-v1.1.ttl) or [JSON-LD](https://id.globalise.nl/hdl:20.500.14722/ontology/globalise-ontology-v1.1.json) version.

<a id="overview"></a>

## Overview

### Classes

| Notation | Class                                        | Subclass of                                                                                                                               |
| -------- | -------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- |
| G1       | [Financial Exchange](#G1_Financial_Exchange) | [`aaao:ZE13_Speech_Act`](https://ontology.swissartresearch.net/aaao/ZE13_Speech_Act)                                                      |
| G2       | [Exchange Value](#G2_Exchange_Value)         | [`aaao:ZE1_Institutional_Fact`](https://ontology.swissartresearch.net/aaao/ZE1_Institutional_Fact)                                        |
| G3       | [Commodity](#G3_Commodity)                   | [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type)                                                                             |
| G4       | [Exchange Unit](#G4_Exchange_Unit)           | [`crm:E58_Measurement_Unit`](http://www.cidoc-crm.org/cidoc-crm/E58_Measurement_Unit)                                                     |
| G5       | [Payment](#G5_Payment)                       | [`crm:E7_Activity`](http://www.cidoc-crm.org/cidoc-crm/E7_Activity)                                                                       |
| G6       | [Purchase](#G6_Purchase)                     | [G5 Payment](#G5_Payment), [`aaao:ZE20_Declarative_Acquisition`](https://ontology.swissartresearch.net/aaao/ZE20_Declarative_Acquisition) |
| G7       | [Internal State](#G7_Internal_State)         | [`crm:E2_Temporal_Entity`](http://www.cidoc-crm.org/cidoc-crm/E2_Temporal_Entity)                                                         |
| G8       | [Internal Change](#G8_Internal_Change)       | [`crm:E5_Event`](http://www.cidoc-crm.org/cidoc-crm/E5_Event)                                                                             |
| G9       | [Attestation](#G9_Attestation)               | [`crm:E13_Attribute_Assignment`](http://www.cidoc-crm.org/cidoc-crm/E13_Attribute_Assignment)                                             |
| G10      | [Successor Status](#G10_Successor_Status)    | [`aaao:ZE1_Institutional_Fact`](https://ontology.swissartresearch.net/aaao/ZE1_Institutional_Fact)                                        |

### Properties

| Notation | Property                                                                                   | Domain                                                                                        | Range                                                                                         |
| -------- | ------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- |
| GR1      | [has exchange value subject](#GR1_has_exchange_value_subject)                              | [G2 Exchange Value](#G2_Exchange_Value)                                                       | [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension)                       |
| GR2      | [ascribes exchange value equivalent](#GR2_ascribes_exchange_value_equivalent)              | [G2 Exchange Value](#G2_Exchange_Value)                                                       | [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension)                       |
| GR3      | [ascribes exchange value relation](#GR3_ascribes_exchange_value_relation)                  | [G2 Exchange Value](#G2_Exchange_Value)                                                       | [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type)                                 |
| GR4      | [is dimension of commodity type](#GR4_is_dimension_of_commodity_type)                      | [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension)                       | [G3 Commodity](#G3_Commodity)                                                                 |
| GR5      | [paid amount to](#GR5_paid_amount_to)                                                      | [G5 Payment](#G5_Payment)                                                                     | [`crm:E39_Actor`](http://www.cidoc-crm.org/cidoc-crm/E39_Actor)                               |
| GR6      | [paid amount](#GR6_paid_amount)                                                            | [G5 Payment](#G5_Payment)                                                                     | [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension)                       |
| GR7      | [changed internal state](#GR7_changed_internal_state)                                      | [G8 Internal Change](#G8_Internal_Change)                                                     | [G7 Internal State](#G7_Internal_State)                                                       |
| GR8      | [is internal state of](#GR8_is_internal_state_of)                                          | [G7 Internal State](#G7_Internal_State)                                                       | [`crm:E18_Physical_Thing`](http://www.cidoc-crm.org/cidoc-crm/E18_Physical_Thing)             |
| GR9      | [attested to](#GR9_attested_to)                                                            | [G9 Attestation](#G9_Attestation)                                                             | [`crm:E1_CRM_Entity`](http://www.cidoc-crm.org/cidoc-crm/E1_CRM_Entity)                       |
| GR10     | [has successor status subject](#GR10_has_successor_status_subject)                         | [G10 Successor Status](#G10_Successor_Status)                                                 | [`pwro:WE2_Sovereignty`](https://ontology.swissartresearch.net/pwro/WE2_Sovereignty)          |
| GR11     | [ascribes succeeded sovereignty](#GR11_ascribes_succeeded_sovereignty)                     | [G10 Successor Status](#G10_Successor_Status)                                                 | [`pwro:WE2_Sovereignty`](https://ontology.swissartresearch.net/pwro/WE2_Sovereignty)          |
| GR12     | [ascribes succession relation](#GR12_ascribes_successon_relation)                          | [G10 Successor Status](#G10_Successor_Status)                                                 | [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type)                                 |
| GR13     | [is witnessed by](#GR13_is_witnessed_by)                                                   | [G9 Attestation](#G9_Attestation)                                                             | [`crm:E89_Propositional_Object`](http://www.cidoc-crm.org/cidoc-crm/E89_Propositional_Object) |
| GR1i     | [is exchange value subject of](#GR1i_is_exchange_value_subject_of)                         | [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension)                       | [G2 Exchange Value](#G2_Exchange_Value)                                                       |
| GR2i     | [is exchange value equivalent ascribed by](#GR2i_is_exchange_value_equivalent_ascribed_by) | [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension)                       | [G2 Exchange Value](#G2_Exchange_Value)                                                       |
| GR3i     | [is exchange value relation ascribed by](#GR3i_is_exchange_value_relation_ascribed_by)     | [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type)                                 | [G2 Exchange Value](#G2_Exchange_Value)                                                       |
| GR4i     | [has commodity type dimension](#GR4i_has_commodity_type_dimension)                         | [G3 Commodity](#G3_Commodity)                                                                 | [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension)                       |
| GR5i     | [received amount from](#GR5i_received_amount_from)                                         | [`crm:E39_Actor`](http://www.cidoc-crm.org/cidoc-crm/E39_Actor)                               | [G5 Payment](#G5_Payment)                                                                     |
| GR6i     | [was amount paid](#GR6i_was_amount_paid)                                                   | [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension)                       | [G5 Payment](#G5_Payment)                                                                     |
| GR7i     | [was internal state changed by](#GR7i_was_internal_state_changed_by)                       | [G7 Internal State](#G7_Internal_State)                                                       | [G8 Internal Change](#G8_Internal_Change)                                                     |
| GR8i     | [has internal state](#GR8i_has_internal_state)                                             | [`crm:E18_Physical_Thing`](http://www.cidoc-crm.org/cidoc-crm/E18_Physical_Thing)             | [G7 Internal State](#G7_Internal_State)                                                       |
| GR9i     | [was attested to by](#GR9i_was_attested_to_by)                                             | [`crm:E1_CRM_Entity`](http://www.cidoc-crm.org/cidoc-crm/E1_CRM_Entity)                       | [G9 Attestation](#G9_Attestation)                                                             |
| GR10i    | [is successor status subject of](#GR10i_is_successor_status_subject_of)                    | [`pwro:WE2_Sovereignty`](https://ontology.swissartresearch.net/pwro/WE2_Sovereignty)          | [G10 Successor Status](#G10_Successor_Status)                                                 |
| GR11i    | [is succeeded sovereignty ascribed by](#GR11i_is_succeeded_sovereignty_ascribed_by)        | [`pwro:WE2_Sovereignty`](https://ontology.swissartresearch.net/pwro/WE2_Sovereignty)          | [G10 Successor Status](#G10_Successor_Status)                                                 |
| GR12i    | [is succession relation ascribed by](#GR12i_is_succession_relation_ascribed_by)            | [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type)                                 | [G10 Successor Status](#G10_Successor_Status)                                                 |
| GR13i    | [witnesses](#GR13i_witnesses)                                                              | [`crm:E89_Propositional_Object`](http://www.cidoc-crm.org/cidoc-crm/E89_Propositional_Object) | [G9 Attestation](#G9_Attestation)                                                             |

<a id="classes"></a>

## Classes

<a id="G1_Financial_Exchange"></a>

### G1 Financial Exchange

Financial exchange is an intentional act, undertaken by two or more actors, to determine the value of one set of goods, commodities or currencies, in exchange for another set of goods, commodities or currencies.

**Notation:** G1 · **Identifier:** `G1_Financial_Exchange` · **Subclass of:** [`aaao:ZE13_Speech_Act`](https://ontology.swissartresearch.net/aaao/ZE13_Speech_Act)

<a id="G2_Exchange_Value"></a>

### G2 Exchange Value

An instance of exchange value is the collective ascription of a form of equivalence between two currencies or commodities decided through the context of a G1 Financial Exchange. The substance of the exchange value is the communal commitment to the equivalence of the two currencies or commodities in question.

Instances of exchange value come to be through the process of negotiation and trade, though they may have arisen through habit, fiat or be of unknown origin. Instances of exchange value end either through a formal process, such as a new negotiation or trade, the formal fixing of an alternate exchange value for a given currency or commodity (which may also be null in the case of defunct government or authority), be eliminated by fiat or be of unknown reason.

**Notation:** G2 · **Identifier:** `G2_Exchange_Value` · **Subclass of:** [`aaao:ZE1_Institutional_Fact`](https://ontology.swissartresearch.net/aaao/ZE1_Institutional_Fact)

<a id="G3_Commodity"></a>

### G3 Commodity

This class comprises types that stand in for instances of E19 Physical Object, the outcome of a production process that as produced some good (such as silk or lumber), but which are not intended to be used (or documented) as individual entities. Their function is to act as a sort of measure for sales or the exchange of other goods. Acting as form of currency, their existence qua 'type' is principally confined to account books and ledgers.

**Notation:** G3 · **Identifier:** `G3_Commodity` · **Subclass of:** [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type)

<a id="G4_Exchange_Unit"></a>

### G4 Exchange Unit

This class comprises the unit types that may apply to the kinds of things exchanged in a financial exchange, including currencies, but also units typically employed in the exchange of commodities (e.g., bottles, barrels, crates, bales or cords).

**Notation:** G4 · **Identifier:** `G4_Exchange_Unit` · **Subclass of:** [`crm:E58_Measurement_Unit`](http://www.cidoc-crm.org/cidoc-crm/E58_Measurement_Unit)

<a id="G5_Payment"></a>

### G5 Payment

This class comprises the intentional act of transferring an amount of currency or commodity from one actor to another.

**Notation:** G5 · **Identifier:** `G5_Payment` · **Subclass of:** [`crm:E7_Activity`](http://www.cidoc-crm.org/cidoc-crm/E7_Activity)

<a id="G6_Purchase"></a>

### G6 Purchase

This class comprises the intentional act of transferring some amount of currency or commodity in exchange for some concrete (non-commodified) physical object, after which the physical object changes ownership from the actor who made the payment to the actor who received the payment.

**Notation:** G6 · **Identifier:** `G6_Purchase` · **Subclass of:** [G5 Payment](#G5_Payment), [`aaao:ZE20_Declarative_Acquisition`](https://ontology.swissartresearch.net/aaao/ZE20_Declarative_Acquisition)

<a id="G7_Internal_State"></a>

### G7 Internal State

The temporal state in which someone or something (which may be intangible) is in.

**Notation:** G7 · **Identifier:** `G7_Internal_State` · **Subclass of:** [`crm:E2_Temporal_Entity`](http://www.cidoc-crm.org/cidoc-crm/E2_Temporal_Entity)

<a id="G8_Internal_Change"></a>

### G8 Internal Change

An event class where the internal state of someone or something has changed in some manner.

**Notation:** G8 · **Identifier:** `G8_Internal_Change` · **Subclass of:** [`crm:E5_Event`](http://www.cidoc-crm.org/cidoc-crm/E5_Event)

<a id="G9_Attestation"></a>

### G9 Attestation

This class comprises events wherein there is written or spoken account of an entity or a state of affairs that is taken by the attester to be true. If these accounts are written, traces of them will be retrievable in the form of documentary evidence drawn from archival sources.

Instances of this class come into existence when an actor makes a propositional claim about something they belief to be true. Instances of this class cease to be when all documentary evidence of the attestation has disappeared and/or its existence has faded from memory.

**Notation:** G9 · **Identifier:** `G9_Attestation` · **Subclass of:** [`crm:E13_Attribute_Assignment`](http://www.cidoc-crm.org/cidoc-crm/E13_Attribute_Assignment)

<a id="G10_Successor_Status"></a>

### G10 Successor Status

An instance of succession status is a collective ascription to a sovereignty of a successive association to another sovereignty. As opposed to a sovereignty following another one merely temporally, as in the case where a sovereign line is broken, the succession relation created between sovereignties is created by the socially recognized connection holding between them. In such cases, the sequence of sovereignties are taken to represent a unified lineage, the exact ordering of which may be the subject of research or scholarly debate, but we do have de jure attribution from which some knowledge may be derived and documented with an instance of Succession Status.

Instances of succession status are recognizable through evidence of community members adopting the intentional stance of so-recognizing this status, as observable from direct witnesses, through the reports of competent observers or through evidence of a declarative act initiating this status. Instances of locative status may come to be through a formal process such as a declaration of succession on the part of some sovereign, or may have arisen through habit, fiat or be of unknown origin. Instances of succession status may end either though a formal process, such as a new declarative act, or may simply fade out of use, be eliminated by fiat or be of unknown reason.

**Notation:** G10 · **Identifier:** `G10_Successor_Status` · **Subclass of:** [`aaao:ZE1_Institutional_Fact`](https://ontology.swissartresearch.net/aaao/ZE1_Institutional_Fact)

<a id="properties"></a>

## Properties

<a id="GR1_has_exchange_value_subject"></a>

### GR1 has exchange value subject

This property is used to link the exchange value determined in a financial exchange to an amount to be exchanged.

**Notation:** GR1 · **Identifier:** `GR1_has_exchange_value_subject` · **Domain:** [G2 Exchange Value](#G2_Exchange_Value) · **Range:** [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension) · **Subproperty of:** [`aaao:ZP1_has_intentional_subject`](https://ontology.swissartresearch.net/aaao/ZP1_has_intentional_subject) · **Inverse:** [GR1i is exchange value subject of](#GR1i_is_exchange_value_subject_of)

<a id="GR2_ascribes_exchange_value_equivalent"></a>

### GR2 ascribes exchange value equivalent

This property is used to link the exchange value determined in a financial exchange to an amount that has been exchanged for another amount.

**Notation:** GR2 · **Identifier:** `GR2_ascribes_exchange_value_equivalent` · **Domain:** [G2 Exchange Value](#G2_Exchange_Value) · **Range:** [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension) · **Subproperty of:** [`aaao:ZP2_ascribes_intentional_target`](https://ontology.swissartresearch.net/aaao/ZP2_ascribes_intentional_target) · **Inverse:** [GR2i is exchange value equivalent ascribed by](#GR2i_is_exchange_value_equivalent_ascribed_by)

<a id="GR3_ascribes_exchange_value_relation"></a>

### GR3 ascribes exchange value relation

This property is used to indicate the specific type of exchange value which is indicated as holding between the subject amount and the target amount to be exchanged.

**Notation:** GR3 · **Identifier:** `GR3_ascribes_exchange_value_relation` · **Domain:** [G2 Exchange Value](#G2_Exchange_Value) · **Range:** [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type) · **Subproperty of:** [`aaao:ZP3_ascribes_intentional_relation`](https://ontology.swissartresearch.net/aaao/ZP3_ascribes_intentional_relation) · **Inverse:** [GR3i is exchange value relation ascribed by](#GR3i_is_exchange_value_relation_ascribed_by)

<a id="GR4_is_dimension_of_commodity_type"></a>

### GR4 is dimension of commodity type

This property is used to link a commodity to a dimension that records its numeric amount.

**Notation:** GR4 · **Identifier:** `GR4_is_dimension_of_commodity_type` · **Domain:** [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension) · **Range:** [G3 Commodity](#G3_Commodity) · **Inverse:** [GR4i has commodity type dimension](#GR4i_has_commodity_type_dimension)

<a id="GR5_paid_amount_to"></a>

### GR5 paid amount to

This property is used to link a payment to an actor receiving that payment.

**Notation:** GR5 · **Identifier:** `GR5_paid_amount_to` · **Domain:** [G5 Payment](#G5_Payment) · **Range:** [`crm:E39_Actor`](http://www.cidoc-crm.org/cidoc-crm/E39_Actor) · **Inverse:** [GR5i received amount from](#GR5i_received_amount_from)

<a id="GR6_paid_amount"></a>

### GR6 paid amount

This property is used to link a payment to an amount paid in the payment.

**Notation:** GR6 · **Identifier:** `GR6_paid_amount` · **Domain:** [G5 Payment](#G5_Payment) · **Range:** [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension) · **Inverse:** [GR6i was amount paid](#GR6i_was_amount_paid)

<a id="GR7_changed_internal_state"></a>

### GR7 changed internal state

This property is to link an internal change to an internal state that has been changed.

**Notation:** GR7 · **Identifier:** `GR7_changed_internal_state` · **Domain:** [G8 Internal Change](#G8_Internal_Change) · **Range:** [G7 Internal State](#G7_Internal_State) · **Inverse:** [GR7i was internal state changed by](#GR7i_was_internal_state_changed_by)

<a id="GR8_is_internal_state_of"></a>

### GR8 is internal state of

This property is to link an internal state to a physical thing whose internal state it is.

**Notation:** GR8 · **Identifier:** `GR8_is_internal_state_of` · **Domain:** [G7 Internal State](#G7_Internal_State) · **Range:** [`crm:E18_Physical_Thing`](http://www.cidoc-crm.org/cidoc-crm/E18_Physical_Thing) · **Inverse:** [GR8i has internal state](#GR8i_has_internal_state)

<a id="GR9_attested_to"></a>

### GR9 attested to

This property is used to link an attestation to an entity attested to in the attestation

**Notation:** GR9 · **Identifier:** `GR9_attested_to` · **Domain:** [G9 Attestation](#G9_Attestation) · **Range:** [`crm:E1_CRM_Entity`](http://www.cidoc-crm.org/cidoc-crm/E1_CRM_Entity) · **Inverse:** [GR9i was attested to by](#GR9i_was_attested_to_by)

<a id="GR10_has_successor_status_subject"></a>

### GR10 has successor status subject

This property is used to indicate the sovereignty for which an succession status holds as institutional fact.

**Notation:** GR10 · **Identifier:** `GR10_has_successor_status_subject` · **Domain:** [G10 Successor Status](#G10_Successor_Status) · **Range:** [`pwro:WE2_Sovereignty`](https://ontology.swissartresearch.net/pwro/WE2_Sovereignty) · **Subproperty of:** [`aaao:ZP1_has_intentional_subject`](https://ontology.swissartresearch.net/aaao/ZP1_has_intentional_subject) · **Inverse:** [GR10i is successor status subject of](#GR10i_is_successor_status_subject_of)

<a id="GR11_ascribes_succeeded_sovereignty"></a>

### GR11 ascribes succeeded sovereignty

This property is used to indicate the sovereignty which has been succeeded by its successor.

**Notation:** GR11 · **Identifier:** `GR11_ascribes_succeeded_sovereignty` · **Domain:** [G10 Successor Status](#G10_Successor_Status) · **Range:** [`pwro:WE2_Sovereignty`](https://ontology.swissartresearch.net/pwro/WE2_Sovereignty) · **Subproperty of:** [`aaao:ZP2_ascribes_intentional_target`](https://ontology.swissartresearch.net/aaao/ZP2_ascribes_intentional_target) · **Inverse:** [GR11i is succeeded sovereignty ascribed by](#GR11i_is_succeeded_sovereignty_ascribed_by)

<a id="GR12_ascribes_successon_relation"></a>

### GR12 ascribes succession relation

This property is used to indicate the specific manner in which the succession which is indicated as holding for the sovereignty subject of the successor status pertains to this subject.

**Notation:** GR12 · **Identifier:** `GR12_ascribes_successon_relation` · **Domain:** [G10 Successor Status](#G10_Successor_Status) · **Range:** [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type) · **Subproperty of:** [`aaao:ZP3_ascribes_intentional_relation`](https://ontology.swissartresearch.net/aaao/ZP3_ascribes_intentional_relation) · **Inverse:** [GR12i is succession relation ascribed by](#GR12i_is_succession_relation_ascribed_by)

<a id="GR13_is_witnessed_by"></a>

### GR13 is witnessed by

This property is used to link an attestation to a propositional object that records the trace of that attestation in verbal and/or visual form, as in e.g. a letter or brief.

**Notation:** GR13 · **Identifier:** `GR13_is_witnessed_by` · **Domain:** [G9 Attestation](#G9_Attestation) · **Range:** [`crm:E89_Propositional_Object`](http://www.cidoc-crm.org/cidoc-crm/E89_Propositional_Object) · **Inverse:** [GR13i witnesses](#GR13i_witnesses)

<a id="GR1i_is_exchange_value_subject_of"></a>

### GR1i is exchange value subject of

This property is used to link the exchange value determined in a financial exchange to an amount to be exchanged.

**Notation:** GR1i · **Identifier:** `GR1i_is_exchange_value_subject_of` · **Domain:** [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension) · **Range:** [G2 Exchange Value](#G2_Exchange_Value) · **Subproperty of:** [`aaao:ZP1i_is_intentional_subject_of`](https://ontology.swissartresearch.net/aaao/ZP1i_is_intentional_subject_of) · **Inverse:** [GR1 has exchange value subject](#GR1_has_exchange_value_subject)

<a id="GR2i_is_exchange_value_equivalent_ascribed_by"></a>

### GR2i is exchange value equivalent ascribed by

This property is used to link the exchange value determined in a financial exchange to an amount that has been exchanged for another amount.

**Notation:** GR2i · **Identifier:** `GR2i_is_exchange_value_equivalent_ascribed_by` · **Domain:** [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension) · **Range:** [G2 Exchange Value](#G2_Exchange_Value) · **Subproperty of:** [`aaao:ZP2i_is_intentional_target_ascribed_by`](https://ontology.swissartresearch.net/aaao/ZP2i_is_intentional_target_ascribed_by) · **Inverse:** [GR2 ascribes exchange value equivalent](#GR2_ascribes_exchange_value_equivalent)

<a id="GR3i_is_exchange_value_relation_ascribed_by"></a>

### GR3i is exchange value relation ascribed by

This property is used to indicate the specific type of exchange value which is indicated as holding between the subject amount and the target amount to be exchanged.

**Notation:** GR3i · **Identifier:** `GR3i_is_exchange_value_relation_ascribed_by` · **Domain:** [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type) · **Range:** [G2 Exchange Value](#G2_Exchange_Value) · **Subproperty of:** [`aaao:ZP3i_is_intentional_relation_ascribed_by`](https://ontology.swissartresearch.net/aaao/ZP3i_is_intentional_relation_ascribed_by) · **Inverse:** [GR3 ascribes exchange value relation](#GR3_ascribes_exchange_value_relation)

<a id="GR4i_has_commodity_type_dimension"></a>

### GR4i has commodity type dimension

This property is used to link a commodity to a dimension that records its numeric amount.

**Notation:** GR4i · **Identifier:** `GR4i_has_commodity_type_dimension` · **Domain:** [G3 Commodity](#G3_Commodity) · **Range:** [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension) · **Inverse:** [GR4 is dimension of commodity type](#GR4_is_dimension_of_commodity_type)

<a id="GR5i_received_amount_from"></a>

### GR5i received amount from

This property is used to link a payment to an actor receiving that payment.

**Notation:** GR5i · **Identifier:** `GR5i_received_amount_from` · **Domain:** [`crm:E39_Actor`](http://www.cidoc-crm.org/cidoc-crm/E39_Actor) · **Range:** [G5 Payment](#G5_Payment) · **Inverse:** [GR5 paid amount to](#GR5_paid_amount_to)

<a id="GR6i_was_amount_paid"></a>

### GR6i was amount paid

This property is used to link a payment to an amount paid in the payment.

**Notation:** GR6i · **Identifier:** `GR6i_was_amount_paid` · **Domain:** [`crm:E54_Dimension`](http://www.cidoc-crm.org/cidoc-crm/E54_Dimension) · **Range:** [G5 Payment](#G5_Payment) · **Inverse:** [GR6 paid amount](#GR6_paid_amount)

<a id="GR7i_was_internal_state_changed_by"></a>

### GR7i was internal state changed by

This property is to link an internal change to an internal state that has been changed.

**Notation:** GR7i · **Identifier:** `GR7i_was_internal_state_changed_by` · **Domain:** [G7 Internal State](#G7_Internal_State) · **Range:** [G8 Internal Change](#G8_Internal_Change) · **Inverse:** [GR7 changed internal state](#GR7_changed_internal_state)

<a id="GR8i_has_internal_state"></a>

### GR8i has internal state

This property is to link an internal state to a physical thing whose internal state it is.

**Notation:** GR8i · **Identifier:** `GR8i_has_internal_state` · **Domain:** [`crm:E18_Physical_Thing`](http://www.cidoc-crm.org/cidoc-crm/E18_Physical_Thing) · **Range:** [G7 Internal State](#G7_Internal_State) · **Inverse:** [GR8 is internal state of](#GR8_is_internal_state_of)

<a id="GR9i_was_attested_to_by"></a>

### GR9i was attested to by

This property is used to link an attestation to an entity attested to in the attestation

**Notation:** GR9i · **Identifier:** `GR9i_was_attested_to_by` · **Domain:** [`crm:E1_CRM_Entity`](http://www.cidoc-crm.org/cidoc-crm/E1_CRM_Entity) · **Range:** [G9 Attestation](#G9_Attestation) · **Inverse:** [GR9 attested to](#GR9_attested_to)

<a id="GR10i_is_successor_status_subject_of"></a>

### GR10i is successor status subject of

This property is used to indicate the sovereignty for which an succession status holds as institutional fact.

**Notation:** GR10i · **Identifier:** `GR10i_is_successor_status_subject_of` · **Domain:** [`pwro:WE2_Sovereignty`](https://ontology.swissartresearch.net/pwro/WE2_Sovereignty) · **Range:** [G10 Successor Status](#G10_Successor_Status) · **Subproperty of:** [`aaao:ZP1i_is_intentional_subject_of`](https://ontology.swissartresearch.net/aaao/ZP1i_is_intentional_subject_of) · **Inverse:** [GR10 has successor status subject](#GR10_has_successor_status_subject)

<a id="GR11i_is_succeeded_sovereignty_ascribed_by"></a>

### GR11i is succeeded sovereignty ascribed by

This property is used to indicate the sovereignty which has been succeeded by its successor.

**Notation:** GR11i · **Identifier:** `GR11i_is_succeeded_sovereignty_ascribed_by` · **Domain:** [`pwro:WE2_Sovereignty`](https://ontology.swissartresearch.net/pwro/WE2_Sovereignty) · **Range:** [G10 Successor Status](#G10_Successor_Status) · **Subproperty of:** [`aaao:ZP2i_is_intentional_target_ascribed_by`](https://ontology.swissartresearch.net/aaao/ZP2i_is_intentional_target_ascribed_by) · **Inverse:** [GR11 ascribes succeeded sovereignty](#GR11_ascribes_succeeded_sovereignty)

<a id="GR12i_is_succession_relation_ascribed_by"></a>

### GR12i is succession relation ascribed by

This property is used to indicate the specific manner in which the succession which is indicated as holding for the sovereignty subject of the successor status pertains to this subject.

**Notation:** GR12i · **Identifier:** `GR12i_is_succession_relation_ascribed_by` · **Domain:** [`crm:E55_Type`](http://www.cidoc-crm.org/cidoc-crm/E55_Type) · **Range:** [G10 Successor Status](#G10_Successor_Status) · **Subproperty of:** [`aaao:ZP3i_is_intentional_relation_ascribed_by`](https://ontology.swissartresearch.net/aaao/ZP3i_is_intentional_relation_ascribed_by) · **Inverse:** [GR12 ascribes succession relation](#GR12_ascribes_successon_relation)

<a id="GR13i_witnesses"></a>

### GR13i witnesses

This property is used to link an attestation to a propositional object that records the trace of that attestation in verbal and/or visual form, as in e.g. a letter or brief.

**Notation:** GR13i · **Identifier:** `GR13i_witnesses` · **Domain:** [`crm:E89_Propositional_Object`](http://www.cidoc-crm.org/cidoc-crm/E89_Propositional_Object) · **Range:** [G9 Attestation](#G9_Attestation) · **Inverse:** [GR13 is witnessed by](#GR13_is_witnessed_by)
