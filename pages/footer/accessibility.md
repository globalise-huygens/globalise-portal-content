---
title: "Accessibility statement"
subtitle: ""
summary: "How accessible the Globalise portal is, which parts do not yet work for everyone, and how to report a problem."
type: "page"
slug: "accessibility"
status: "draft"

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

# Accessibility statement

<!-- TODO (Huygens/KNAW): the Huygens Institute is bound by the Besluit digitale toegankelijkheid overheid, as its own statement says (https://www.huygens.knaw.nl/toegankelijkheidsverklaring). That statement covers www.huygens.knaw.nl only, so Globalise probably needs its own statement in the model of the Dutch government, made with the form on toegankelijkheidsverklaring.nl, signed by the director and placed in the register, with its label on this page. This page is the readable version for users. Decide: the status (without an audit by an independent party this is C, "first measures taken", which counts for six months), who signs, and the dates. -->

The Huygens Institute wants everyone to be able to use Globalise, including people who use a screen reader, a keyboard instead of a mouse, magnification or speech recognition. This statement explains how far the portal meets that aim, which parts do not yet work for everyone, and what you can do if you run into a problem.

The statement applies to the Globalise portal at [globalise.nl](https://globalise.nl): the content pages, the search, the document viewer, the object cards, the catalogue, the thesaurus and the world map. <!-- TODO: confirm the domain(s), e.g. also id.globalise.nl for object pages. The MCP server has no pages of its own and is not covered. -->

## The standard

The aim is to meet the [Web Content Accessibility Guidelines (WCAG) 2.1](https://www.w3.org/TR/WCAG21/) at levels A and AA. This is the standard that Dutch public bodies are required to meet. Where it was easy to do so, the portal also follows the newer WCAG 2.2.

## Status

Globalise **partly meets** this standard. The portal has not yet been examined by an independent accessibility auditor. This statement is based on the checks described under [How this statement was made](#how-this-statement-was-made).

The Globalise project ended in December 2026. The Huygens Institute maintains the portal, but it will not receive major updates. The problems listed below have been passed on to the developers; we cannot promise when, or whether, each one will be solved. <!-- TODO (Huygens/KNAW): add a date or plan for the fixes if there is one; the model statement asks for it. -->

## What works

* All pages can be used with a keyboard alone, apart from the world map (see below). A visible ring shows where you are on the page.
* Every page has a main section, and most pages have a heading that says what they are about. Screen readers can use these to move around the page.
* The pages adapt to a narrow screen and to zooming in: at 400% magnification, nothing needs to be scrolled sideways.
* The search keeps its marks for what is selected in the high-contrast modes of Windows and other systems.
* In the search, results, messages and errors are announced to screen readers when they appear, and every control has a name. The search page scores 100 out of 100 for accessibility in Google Lighthouse, on a desktop and on a phone. See [Searching](/pages/learn-get-started/searching-browsing/searching.md) for the keys you can use.
* The scans of the archive can be zoomed and moved with the keyboard once the scan has focus (the + and − keys, and the arrow keys).

## Known problems

### Throughout the portal

* Most pages have the same title, "Globalise", in the browser tab. When several pages are open, or when you use the history of your browser, you cannot tell them apart by their title.
* There is no link to skip the menu at the top of the page. Keyboard users pass the seven links of the menu on every page.
* On the home page, the small label "Research guide" has too little contrast with its background.

### Documents and the viewer

* The transcriptions are early modern Dutch, but the page does not tell the browser so. A screen reader therefore reads them with English pronunciation. You can switch the language of your screen reader by hand.
* The scans themselves are images of handwriting. Their text alternative is the transcription, which was made automatically and contains errors. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md).
* The labels of the information about a document (such as the inventory number and the date) have too little contrast. On a phone, so does the scan number.
* The marked words in a transcription (such as names of places and persons) are small targets to tap or click.
* With the keyboard, you pass the table of contents of the whole inventory before you reach the text of the document. In a large inventory this can be dozens of steps.
* When you open a document from a search result, or go back to the search, the keyboard focus is at the top of the page rather than on the document or the result.
* The page of a document has no main heading, and the field for searching the inventories has no visible label.
* At high magnification on a small screen, the toolbars of the viewer leave little room for the text, and the names of the views overlap.

### The search

* A part of a query that the search has recognised (a "pill") can be opened with Alt + ↓, but screen readers are not told this.
* The short descriptions that appear when you point at a value in a filter can only be opened with a mouse. With the keyboard or on a touch screen, open the full description from a result instead.
* Each bar of the date chart is a separate stop for the Tab key, which makes it slow to pass with the keyboard.
* After you press "Try again" following an error, the keyboard focus returns to the top of the page.

### Object cards

* The pages for persons, places, concepts and other objects have no main heading.
* The tags on these pages are small targets to tap or click.

### The world map

* The world map can only be used with a mouse or by touch, and it has no text alternative. To find places and the documents that mention them, use the Places tab of the [search](/search) instead.

### Content pages

* Many images in the archived blog posts have no text alternative. These posts are kept as they were published during the project. New pages give every meaningful image a description.

<!-- TODO: videos. The home page and some posts embed videos; check that they have captions and, where the picture carries information, a description. Not checked for this draft. -->

## Other ways to get the data

If part of the portal does not work for you, the data behind it can also be reached in other ways:

* The transcriptions, annotations and reference data can be downloaded as open data. See [Accessing the data](/pages/research-responsibly/data/access.md).
* You can search the archives in plain language through an AI assistant connected to the Globalise MCP server. See [Using Globalise with an AI assistant](/pages/learn-get-started/ai-assistant.md).

## Reporting a problem

If you cannot use part of Globalise, or find a problem that is not listed here, please email [info@huygens.knaw.nl](mailto:info@huygens.knaw.nl) with "Globalise accessibility" in the subject line.

Please describe:

* what you were trying to do;
* where it went wrong, with the address (URL) of the page;
* which browser and, where relevant, which assistive technology you used (for example a screen reader or magnifier).

You will receive a confirmation of receipt within 5 working days, and an answer within 3 weeks. If you need information from the portal that you cannot reach because of an accessibility problem, we will help you find another way to get it.

<!-- TODO (Huygens/KNAW): confirm that info@huygens.knaw.nl and these response times (taken from the Huygens Institute's own statement) also apply to Globalise, and who in the institute handles these messages now that the project team is gone. -->

## If you are not satisfied with the answer

If you are not satisfied with how your report was handled, you can make a complaint to the Huygens Institute. <!-- TODO: link the complaints procedure of the Huygens Institute / KNAW. --> If that does not resolve it, you can turn to the [Nationale ombudsman](https://www.nationaleombudsman.nl/). <!-- TODO: confirm against the current model statement of digitoegankelijk.nl. -->

## How this statement was made

This statement was drawn up on 8 December 2026, on the basis of checks carried out between 4 and 8 December 2026:

* automated tests with Google Lighthouse and axe-core on the home page, content pages, the search, documents in the viewer, object cards, the catalogue, the thesaurus and the world map, at desktop and phone width;
* a check of each part with the keyboard alone, and at 400% magnification;
* for the search, two rounds of review of the keyboard use, the contrast, the high-contrast modes, and what screen readers are told.

Not yet checked: the portal with real screen readers (such as NVDA, JAWS and VoiceOver), in Safari and Firefox, and on real phones. These checks are not an audit by an independent party.

This statement will be reviewed when the portal changes, and at least once a year. <!-- TODO: date of the next review. -->
