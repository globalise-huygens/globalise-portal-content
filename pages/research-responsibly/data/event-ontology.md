---
title: "Event ontology"
subtitle: ""
summary: "Definitions of the event classes that Globalise uses to classify events in the VOC archives, grouped into seven categories."
type: "page"
slug: "event-ontology"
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

related: ["data-model-and-ontologies", "globalise-data", "how-the-data-was-produced", "technical-documentation"]
---

# Event ontology

<!-- Sources: categories, class labels and definitions from draft v3 in https://github.com/globalise-huygens/glob-portal-infomodel/issues/149 (comments of 2026-11-12 by Stella Verkijk); event type identifiers in the live event annotations (e.g. https://id.globalise.nl/hdl:20.500.14722/annotations:events:NL-HaNA_1.04.02_1056_0125), retrieved 2026-11-16. -->

<!-- TODO: anchors and identifiers. Every class has an explicit anchor (<a id="..."></a>) on the line before its heading, so that persistent URIs such as https://w3id.org/globalise/BeingAtAPlace can redirect to this page (…/event-ontology#BeingAtAPlace). Rules:
  * The anchor must be exactly the local name of the class as used in the ontology's .ttl file. Anchors are case-sensitive: BeingAtAPlace and beingAtAPlace are different anchors.
  * Check that the same names are used everywhere else: the .ttl file, the w3id redirect rules (perma-id/w3id.org), the event annotations on the portal and the old wiki. The live annotations currently link to https://github.com/globalise-huygens/nlp-event-detection/wiki#Translocation (classified_as), which matches the anchors here; but their "type" field holds other names (e.g. "Voyage", "CorrespondenceEvent") that do not appear in this list. Decide which identifier is authoritative and update the data to point to the w3id URIs.
  * Do not rely on the anchors that the portal generates from headings: they are based on the English label, which may change.
  * Never change or remove an anchor once it is published. If a class is renamed, keep the old anchor as an extra <a id> so that existing links keep working.
  * HavingInternalState+ and HavingInternalState- contain "+" and "-", which are awkward in URIs and HTML ids. Check their local names in the .ttl file and use those.
  * Check that the portal's markdown renderer keeps raw <a id> elements (some renderers strip HTML).
  * If the categories also get URIs, give them explicit anchors in the same way. -->

