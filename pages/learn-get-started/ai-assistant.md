---
title: "Using Globalise with an AI assistant"
subtitle: ""
summary: "How to connect an AI assistant to the Globalise MCP server, what you can ask it, and how to check its answers."
type: "tutorial"
slug: "ai-assistant"
status: "published"

authors: []
datePublished: "2026-12-10"
dateUpdated: "2026-12-18"

featured: false

hero:
  src: ""
  alt: ""
  caption: ""
  credit: ""
  source: ""
  licence: ""

related: ["accessing-the-data", "bias-and-limitations", "citation-guide"]
---

# Using Globalise with an AI assistant

<!-- Sources: README and source code of https://github.com/globalise-huygens/globalise-mcp (version 1.0.0, retrieved 2026-12-13), in particular src/knowledge.ts (the documentation the server gives the assistant), src/server.ts and the tool definitions; test queries against https://mcp.globalise.nl/mcp (version 1.0.0, index annotated-documents.2026.12.10), 2026-12-13. Technical details such as the transport and rate limits are on the Accessing the data page; this page is for users without a technical background. -->

You can ask an AI assistant, such as Claude or ChatGPT, to search the Globalise data for you. You ask a question in your own words; the assistant searches the transcriptions and reference data, reads the documents and checks the scans, and reports what it found, with links to the pages it used.

This can save time, especially when you are exploring a subject or need to try many spellings. But an AI assistant adds its own layer of interpretation, and it makes mistakes. Treat its answers as leads to check, not as findings.

## What the MCP server is

An AI assistant does not know the archives of the Dutch East India Company (VOC). Without help, it answers from what it picked up during training, which may be incomplete, outdated or wrong. The **Globalise MCP server** lets it look things up in the Globalise data instead. MCP (Model Context Protocol) is an open standard for connecting AI assistants to external sources of information.

Once connected, the assistant can:

* search the transcriptions in the same way as the [search page](/pages/learn-get-started/searching-browsing/searching.md) of the portal: by words, phrases and words near each other, by the people, places, ships, organisations and polities the text is linked to, by occupations, commodities and other concepts, by events, and by date, place of writing, language, inventory number and document type;
* search the English machine translations of the documents;
* limit a search to a region, and show on a map which places the documents it found mention;
* read a whole document, with what its text is linked to, and the English machine translation of its pages;
* look at a single scan: its transcription, its translation, its annotations and the image itself, including a close-up of a quoted passage;
* look up people, places, ships, organisations, polities and concepts in the reference data, with the definition of each concept and its source; browse the thesaurus; see which places lie within or near a place; and count person records by occupation, place or decade;
* count documents and mentions, and compare them with the size of the corpus in each decade, place of writing, language or document type.

This is the same data that you see on the portal, with the same limitations: transcriptions, annotations and translations made by computer models, and an archive written from the perspective of the VOC. The server only reads data; it cannot change anything. You do not need an account.

Every search the assistant makes comes with a link that runs the same search on the portal, so you can repeat it and look at the results yourself. Every person, place, ship, concept or other record comes with a link to its page on the portal, and every document and scan with a link to the viewer.

Before it starts searching, the assistant receives background information from the server on how the data is organised, how to search it and what its limitations are, with links to the pages on this website that explain them. The server also instructs the assistant to say how certain each finding is, to keep what it knows from its own training apart from what the archives say, to describe how it searched, and to include a content warning about the harmful language in the archives. Whether and how well the assistant follows these instructions depends on the assistant.

## Connecting an AI assistant

Your assistant must support adding an MCP server, often called a *custom connector*, *custom app* or *remote MCP server*. You add it once, with the address of the Globalise MCP server:

`https://mcp.globalise.nl/mcp`

No login is needed. Below are the steps for four common assistants. Menus change often; if yours look different, follow the link to the assistant's own help page.

### Claude

Available on all plans; on the Free plan you can add one custom connector. On a Team or Enterprise plan, an owner adds the connector for the organisation first.

1. Go to **Customize** › **Connectors**, click **+ Add** and choose **Add custom connector**.
2. Enter the address above and click **Continue**.
3. Check the name, choose **No sign-in** as the sign-in method, and click **Add**.
4. In a conversation, click **+** › **Connectors** and switch Globalise on.

