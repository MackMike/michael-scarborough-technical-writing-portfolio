# Reading List API Documentation

**Type:** Developer documentation · **Audience:** Developers integrating a REST API · **Tools:** OpenAPI 3.1, Redocly CLI, Prism, Markdown, MkDocs

**Origin:** A fictional API I designed and documented for this portfolio. It was my first API documentation project.

[Read the API docs](reading-list-api/index.md){ .md-button .md-button--primary } [View the OpenAPI specification](https://github.com/MackMike/michael-scarborough-technical-writing-portfolio/blob/main/docs/projects/reading-list-api/reading-list-api.yaml){ .md-button }

## Context

Developers judge an API by how quickly they can make a first successful request, and by whether an error tells them what to fix. The Reading List API is a small REST API for cataloging books and tracking reading status, with three operations, API key authentication, and standardized errors.

## Constraints

The API has no real backend. To make every example runnable, I used a Prism mock server built from the specification, but a mock behaves differently from a real server: it accepts any API key, returns fixed responses, and stores nothing. A generator can turn a specification into a reference page, but it can't decide what a field description should say or what a new developer needs first.

## Decisions

The OpenAPI 3.1 specification is the single source of truth. It generates the reference, and I wrote the quickstart, authentication, and error guides by hand. Errors use the Problem Details standard (RFC 9457), extended with an `errors` array that names each invalid field. I tested every curl, JavaScript, and Python example against the mock server and documented where its behavior differs from a real API. A build script lints the specification, regenerates the reference, and builds the site.

## Result

A developer can go from nothing to a working request in about five minutes. The specification, reference, and guides stay consistent because they're built from the same source.
