# Sitemap

The navigation structure of the Globalise research portal. Each page links to its source file; IDs refer to the production plan in [CONTENT.md](CONTENT.md).

The navigation bar has one level and appears on every page of the portal, including Search, the Catalogue and the viewer:

```text
[Logo]  Search   Catalogue   Thesaurus   |   Learn & get started   Research responsibly   About Globalise   [Search this website]
```

The logo leads to Home. Search, Catalogue and Thesaurus open those parts of the portal application; the manifest viewer is reached from them, not from the bar. Each of the three sections leads to its landing page, which links to the pages in it; there are no drop-down menus. If the full labels do not fit, the bar uses "Learn" and "About". On a narrow screen the items move into a menu.

The footer depends on the page:

* **Home and content pages:** a sitemap footer, with the pages of Learn & get started, Research responsibly and About Globalise, and the footer pages.
* **Search, the Catalogue, the Thesaurus and entity and concept cards:** one line:

  ```text
  Globalise 2026 · Contact · Accessibility · Privacy · Cookies · Disclaimer · Colophon · Release notes
  ```

* **Manifest viewer:** no footer.

The navigation was agreed in [globalise-research-portal#311](https://github.com/globalise-huygens/globalise-research-portal/issues/311).

## Overview

```text
Home

Search · Catalogue · Thesaurus (portal application)

Learn & get started
├── Research guides
├── Searching & browsing
│   ├── Searching
│   ├── Filters & facets
│   ├── Browsing
│   └── Understanding results
├── Using Globalise with an AI assistant
├── Research workflow
├── Citation guide
├── Licences & reuse
└── Resources
    ├── Bibliography
    ├── Related projects & databases
    └── Videos

Research responsibly
├── Ethics & colonial context
│   ├── Ethics policy
│   ├── Colonial context
│   ├── Bias & limitations
│   └── Responsible use
├── Guide to the VOC archives
└── Data & documentation
    ├── What's in the data
    ├── How the data was produced
    ├── Reference data & entity linking
    ├── Data model & ontologies
    ├── Event ontology
    ├── Technical documentation
    └── Accessing the data

About Globalise
├── What is Globalise?
├── Ambitions
├── Position
├── Methods
├── Outputs
├── Team & partners
└── Archive (project documents and blog posts)

Footer
Contact · Accessibility · Privacy · Cookies · Disclaimer · Colophon · Release notes
```

## Pages and files

### Home

* [Home](pages/home.md) (HOME-01)

### Learn & get started

* [Learn & get started](pages/learn-get-started/index.md) (LEARN-01)
  * [Research guides](pages/explore/research-guides/README.md) (GUIDE-01), with one page per guide (GUIDE-02). The files stay in `pages/explore/research-guides/`.
  * [Searching & browsing](pages/learn-get-started/searching-browsing/index.md) (LEARN-02)
    * [Searching](pages/learn-get-started/searching-browsing/searching.md) (LEARN-03)
    * [Filters & facets](pages/learn-get-started/searching-browsing/facets.md) (LEARN-04)
    * [Browsing](pages/learn-get-started/searching-browsing/browsing.md) (LEARN-05)
    * [Understanding results](pages/learn-get-started/searching-browsing/results.md) (LEARN-06)
  * [Using Globalise with an AI assistant](pages/learn-get-started/ai-assistant.md) (LEARN-07)
  * [Research workflow](pages/learn-get-started/research-workflow.md) (LEARN-08)
  * [Citation guide](pages/learn-get-started/citation.md) (LEARN-09)
  * [Licences & reuse](pages/learn-get-started/licences.md) (LEARN-10)
  * [Resources](pages/learn-get-started/resources/index.md) (RES-01)
    * [Bibliography](pages/learn-get-started/resources/bibliography.md) (RES-02)
    * [Related projects & databases](pages/learn-get-started/resources/related-projects.md) (RES-03)
    * [Videos](pages/learn-get-started/resources/videos.md) (RES-04)

### Research responsibly

* [Research responsibly](pages/research-responsibly/index.md) (RR-01)
  * [Ethics & colonial context](pages/research-responsibly/ethics/index.md) (ETHICS-01)
    * [Ethics policy](pages/research-responsibly/ethics/policy.md) (ETHICS-02)
    * [Colonial context](pages/research-responsibly/ethics/colonial-context.md) (ETHICS-03)
    * [Bias & limitations](pages/research-responsibly/ethics/bias-and-limitations.md) (ETHICS-04)
    * [Responsible use](pages/research-responsibly/ethics/responsible-use.md) (ETHICS-05)
  * [Guide to the VOC archives](pages/research-responsibly/voc-archives-guide.md) (RR-02)
  * [Data & documentation](pages/research-responsibly/data/index.md) (DATA-01)
    * [What's in the data](pages/research-responsibly/data/overview.md) (DATA-02)
    * [How the data was produced](pages/research-responsibly/data/production.md) (DATA-03)
    * [Reference data & entity linking](pages/research-responsibly/data/reference-data.md) (DATA-04)
    * [Data model & ontologies](pages/research-responsibly/data/data-model.md) (DATA-05)
    * [Event ontology](pages/research-responsibly/data/event-ontology.md) (DATA-08)
    * [Technical documentation](pages/research-responsibly/data/technical-documentation.md) (DATA-06)
    * [Accessing the data](pages/research-responsibly/data/access.md) (DATA-07)

### About Globalise

* [About Globalise](pages/about/index.md) (ABOUT-01)
  * [What is Globalise?](pages/about/what-is-globalise.md) (ABOUT-02)
  * [Ambitions](pages/about/ambitions.md) (ABOUT-03)
  * [Position](pages/about/position.md) (ABOUT-08)
  * [Methods](pages/about/methods.md) (ABOUT-06)
  * [Outputs](pages/about/outputs.md) (ABOUT-07)
  * [Team & partners](pages/about/team.md) (ABOUT-04)
  * [Archive](pages/about/archive/index.md) (ABOUT-05), with the archived project documents and blog posts (ARCH-01 to ARCH-29)

### Footer

* [Contact & feedback](pages/footer/contact.md) (FOOTER-01)
* [Release notes](pages/footer/release-notes.md) (FOOTER-02)
* [Privacy](pages/footer/privacy.md) (FOOTER-03)
* [Cookies](pages/footer/cookies.md) (FOOTER-04)
* [Accessibility statement](pages/footer/accessibility.md) (FOOTER-05)
* [Disclaimer](pages/footer/disclaimer.md) (FOOTER-06)
* [Colophon](pages/footer/colophon.md) (FOOTER-07)

## URLs

Folder names determine where a source file lives, not necessarily its final URL. Navigation labels may change, so keep URLs short and topic-based (for example `/ethics/policy` or `/data/overview`) so that renaming a navigation item does not break links.
