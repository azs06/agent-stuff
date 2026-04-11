# Export Checks

## ATS-Safe Defaults

- single column
- conservative spacing
- readable section headings
- no emoji
- no tables unless the user explicitly wants them
- no decorative sidebars

## Export Order

1. Tailor markdown first.
2. Render `.docx` and `.html` when `pandoc` is available.
3. Print `.pdf` from HTML when browser print tooling is available.
4. Verify page count and extractable text when PDF utilities are available.

## Verification Commands

Typical checks:

```bash
pdfinfo ./resume-target.pdf
pdftotext ./resume-target.pdf -
```

Use them only when the tools exist. If they do not, say so explicitly.

## Common Failure Modes

- the resume variant includes internal notes or evidence snippets
- export filenames do not share the same basename
- PDF text extraction is broken because the print path rasterized content
- styling pushes the resume beyond one page unintentionally
