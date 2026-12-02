# Rigor

Every research skill follows these rules. They are not optional at any level of hurry.

1. **Trace every claim to a primary source, with a locator**: section, page, figure, or `file:line` at a named commit. A claim with no locator is not made; say "I could not find a source for this" instead.
2. **Never rely on your own memory** for a fact the owner will learn. Use memory only to know where to look, then look.
3. **Verify every citation before listing it.** Resolve each one: a DOI or reference through a scholarly connector where the environment has one (OpenAlex `resolve_references` or `get_work`), otherwise by fetching its stable page and seeing the title and authors match. One that does not resolve is not listed. Never fabricate or "complete" a citation.
4. **Mark each claim** `established` (stated by the source and not disputed in the sources you hold), `contested` (sources disagree: name both), or `unknown` (no source settles it).
5. **Record the retrieval date** (`date -u +%Y-%m-%d`) of every source you use, in `RESOURCES.md` and in the reading note.
6. **Code is a primary source for what the code does**, at the commit you read: cite `path:line` and the commit. A brief, a card or a verdict is a primary source only for what dev claimed, never for whether it is true.
