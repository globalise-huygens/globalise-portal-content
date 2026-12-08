---
title: "Cookies"
subtitle: ""
summary: "Which cookies and other browser storage the Globalise portal uses, and which other services your browser contacts."
type: "page"
slug: "cookies"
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

# Cookies

<!-- TODO (Huygens/KNAW): review this text. It describes what the portal did on 8 December 2026, checked in the code and by visiting every part of globalise.nl in a browser. If analytics (for example Matomo) are added later, this page needs a new section, and possibly a consent banner. -->

Globalise does not use cookies to follow you, to collect statistics or to show advertisements. Globalise itself sets no cookies at all. That is why you are not asked for permission when you visit the portal.

A cookie is a small text file that a website stores in your browser. This page lists the cookie that another service sets while you use Globalise, the one setting that Globalise stores in your browser, and the other services your browser contacts to show the portal.

## A cookie of the Nationaal Archief

The scans of the archive are loaded from the image server of the [Nationaal Archief](https://www.nationaalarchief.nl/) (`service.archief.nl`), which keeps the original documents. When you open a scan, this server sets one cookie.

| Name | Set by | Purpose | Kept |
| --- | --- | --- | --- |
| A random series of letters and numbers | service.archief.nl | Technical: it lets the server handle your requests | Until you close your browser |

The cookie contains no information about you, and Globalise cannot read it. If your browser blocks cookies of other websites (as Safari and Firefox do by default), the scans still load. See the [privacy statement of the Nationaal Archief](https://www.nationaalarchief.nl/privacyverklaring-nationaal-archief) for how it handles this cookie.

<!-- TODO: confirm the purpose of this cookie with the Nationaal Archief (it looks like a cookie of its load balancer: HttpOnly, Secure, SameSite=None, no expiry date). Its privacy statement is in Dutch; it may have no English version. -->

## A setting stored in your browser

The document viewer remembers how you last read a document, so that the next document opens in the same way. It stores this in your browser (in its "local storage"), under the name `settings`:

* the view of the text: diplomatic, line by line, or the translation;
* the size of the text;
* how the screen is divided between the scan and the text, and on a phone, which part you last looked at.

This setting stays on your device and is not sent to Globalise or to anyone else. It is kept until you clear the data of the website in your browser. The viewer then opens in its standard view again.

## Other services your browser contacts

To show the portal, your browser also fetches files and data from other services. None of them set cookies through Globalise, but, as with any website, each of them receives the address (IP address) of your device and information about your browser when it is contacted.

| Service | What for |
| --- | --- |
| Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`) | The typefaces of the portal |
| SURF object store (`objectstore.surf.nl`) | Data of the documents and the catalogue |
| Nationaal Archief (`service.archief.nl`) | The scans (see above) |
| Getty Vocabularies (`vocab.getty.edu`) | Names of terms from the Getty vocabularies, on the pages of persons, places and other objects |
| GeoNames (`sws.geonames.org`, `www.geonames.org`) | Information about places, on the pages of objects and in the search |
| Zotero (`www.zotero.org`) | The sources of information about a person or another object |
| W3ID (`w3id.org`) | Names of the types of events in the Globalise data model |

<!-- TODO: Google Fonts. Loading fonts from Google gives Google the IP addresses of visitors; several Dutch and European public bodies host fonts themselves for this reason. Consider serving the fonts from globalise.nl (a change in packages/design), after which the row can go. Also describe these services in the privacy statement. -->

See the [privacy statement](/pages/footer/privacy.md) for how personal data related to Globalise is processed.

## Removing cookies and stored settings

You can remove cookies and stored data, and block them, in the settings of your browser. Globalise keeps working if you do. Only the viewer forgets your preferred view.

## Changes

This page was last checked on 8 December 2026. It will be updated if the portal starts to use cookies or other browser storage in a different way.