This page defines the classes of the Globalise **event ontology**: the types of events, such as a ship arriving, goods being traded or someone falling ill, that the event detection models recognise in the archives of the Dutch East India Company (VOC). Each event annotation on the portal is classified with one of these classes. For how the ontology fits into the Globalise data model, see [The event ontology](/pages/research-responsibly/data/data-model.md#the-event-ontology) on the Data model & ontologies page.

The ontology distinguishes **dynamic events**, which change a situation (such as *Arriving* or *Buying*), from **static events**, situations that hold for some time (such as *Being at a place* or *Having in possession*). On the portal, the classes are grouped into seven categories. Each class has an English and a Dutch label. In total, our data features 57 dynamic and 18 static events types.

The dynamic events are organised in a taxonomy. For a visualisation of the complete taxonomy, see [Figure 1](#figures) at the end of the page. On this page, we indicate for each dynamic event what its parent class is. Most of the dynamic events are related to a state (or static event). For example, an *Arriving* event leads to a *Being at a place* state. For each dynamic event that has one or more related state(s), it is indicated which one(s). To download the complete ontology, see the [Turtle](https://id.globalise.nl/hdl:20.500.14722/ontology/globalise-event-ontology-v1.1.ttl) or [JSON-LD](https://id.globalise.nl/hdl:20.500.14722/ontology/globalise-event-ontology-v1.1.json) version.

The framework of our ontology was based on the [Circumstantial Event Ontology](https://aclanthology.org/W17-2706/). We have adapted it to fit the domain of the VOC by deleting, adding and adapting event classes, and we simplified its structure to allow for human annotations of references to classes of our ontology in the Early Modern Dutch texts. To read more about the creation of the event ontology, read [our paper](https://ceur-ws.org/Vol-3558/paper3332.pdf).

The grouping of all events in the seven broad categories as shown in the portal was made to make access to the events more user-friendly. These categories are not part of the taxonomy but are an independent grouping.

Some events are recognised much more often than others: see [Figures 2 and 3](#figures) at the end of the page.

Much more information on the complete process of labelling this complete corpus with references to events can be found in our academic publications.
* [our paper on the event ontology design](https://ceur-ws.org/Vol-3558/paper3332.pdf) provides more information on the design of the event ontology;
* [our paper on the annotation process](https://aclanthology.org/2024.vardial-1.15.pdf) provides more information on how we performed human annotations of events;
* [our paper on the evaluation of our base model](https://aclanthology.org/2025.findings-acl.1060.pdf) provides more information on how we pre-trained the base model used for entity and event detection and a thorough comparison with other models;
* [our paper on computer annotation](https://ceur-ws.org/Vol-4340/paper21.pdf) provides more information about the system we used to label all event classes in the data.

<a id="eventportalcategories"></a>
## Categories

| Category | Dutch | Description |
| --- | --- | --- |
| [Movement & transport](#movement-transport) | Verplaatsing en vervoer | Movement of people, ships and goods (departures, arrivals, voyages, shipments). |
| [Possession, trade, finances](#possession-trade-finances) | Bezit, handel, financiën | Having something in one's possession and handing it over: giving, receiving, gifts and losing possession. Producing, trading, buying, selling and financial transactions. |
| [Communication & meetings](#communication-meetings) | Communicatie en ontmoetingen | Exchanging information, deliberating and requesting, and people or ships meeting or visiting each other. |
| [Relations, employment, leadership](#relations-employment-leadership) | Relaties, beroep, leiderschap | Relations between people, groups or polities: alliances, cooperation, contracts and treaties, and how these begin, change or end. Employment and (changes in) leadership. |
| [Coercion, control, punishment](#coercion-control-punishment) | Dwang, controle, bestraffing | Taking control of people or property against their will: arrest, seizure, enslavement, coercion and punishment. |
| [Conflict & violence](#conflict-violence) | Conflict en geweld | Disputes, wars, attacks, sieges, killings, and uprisings and mutinies. |
| [Improvement & deterioration](#improvement-deterioration) | Verbetering en verslechtering | Illness, injury, recovery and death of people or animals. Damage, destruction, shipwreck and repair of objects such as ships, buildings or crops, and other changes for the better or worse. |

 
<a id="movement-transport"></a>
 
## Movement & transport
 
*Dutch: Verplaatsing en vervoer*
 
Movement of people, ships and goods (departures, arrivals, voyages, shipments).
 
<a id="Translocation"></a>
 
### Translocation
 
· Dutch: *Verplaatsing*
 
A person, ship or object moves from one place to another.
 
*Dutch definition:* Een persoon, schip of voorwerp gaat van de ene naar de andere plaats.
 
**Type:** Dynamic · **Parent class:** none · **Related state:** [BeingAtAPlace](#BeingAtAPlace)
 
<a id="Leaving"></a>
 
### Leaving

· Dutch: *Vertrek*
 
Someone or something leaves a place, for example a ship setting sail.
 
*Dutch definition:* Iemand of iets verlaat een plaats, bijvoorbeeld een schip dat uitzeilt.
 
**Type:** Dynamic · **Parent class:** [Translocation](#Translocation) · **Related state:** [BeingAtAPlace](#BeingAtAPlace)
 
<a id="Arriving"></a>
 
### Arriving

· Dutch: *Aankomst*
 
Someone or something arrives at a place, for example a ship reaching port.
 
*Dutch definition:* Iemand of iets komt aan op een plaats, bijvoorbeeld een schip dat een haven bereikt.
 
**Type:** Dynamic · **Parent class:** [Translocation](#Translocation) · **Related state:** [BeingAtAPlace](#BeingAtAPlace)
 
<a id="Voyage"></a>
 
### Voyage
 
· Dutch: *Reis*
 
A ship or group of ships makes a longer journey.
 
*Dutch definition:* Een schip of groep schepen maakt een langere tocht.
 
**Type:** Dynamic · **Parent class:** [Translocation](#Translocation) · **Related state:** [BeingAtAPlace](#BeingAtAPlace)
 
<a id="Transportation"></a>
 
### Transportation

· Dutch: *Vervoer*
 
People or goods are carried somewhere, for example cargo being loaded and shipped.
 
*Dutch definition:* Personen of goederen worden ergens heen gebracht, bijvoorbeeld lading die wordt ingeladen en verscheept.
 
**Type:** Dynamic · **Parent class:** [Translocation](#Translocation) · **Related state:** [BeingAtAPlace](#BeingAtAPlace)
 
<a id="BeingAtAPlace"></a>
 
### BeingAtAPlace

· Dutch: *Aanwezigheid op een plaats*
 
Someone or something is, or stays, at a particular place.
 
*Dutch definition:* Iemand of iets bevindt zich of verblijft op een bepaalde plaats.
 
**Type:** Static
 
<a id="possession-trade-finances"></a>
 
## Possession, trade, finances
 
*Dutch: Bezit, handel, financiën*
 
Having something in one's possession and handing it over: giving, receiving, gifts and losing possession. Producing, trading, buying, selling and financial transactions.
 
<a id="ChangeOfPossession"></a>
 
### ChangeOfPossession

· Dutch: *Overgang van bezit*
 
Something or someone passes from one owner or holder to another.
 
*Dutch definition:* Iets of iemand gaat over van de ene eigenaar of houder naar de andere.
 
**Type:** Dynamic · **Parent class:** none · **Related state:** [HavingInPossession](#HavingInPossession)
 
<a id="Giving"></a>
 
### Giving
 
· Dutch: *Geven*
 
Someone gives something or someone to another person or party, for example a gift.
 
*Dutch definition:* Iemand geeft iets of iemand aan een ander, bijvoorbeeld een geschenk.
 
**Type:** Dynamic · **Parent class:** [ChangeOfPossession](#ChangeOfPossession) · **Related state:** [HavingInPossession](#HavingInPossession)
 
<a id="Getting"></a>
 
### Getting

· Dutch: *Ontvangen*
 
Someone gets or receives something, for example goods, letters or news.
 
*Dutch definition:* Iemand krijgt of ontvangt iets, bijvoorbeeld goederen, brieven of berichten.
 
**Type:** Dynamic · **Parent class:** [ChangeOfPossession](#ChangeOfPossession) · **Related state:** [HavingInPossession](#HavingInPossession)
 
<a id="Trade"></a>
 
### Trade
 
· Dutch: *Handel*
 
Goods change owner in exchange for money or other goods.
 
*Dutch definition:* Goederen wisselen van eigenaar in ruil voor geld of andere goederen.
 
**Type:** Dynamic · **Parent class:** [ChangeOfPossession](#ChangeOfPossession) · **Related state:** [HavingInPossession](#HavingInPossession)
 
<a id="Buying"></a>
 
### Buying

· Dutch: *Aankoop*
 
Someone buys something or someone, paying with money or goods.
 
*Dutch definition:* Iemand koopt iets of iemand en betaalt met geld of goederen.
 
**Type:** Dynamic · **Parent class:** [Trade](#Trade) · **Related state:** [HavingInPossession](#HavingInPossession)
 
<a id="Selling"></a>
 
### Selling

· Dutch: *Verkoop*
 
Someone sells something or someone in exchange for money or goods.
 
*Dutch definition:* Iemand verkoopt iets of iemand in ruil voor geld of goederen.
 
**Type:** Dynamic · **Parent class:** [Trade](#Trade) · **Related state:** [HavingInPossession](#HavingInPossession)
 
<a id="FinancialTransaction"></a>
 
### FinancialTransaction

· Dutch: *Betaling*
 
Money is exchanged, for example for a payment, loan or settlement of accounts.
 
*Dutch definition:* Geld wisselt van eigenaar, bijvoorbeeld bij een betaling, lening of vereffening.
 
**Type:** Dynamic · **Parent class:** [ChangeOfPossession](#ChangeOfPossession) · **Related state:** [HavingInPossession](#HavingInPossession)
 
<a id="LosingPossession"></a>
 
### LosingPossession

· Dutch: *Verlies van bezit*
 
An individual, group of people, organisation, or polity loses something they owned or held.
 
*Dutch definition:* Iemand raakt iets kwijt dat hij of zij bezat of onder zich had.
 
**Type:** Dynamic · **Parent class:** [ChangeOfPossession](#ChangeOfPossession) · **Related state:** [HavingInPossession](#HavingInPossession)
 
<a id="Production"></a>
 
### Production
 
· Dutch: *Productie*
 
A commodity is made, grown or built.
 
*Dutch definition:* Een product wordt gemaakt, verbouwd of gebouwd.
 
**Type:** Dynamic · **Parent class:** none · **Related state:** none
 
<a id="HavingInPossession"></a>
 
### HavingInPossession

· Dutch: *Bezit*
 
Someone holds something or someone for a period of time, for example goods in stock.
 
*Dutch definition:* Iemand heeft iets of iemand gedurende een periode in bezit of in bewaring, bijvoorbeeld goederen in voorraad.
 
**Type:** Static
 
<a id="BeingInDebt"></a>
 
### BeingInDebt

· Dutch: *Schuld*
 
A person or organisation owes money.
 
*Dutch definition:* Een persoon of organisatie heeft een schuld.
 
**Type:** Static
 
<a id="communication-meetings"></a>
 
## Communication & meetings
 
*Dutch: Communicatie en ontmoetingen*
 
Exchanging information, deliberating and requesting, and people or ships meeting or visiting each other.
 
<a id="Communication"></a>
 
### Communication
 
· Dutch: *Communicatie*
 
Information is exchanged: speaking, writing, reporting, discussing or deciding.
 
*Dutch definition:* Er wordt informatie uitgewisseld: spreken, schrijven, berichten, overleggen of besluiten.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** none
 
<a id="Request"></a>
 
### Request
 
· Dutch: *Verzoek*
 
Someone asks for something.
 
*Dutch definition:* Iemand vraagt om iets.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** none
 
<a id="Encounter"></a>
 
### Encounter
 
· Dutch: *Ontmoeting*
 
People, organisations or ships meet, either planned or by chance.
 
*Dutch definition:* Personen, organisaties of schepen komen elkaar tegen, gepland of toevallig.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** none
 
<a id="Visit"></a>
 
### Visit
 
· Dutch: *Bezoek*
 
Someone visits a person or organisation. This includes diplomatic visits.
 
*Dutch definition:* Iemand bezoekt een persoon of organisatie, ook diplomatieke bezoeken.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** none
 
<a id="SocialInteraction"></a>
 
### SocialInteraction

· Dutch: *Overige interactie*
 
People interact in a way that fits no more specific class.
 
*Dutch definition:* Mensen hebben contact op een manier die niet onder een specifiekere klasse valt.
 
**Type:** Dynamic · **Parent class:** none · **Related state:** none
 
<a id="relations-employment-leadership"></a>
 
## Relations, employment, leadership
 
*Dutch: Relaties, beroep, leiderschap*
 
Relations between people, groups or polities: alliances, cooperation, contracts and treaties, and how these begin, change or end. Employment and (changes in) leadership.
 
<a id="BeginningARelationship"></a>
 
### BeginningARelationship

· Dutch: *Begin van een relatie*
 
People or organisations start a relationship, for example through a marriage or alliance.
 
*Dutch definition:* Personen of organisaties gaan een relatie aan, bijvoorbeeld door een huwelijk of bondgenootschap.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** [BeingInARelationship](#BeingInARelationship)
 
<a id="AlteringARelationship"></a>
 
### AlteringARelationship

· Dutch: *Opzettelijke verandering in een relatie*
 
An existing relationship changes.
 
*Dutch definition:* Een voortdurende relatie verandert.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** [BeingInARelationship](#BeingInARelationship)
 
<a id="RelationshipChange"></a>
 
### RelationshipChange

· Dutch: *Verandering in een relatie (algemeen)*
 
A relationship begins, changes or ends.
 
*Dutch definition:* Een relatie begint, verandert of eindigt.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** none
 
<a id="EndingARelationship"></a>
 
### EndingARelationship

· Dutch: *Einde van een relatie*
 
People or organisations end a relationship.
 
*Dutch definition:* Personen of organisaties beëindigen een relatie.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** [BeingInARelationship](#BeingInARelationship)
 
<a id="BeginningContractualAgreement"></a>
 
### BeginningContractualAgreement

· Dutch: *Sluiten van een overeenkomst*
 
Parties enter into an agreement, contract or treaty.
 
*Dutch definition:* Partijen sluiten een overeenkomst, contract of verdrag.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** [Collaboration](#Collaboration) + [HavingContractualAgreement](#HavingContractualAgreement)
 
<a id="ExtendingContractualAgreement"></a>
 
### ExtendingContractualAgreement

· Dutch: *Verlengen van een overeenkomst*
 
An existing agreement is extended or renewed.
 
*Dutch definition:* Een bestaande overeenkomst wordt verlengd of vernieuwd.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** [Collaboration](#Collaboration) + [HavingContractualAgreement](#HavingContractualAgreement)
 
<a id="EndingContractualAgreement"></a>
 
### EndingContractualAgreement

· Dutch: *Beëindigen of verbreken van een overeenkomst*
 
An agreement ends, either by mutual consent or because one party breaks it.
 
*Dutch definition:* Een overeenkomst eindigt, in onderling overleg of doordat een partij haar verbreekt.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** [Collaboration](#Collaboration) + [HavingContractualAgreement](#HavingContractualAgreement)
 
<a id="SocialStatusChange"></a>
 
### SocialStatusChange

· Dutch: *Verandering in status*
 
The social position of a person or organisation changes.
 
*Dutch definition:* De maatschappelijke positie van een persoon of organisatie verandert.
 
**Type:** Dynamic · **Parent class:** none · **Related state:** none
 
<a id="JoiningAnOrganization"></a>
 
### JoiningAnOrganization

· Dutch: *In dienst treden*
 
Someone starts working for an organisation.
 
*Dutch definition:* Iemand gaat werken voor een organisatie.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** [BeingEmployed](#BeingEmployed)
 
<a id="LeavingAnOrganization"></a>
 
### LeavingAnOrganization

· Dutch: *Uit dienst treden*
 
Someone stops working for an organisation.
 
*Dutch definition:* Iemand stopt met werken voor een organisatie.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** [BeingEmployed](#BeingEmployed)
 
<a id="Replacing"></a>
 
### Replacing

· Dutch: *Vervanging*
 
Someone or something is replaced by another in a position or role.
 
*Dutch definition:* Iemand of iets wordt in een functie of rol vervangen door een ander.
 
**Type:** Dynamic · **Parent class:** [SocialStatusChange](#SocialStatusChange) · **Related state:** [BeingLeader](#BeingLeader) + [BeingEmployed](#BeingEmployed)
 
<a id="Mismanagement"></a>
 
### Mismanagement
 
· Dutch: *Wanbestuur*
 
A region is badly governed or managed.
 
*Dutch definition:* Een gebied wordt slecht bestuurd of beheerd.
 
**Type:** Dynamic · **Parent class:** none · **Related state:** none
 
<a id="BeingInARelationship"></a>
 
### BeingInARelationship

· Dutch: *Relatie*
 
People or organisations are in some kind of relationship, for example family ties, friendship or alliance.
 
*Dutch definition:* Personen of organisaties staan in een of andere relatie tot elkaar, bijvoorbeeld familie, vriendschap of bondgenootschap.
 
**Type:** Static
 
<a id="Collaboration"></a>
 
### Collaboration

· Dutch: *Samenwerking*
 
People, organisations or polities work together, not always voluntarily.
 
*Dutch definition:* Personen, organisaties of rijken werken samen, niet altijd vrijwillig.
 
**Type:** Static
 
<a id="HavingContractualAgreement"></a>
 
### HavingContractualAgreement

· Dutch: *Overeenkomst*
 
Parties are bound by an agreement, contract or treaty.
 
*Dutch definition:* Partijen zijn gebonden aan een overeenkomst, contract of verdrag.
 
**Type:** Static
 
<a id="BeingAtPeace"></a>
 
### BeingAtPeace

· Dutch: *Vrede*
 
Two parties are explicitly at peace with each other.
 
*Dutch definition:* Twee partijen leven uitdrukkelijk in vrede met elkaar.
 
**Type:** Static
 
<a id="BeingLeader"></a>
 
### BeingLeader

· Dutch: *Leiderschap*
 
Someone leads a group, organisation or territory, for example as ruler or commander.
 
*Dutch definition:* Iemand staat aan het hoofd van een groep, organisatie of gebied, bijvoorbeeld als vorst of bevelhebber.
 
**Type:** Static
 
<a id="BeingEmployed"></a>
 
### BeingEmployed

· Dutch: *Dienstverband*
 
Someone holds a position and is paid for their work.
 
*Dutch definition:* Iemand bekleedt een functie en wordt voor het werk betaald.
 
**Type:** Static
 
<a id="coercion-control-punishment"></a>
 
## Coercion, control, punishment
 
*Dutch: Dwang, controle, bestraffing*
 
Taking control of people or property against their will: arrest, seizure, enslavement, coercion and punishment.
 
<a id="TakingUnderControl"></a>
 
### TakingUnderControl

· Dutch: *Inbeslagname of arrestatie*
 
Someone takes control of a person, group or thing, for example arresting someone, seizing a ship, or exercising control over people or property otherwise.
 
*Dutch definition:* Iemand krijgt een persoon, groep of zaak in zijn macht, bijvoorbeeld door iemand te arresteren of een schip in beslag te nemen.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** [Occupation](#Occupation)
 
<a id="Enslaving"></a>
 
### Enslaving

· Dutch: *Tot slaaf maken*
 
People are enslaved: taken and held as property.
 
*Dutch definition:* Mensen worden tot slaaf gemaakt: gevangengenomen en als bezit behandeld.
 
**Type:** Dynamic · **Parent class:** [TakingUnderControl](#TakingUnderControl) · **Related state:** [Occupation](#Occupation)
 
<a id="ForceToAct"></a>
 
### ForceToAct

· Dutch: *Dwang*
 
Someone forces another party to do, or not do, something, with a stated or implied threat. Ordinary orders are not included in this class.
 
*Dutch definition:* Iemand dwingt een ander iets te doen of te laten, met een uitgesproken of impliciete dreiging. Gewone bevelen vallen hier niet onder.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** none
 
<a id="Punishing"></a>

### Punishing

· Dutch: *Bestraffing*
 
Someone is punished by an authority, for example by a court sentence or physical punishment.
 
*Dutch definition:* Iemand wordt gestraft door een autoriteit, bijvoorbeeld door een vonnis of lijfstraf.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** none
 
<a id="Occupation"></a>
 
### Occupation
 
· Dutch: *Bezetting*
 
Holding control over (a) person(s) or a territory. For example, an armed group holding control over an area.
 
*Dutch definition:* Controle houden over een persoon of personen of een gebied. Bijvoorbeeld een gewapende groep die een gebied onder controle houdt.
 
**Type:** Static
 
<a id="conflict-violence"></a>
 
## Conflict & violence
 
*Dutch: Conflict en geweld*
 
Disputes, wars, attacks, sieges, killings, and uprisings and mutinies.
 
<a id="StartingConflict"></a>
 
### StartingConflict

· Dutch: *Ontstaan van een conflict*
 
A conflict or dispute begins.
 
*Dutch definition:* Een conflict of geschil begint.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** [BeingInConflict](#BeingInConflict)
 
<a id="EndingConflict"></a>
 
### EndingConflict

· Dutch: *Einde van een conflict*
 
A conflict or dispute comes to an end.
 
*Dutch definition:* Een conflict of geschil wordt beëindigd.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** [BeingInConflict](#BeingInConflict)
 
<a id="StartingAWar"></a>
 
### StartingAWar

· Dutch: *Uitbreken van een oorlog*
 
An armed conflict begins between rulers, polities, the Company or other parties.
 
*Dutch definition:* Een gewapend conflict begint tussen vorsten, rijken, de Compagnie of andere partijen.
 
**Type:** Dynamic · **Parent class:** [StartingConflict](#StartingConflict) · **Related state:** [BeingInConflict](#BeingInConflict)
 
<a id="ViolentContest"></a>
 
### ViolentContest

· Dutch: *Gewelddadige confrontatie*
 
Violence is used. 
 
*Dutch definition:* Twee partijen treden elkaar met geweld tegemoet.
 
**Type:** Dynamic · **Parent class:** [SocialInteraction](#SocialInteraction) · **Related state:** none
 
<a id="Attacking"></a>
 
### Attacking

· Dutch: *Aanval*
 
Someone or something is attacked with the intention to cause harm.
 
*Dutch definition:* Iemand of iets wordt aangevallen met de bedoeling schade toe te brengen.
 
**Type:** Dynamic · **Parent class:** [ViolentContest](#ViolentContest) · **Related state:** none
 
<a id="Besieging"></a>
 
### Besieging

· Dutch: *Belegering*
 
A place is surrounded and cut off by enemy forces to make it surrender.
 
*Dutch definition:* Een plaats wordt door vijandelijke troepen omsingeld en afgesloten om haar tot overgave te dwingen.
 
**Type:** Dynamic · **Parent class:** [Attacking](#Attacking) · **Related state:** [BeingInConflict](#BeingInConflict) + [Occupation](#Occupation)
 
<a id="Invasion"></a>
 
### Invasion
 
· Dutch: *Inval*
 
Armed forces enter an area uninvited.
 
*Dutch definition:* Gewapende troepen dringen ongevraagd een gebied binnen.
 
**Type:** Dynamic · **Parent class:** [Attacking](#Attacking) · **Related state:** [BeingInConflict](#BeingInConflict)
 
<a id="Killing"></a>
 
### Killing
 
· Dutch: *Doden*
 
Someone kills a person or animal.
 
*Dutch definition:* Iemand doodt een mens of dier.
 
**Type:** Dynamic · **Parent class:** [Attacking](#Attacking) · **Related state:** [BeingDead](#BeingDead)
 
<a id="Uprising"></a>
 
### Uprising
 
· Dutch: *Opstand*
 
People rise up against an authority.
 
*Dutch definition:* Mensen komen in opstand tegen het gezag.
 
**Type:** Dynamic · **Parent class:** [ViolentContest](#ViolentContest) · **Related state:** [Unrest](#Unrest)
 
<a id="Mutiny"></a>
 
### Mutiny
 
· Dutch: *Muiterij*
 
A group rises up against its superiors, especially on a ship or in an army.
 
*Dutch definition:* Een groep komt in opstand tegen de meerderen, veelal aan boord van een schip of in het leger.
 
**Type:** Dynamic · **Parent class:** [Uprising](#Uprising) · **Related state:** [Unrest](#Unrest)
 
<a id="BeingInConflict"></a>
 
### BeingInConflict

· Dutch: *Conflict*
 
Two people or groups are in conflict with each other.
 
*Dutch definition:* Twee personen of groepen zijn met elkaar in conflict.
 
**Type:** Static
 
<a id="Unrest"></a>
 
### Unrest
 
· Dutch: *Onrust*
 
Public order is disturbed or authority is resisted.
 
*Dutch definition:* De openbare orde wordt verstoord of er wordt verzet gepleegd tegen het gezag.
 
**Type:** Static
 
<a id="improvement-deterioration"></a>
 
## Improvement & deterioration
 
*Dutch: Verbetering en verslechtering*
 
Illness, injury, recovery and death of people or animals. Damage, destruction, shipwreck and repair of objects such as ships, buildings or crops, and other changes for the better or worse.
 
<a id="Damaging"></a>
 
### Damaging

· Dutch: *Beschadiging*
 
Something gets damaged.
 
*Dutch definition:* Iets raakt beschadigd.
 
**Type:** Dynamic · **Parent class:** [ScalarChange](#ScalarChange) · **Related state:** [BeingDamaged](#BeingDamaged) + [HavingInternalState-](#HavingInternalState-)
 
<a id="Repairing"></a>
 
### Repairing
 
· Dutch: *Reparatie*
 
Something is repaired so that it works or can be used again.
 
*Dutch definition:* Iets wordt gerepareerd zodat het weer werkt of gebruikt kan worden.
 
**Type:** Dynamic · **Parent class:** [ScalarChange](#ScalarChange) · **Related state:** [BeingDamaged](#BeingDamaged) + [HavingInternalState+](#HavingInternalState+)
 
<a id="Destroying"></a>
 
### Destroying

· Dutch: *Vernieling*
 
Something gets destroyed, for example by fire or demolition.
 
*Dutch definition:* Iets wordt vernield, bijvoorbeeld door brand of afbraak.
 
**Type:** Dynamic · **Parent class:** [InternalChange](#InternalChange) · **Related state:** [BeingDestroyed](#BeingDestroyed)
 
<a id="Sinking"></a>
 
### Sinking
 
· Dutch: *Zinken*
 
A ship sinks.
 
*Dutch definition:* Een schip zinkt.
 
**Type:** Dynamic · **Parent class:** none · **Related state:** [BeingDestroyed](#BeingDestroyed)
 
<a id="InternalChange"></a>
 
### InternalChange

· Dutch: *Verandering van toestand*
 
The condition or nature of someone or something changes.
 
*Dutch definition:* De toestand of aard van iemand of iets verandert.
 
**Type:** Dynamic · **Parent class:** none · **Related state:** none
 
<a id="ScalarChange"></a>
 
### ScalarChange

· Dutch: *Geleidelijke verandering*
 
Something becomes more or less of something, for example better or worse.
 
*Dutch definition:* Iets wordt meer of minder, bijvoorbeeld beter of slechter.
 
**Type:** Dynamic · **Parent class:** [InternalChange](#InternalChange) · **Related state:** none
 
<a id="QuantityChange"></a>
 
### QuantityChange

· Dutch: *Verandering in hoeveelheid of prijs*
 
An amount, price or value changes.
 
*Dutch definition:* Een hoeveelheid, prijs of waarde verandert.
 
**Type:** Dynamic · **Parent class:** [ScalarChange](#ScalarChange) · **Related state:** none
 
<a id="Increasing"></a>
 
### Increasing
 
· Dutch: *Toename*
 
An amount, price or value goes up.
 
*Dutch definition:* Een hoeveelheid, prijs of waarde stijgt.
 
**Type:** Dynamic · **Parent class:** [QuantityChange](#QuantityChange) · **Related state:** none
 
<a id="Decreasing"></a>
 
### Decreasing
 
· Dutch: *Afname*
 
An amount, price or value goes down.
 
*Dutch definition:* Een hoeveelheid, prijs of waarde daalt.
 
**Type:** Dynamic · **Parent class:** [QuantityChange](#QuantityChange) · **Related state:** none
 
<a id="FallingIll"></a>
 
### FallingIll

· Dutch: *Ziek of gewond raken*
 
A person or animal falls ill or gets injured.
 
*Dutch definition:* Een mens of dier wordt ziek of raakt gewond.
 
**Type:** Dynamic · **Parent class:** [ScalarChange](#ScalarChange) · **Related state:** [HavingAMedicalCondition](#HavingAMedicalCondition) + [HavingInternalState-](#HavingInternalState-)
 
<a id="Healing"></a>
 
### Healing

· Dutch: *Genezing*
 
A person or animal recovers from illness or injury.
 
*Dutch definition:* Een mens of dier herstelt van ziekte of verwonding.
 
**Type:** Dynamic · **Parent class:** [ScalarChange](#ScalarChange) · **Related state:** [HavingAMedicalCondition](#HavingAMedicalCondition) + [HavingInternalState+](#HavingInternalState+)
 
<a id="Dying"></a>
 
### Dying
 
· Dutch: *Overlijden*
 
A person or animal dies.
 
*Dutch definition:* Een mens of dier sterft.
 
**Type:** Dynamic · **Parent class:** [InternalChange](#InternalChange) · **Related state:** [BeingDead](#BeingDead)
 
<a id="BeingDamaged"></a>
 
### BeingDamaged

· Dutch: *Beschadigde staat*
 
Something is damaged.
 
*Dutch definition:* Iets is beschadigd.
 
**Type:** Static
 
<a id="BeingDestroyed"></a>
 
### BeingDestroyed

· Dutch: *Vernielde staat*
 
Something is destroyed.
 
*Dutch definition:* Iets is vernield.
 
**Type:** Static
 
<a id="HavingAMedicalCondition"></a>
 
### HavingAMedicalCondition

· Dutch: *Ziekte of letsel*
 
A person or animal suffers from an illness, injury or disability.
 
*Dutch definition:* Een mens of dier lijdt aan een ziekte, verwonding of handicap.
 
**Type:** Static
 
<a id="HavingInternalState+"></a>
 
### HavingInternalState+

· Dutch: *Verbeterde toestand*
 
Someone or something is in a better condition than before.
 
*Dutch definition:* Iemand of iets is in betere toestand dan voorheen.
 
**Type:** Static
 
<a id="HavingInternalState-"></a>
 
### HavingInternalState-

· Dutch: *Verslechterde toestand*
 
Someone or something is in a worse condition than before.
 
*Dutch definition:* Iemand of iets is in slechtere toestand dan voorheen.
 
**Type:** Static
 
<a id="BeingDead"></a>
 
### BeingDead

· Dutch: *Overleden zijn*
 
A person or animal is dead.
 
*Dutch definition:* Een mens of dier is dood.
 
**Type:** Static


<a id="figures"></a>
## Figures

![Tree diagram of the dynamic event classes, branching from DynamicEvent into SocialStatusChange, SocialInteraction, InternalChange and other classes. Coloured ellipses group the dynamic events that lead to the same static event, whose name is given in the same colour.](https://id.globalise.nl/hdl:20.500.14722/static/media/event-ontology-taxonomy-dynamic-events.png)
*Figure 1: Taxonomy of the dynamic events. Static events are shown in colour, with an ellipse around the dynamic events that lead to them. Underlined events are not in the Circumstantial Event Ontology (CEO).*

![Horizontal bar chart of the 20 most frequent event classes. Communication is the largest with 6.8 million annotations (13.2%), followed by Translocation (4.8 million), Being at a place (4.4 million), Giving and Getting (3.5 million each). Selling, in 20th place, has 0.55 million (1.1%).](https://id.globalise.nl/hdl:20.500.14722/static/media/event-ontology-top-20-event-classes.png)
*Figure 2: The 20 event classes recognised most often in the archive, with the number of event annotations for each. The remaining 55 event classes are not shown.*

![Horizontal bar chart of event annotations per category: Movement & transport 17.5 million (33.9%), Possession, trade, finances 13.1 million (25.3%), Communication & meetings 9.8 million (18.9%), Relations, employment, leadership 4.9 million (9.5%), Improvement & deterioration 3.2 million (6.1%), Conflict & violence 1.9 million (3.7%), Coercion, control, punishment 1.3 million (2.5%), and 9,855 uncategorised.](https://id.globalise.nl/hdl:20.500.14722/static/media/event-ontology-events-by-category.png)
*Figure 3: Number of event annotations in each of the seven categories.*
