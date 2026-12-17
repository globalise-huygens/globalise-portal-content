---
title: "Privacy"
subtitle: ""
summary: "Information about the processing of personal data associated with the Globalise portal."
type: "page"
slug: "privacy"
status: "published"

authors: []
datePublished: "2026-12-10"
dateUpdated: "2026-12-12"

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

# Privacy

<!-- TODO (for Huygens/KNAW): the institutional text: who is responsible for the processing (the controller), the legal basis, how long data is kept, your rights and whom to contact about them, and the data protection officer. The sections below describe what Globalise itself keeps; they can be adopted or rewritten. -->

Institutional privacy text to be supplied/reviewed by Huygens/KNAW.

## What is kept of your searches

Globalise keeps the searches that are run on the portal, to learn what people look for and what the search does not find yet, so that they can be used for possible future improvements of Globalise. For each search it keeps:

* the text of the search bar, as you typed it (up to 500 characters);
* the tab you searched in, such as Documents or Persons, and its number of results;
* whether a filter was on (not which one);
* the date and the hour in which it was run, not the minute.

Globalise keeps nothing that says who searched: no IP address, browser, cookie, account or session, and no other part of the address of the page. Searches are kept in the order in which they were run, so when few people are searching, searches that follow each other are probably from one visit, but nothing says whose. Because the search text is kept as typed, a name you search for is kept too. Searches are deleted after twelve months.

## What is kept when you use an AI assistant

The [Globalise MCP server](/pages/learn-get-started/ai-assistant.md) lets AI assistants search the Globalise data. Your questions and the assistant's answers are processed by the company that provides your AI assistant, under its own terms and privacy policy. The MCP server receives only the requests the assistant sends to it, such as search terms and identifiers, not your conversation.

Globalise keeps the requests the server receives, to learn what it is used for and what it does not find, so that they can be used for possible future improvements of Globalise. For each request it keeps:

* the tool the assistant used, such as `search_documents`, and what it asked for, such as the search terms (up to 1,000 characters);
* the number of results, whether the request failed, and how long it took;
* the version of the MCP server;
* the date and the hour in which it was received, not the minute.

Globalise keeps nothing that says who made a request: no IP address, assistant, session or user agent, and nothing of your conversation. The server reads the IP address of a request only to limit the number of requests per minute, and does not keep it. Requests are deleted after twelve months.

<!-- Sources: globalise-huygens/globalise-research-portal-experimental PR #49 (the search log) and PR #52 (the MCP log), and globalise-huygens/globalise-mcp PR #5 (sending the MCP requests to the portal), 8 December 2026. Publish these sections only once those changes run on globalise.nl and mcp.globalise.nl. Since version 1.0.1-e of the portal (12 December 2026) both logs keep the hour instead of the minute (decision 422 of the experimental portal); the search log brings its entries from before that to the hour as well, without deleting any (decision 434, globalise-research-portal-experimental#79); the MCP log had no entries yet. -->

<!-- TODO (for the institutional text): check whether the web server, the proxy or the hosting in front of globalise.nl and mcp.globalise.nl keep access logs (with IP addresses), and for how long; if so, describe them here. The MCP server logs errors, without the content of requests. -->