More information: [Getting started with custom connectors](https://support.claude.com/en/articles/11175166-getting-started-with-custom-connectors-using-remote-mcp) (Claude Help Center).

### ChatGPT

Available on ChatGPT Business, Enterprise and Edu, on the web only. In a workspace, an admin may have to allow it or add the server for everyone.

1. Go to **Plugins** (chatgpt.com/plugins), click **+** and choose **Add custom MCP server**.
2. Enter a name, such as *Globalise*, and the address above as **Server URL**.
3. Choose **No authentication**, confirm the warning with **I understand and want to continue**, and click **Create as a plugin**.
4. In a new conversation, type **@** and choose Globalise.

More information: [Connecting custom MCP servers in ChatGPT](https://help.openai.com/en/articles/12584461-developer-mode-apps-and-full-mcp-connectors-in-chatgpt-beta) (OpenAI Help Center).

### Gemini

Available in the Gemini web app for users in the United States aged 18 or over, with a personal Google account and Gemini Apps activity (history) switched on. Once added, it also works in the Gemini mobile app.

1. At gemini.google.com, open **Settings** › **Connected Apps**.
2. Under **Custom apps**, click **Add a custom app** and enter the address above.
3. Click **Next** and follow the steps on screen.
4. In a conversation, type **@** and choose Globalise.

More information: [Connect & manage custom apps for Gemini Apps](https://support.google.com/gemini/answer/17209137) (Gemini Apps Help).

### Mistral Le Chat

Available on the Free and Pro plans, where the account owner can add connectors. In an organisation, only an administrator can add one.

1. In the side panel, click **Context** › **Connectors**.
2. Click **+ Add Connector** and choose **Custom MCP Connector**.
3. Enter the address above as the server. The name is filled in automatically. As a description you can enter, for example: *5 million handwritten pages from the archives of the Dutch East India Company (VOC), written between 1605 and 1794.*
4. Click **Connect**.

More information: [MCP Connectors](https://docs.mistral.ai/le-chat/knowledge-integrations/connectors/mcp-connectors) (Mistral documentation).

<!-- Steps checked 2026-12-13 against the help pages linked above (Claude: "Updated over a week ago"; OpenAI: "Updated yesterday"; Google: no date). Not confirmed: whether ChatGPT Plus/Pro/Free can add custom MCP servers (the OpenAI help names Business, Enterprise and Edu only); whether the Gemini app accepts a server without login (its help page does not say), and which Gemini plans have custom apps. Mistral: steps from a colleague's test in the Dutch interface (Context › Connectoren › Nieuw connector › Aangepaste connector toevoegen), 2026-12-15; English labels and plan information from the Mistral documentation linked above (no date shown), which does not name Le Chat and does not say how to switch a connector on in a conversation. Not confirmed: the exact English labels, and how Team and Enterprise plans handle custom connectors. Test each with https://mcp.globalise.nl/mcp before publication. Address checked 2026-12-13: https://mcp.globalise.nl/healthz answers with version 1.0.0. -->

<!-- TODO: add screenshots (from a neutral test account, cropped to the dialog) once the steps are tested. -->

If your assistant offers prompts, choose **Research a question in the VOC archives**. It asks for your question and instructs the assistant to work step by step: check the evidence on the scans, cite every claim, and end with the limitations that apply.

Developers who want to run the server on their own computer can find instructions under [Accessing the data](/pages/research-responsibly/data/access.md#mcp-server).

## What you can ask

You can ask in English or another language. The archive is written in early modern Dutch, with many spellings for the same word; a good assistant translates your terms into period spellings and tries several variants. It can also search the English machine translations, but a hit there is a lead to the Dutch text, not a reading of it. Ask it to show which searches it used.

Questions that work well:

* **Finding documents.** *Find letters written from Ceylon in the 1650s that mention cinnamon.* *Which documents in inventory 1056 were written in Japan?*
* **Looking something up.** *Which places are called Coromandel in the Globalise place data?* *What does the reference data say about the ship Wapen van Hoorn?* (There are several ships of that name; a good answer says so.)
* **Reading a document.** *Summarise document NL-HaNA_1.04.02_1056_0251-0253 and list the people mentioned.*
* **Patterns over time.** *How often are enslaved people mentioned in documents from the Cape per decade, relative to the number of documents from the Cape?*
* **Places and regions.** *Show on a map which places are mentioned in letters written from Ceylon in the 1650s.* *Find documents that mention an earthquake near Ambon.*
* **Checking a passage.** *Show me the passage on the scan where this letter mentions pepper prices.*

<!-- Examples checked 2026-12-13 against index annotated-documents.2026.12.10: NL-HaNA_1.04.02_1056_0251-0253 is a letter of Jacques Specx from Firando (Japan), 27 October 1611; inventory 1056 has two documents written in Japan; the reference data has 20 ships named Wapen van Hoorn. -->

### Two choices to make

For some searches the assistant should ask you how to search, because the choice changes what it finds.

**A person, place or ship: by its links only, or by its names as well.** When you ask about a particular person, place, ship, organisation or polity, the assistant can search for the mentions that Globalise has linked to that record, in whatever spelling. This is precise, but the links were made by a computer model: it misses mentions that were not linked and includes some that were linked wrongly. The assistant can also search for the names of the record. That finds mentions that were not linked, but also other people, places or ships with the same name. On 12 December 2026, for example, 72,306 documents had a mention linked to Java, and 79,357 were found when its names were searched as well. Polities are rarely linked, and 195 of the 270 organisations not at all, so for them the names matter most. The server gives the assistant the number of documents for both ways and tells it to ask you which you want. See also [By name or as one known record](/pages/learn-get-started/searching-browsing/searching.md#by-name-or-as-one-known-record).

**Words: as written, or with their spelling variants.** The assistant searches words as written, unless you or it asks for their spelling variants, which come from the same [query expansion](/pages/learn-get-started/searching-browsing/searching.md#spelling-variants-and-query-expansion) as on the search page. Variants can find many more documents, and some of the variants are different words. The answer should say which of the two was used.

What it cannot do well:

* answer questions about anything outside the Globalise corpus. If the assistant goes beyond what it found, for instance with background from its own training, ask it to say so;
* prove that something is *not* in the archive. A search that finds nothing may have missed spellings or misread text;
* read pages in non-Latin scripts, such as Chinese or Persian, which the text recognition could not read;
* give reliable translations. The assistant can read the English machine translations shown in the Globalise viewer, and it also translates and summarises on its own. Neither has been checked (see [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md#translation)). Ask it to quote the Dutch transcription;
* give a complete picture of very long documents. For a document of 300 scans or more, a search lists the document but does not count its mentions and places, and the record of a few of the longest documents is too large for the server to read. The answer should say when something was left out.

## Checking the answers

AI assistants make mistakes. They can misread or misquote a transcription, mix up documents, count the wrong thing, overstate what the sources say, and occasionally invent quotations or sources. On top of that, everything they find carries the limitations of the Globalise data itself. See [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md).

To check an answer:

* **Follow the links.** Every document and scan the server returns comes with an identifier and a link to the viewer, and every record with a link to its page on the portal. Ask for them if the assistant leaves them out, and be wary of any claim that has none.
* **Check the scan.** Transcriptions contain errors, and the assistant's reading of them may too. Open the scan and check quotations, names, numbers and dates yourself.
* **Read the context.** A search result is a small piece of a larger document. Open the document and read the surrounding pages before drawing conclusions. See [Responsible use](/pages/research-responsibly/ethics/responsible-use.md).
* **Read the research strategy.** The server asks the assistant to end each answer with a *Research strategy*: the tools it used and why, the exact searches, including those that found nothing, and for each search a link that runs it on the portal. Open those links to see the results yourself, and try other spellings: results depend on the spellings tried. The answer should also say what a link leaves out, such as a region, which the search page does not have.
* **Ask how certain it is.** The assistant should say for each finding whether it checked it on the scan, read it only in the transcription or a snippet, counted it, or concluded it itself. Ask if it does not.
* **Check what was counted.** Did the assistant count documents or mentions? Raw numbers mostly reflect how much of the archive survives for a period or place; ask for figures relative to the size of the corpus. A single long register or list can dominate a count of mentions.
* **Separate source from interpretation.** Ask the assistant to keep what the documents say apart from its own conclusions. Entities and events are recognised by computer models; do not treat a label such as *Attack* or *Name of Person* as an established fact.

## Citing what you found

Cite the documents and scans, not the conversation. Each answer from the server includes the identifiers of documents and scans and the version of the search index it used, such as `annotated-documents.2026.12.10`; note these down, because the index is updated from time to time. If an AI assistant played a substantial part in your research, say so, and describe how you used it. See the [Citation guide](/pages/learn-get-started/citation.md).

## Privacy

Your questions and the assistant's answers are processed by the company that provides your AI assistant, under its own terms and privacy policy. The Globalise MCP server receives only the requests the assistant sends to it, such as search terms and identifiers, not your conversation. If the assistant asks for spelling variants, the server sends the words of the search to the Globalise query expansion service. The images of the scans come from the image server of the Nationaal Archief; when your assistant shows a scan in the conversation, your app loads it from there.

Globalise keeps these requests for twelve months, to learn what the server is used for and what it does not find, so that they can be used for possible future improvements: the tool, what was asked for (such as the search terms), the number of results and the hour (not the minute). It keeps nothing that says who made a request. See the [privacy statement](/pages/footer/privacy.md#what-is-kept-when-you-use-an-ai-assistant).

<!-- Source: globalise-huygens/globalise-mcp PR #5 and globalise-huygens/globalise-research-portal-experimental PR #52, 8 December 2026. Publish only once they run on mcp.globalise.nl and globalise.nl. -->

## Further information

* [Accessing the data](/pages/research-responsibly/data/access.md#mcp-server): technical details of the MCP server
* [Bias & limitations](/pages/research-responsibly/ethics/bias-and-limitations.md)
* [How the data was produced](/pages/research-responsibly/data/production.md)
* [Model Context Protocol](https://modelcontextprotocol.io)
