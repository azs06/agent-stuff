---
name: resume-tailor
description: Use when tailoring resume variants, cover letters, or ATS-ready resume exports for a specific job title or job description. Best for recurring resume updates where a canonical master resume and evidence file exist and you need new role-specific resume and cover-letter markdown, docx, and pdf outputs without inventing unsupported claims.
---

# Resume Tailor

Use this skill when the user wants repeated resume customization by title, stack, level, or job description.

Default output is an ATS-first one-page variant unless the user asks for a different format.

## Default Operating Model

1. Open Codex at `~/code`
2. Use the `resume-tailor` skill as the entrypoint
3. Let the skill call `career-agent` for sync, tailoring, export, and ATS checks
4. Use direct `career-agent` CLI commands only when you want lower-level control

Why this is the default:

- the canonical resume files live under `my-resume/generated/`
- the tracked skill lives under `agent-stuff/skills/resume-tailor/`
- relevant evidence can live across multiple repos under `~/code`
- `career-agent` is the execution layer, but the skill is the better day-to-day interface

## Quick Start

1. Look for a canonical source set first:
   - `my-resume/generated/resume-master.md`
   - `my-resume/generated/resume-evidence.md`
   - `my-resume/generated/resume.css`
2. If those files exist, treat them as the source of truth.
3. If the user gives only a title, create a new variant by retargeting the master resume.
4. If the user gives a full job description or job URL, prefer the deeper validation path using `career-agent/` when that project and `OPENAI_API_KEY` are available.
5. If `career-agent/` is present, prefer `resume sync-canonical` before deeper tailoring so canonical evidence is loaded from:
   - `my-resume/generated/resume-master.md`
   - `my-resume/generated/resume-evidence.md`
6. For the smoothest deep path, prefer the one-shot command `resume tailor-export`. It exports both the tailored resume bundle and the cover-letter bundle.
7. For the easiest repeated local use inside `career-agent/`, prefer:
   - `bun run resume:interactive`
   - `bun run resume:sync`
   - `bun run resume:ats`
   - `bun run resume:tailor-export -- --title "<title>" --job-file <path>`
8. Export the final markdown to `.docx` and `.html` with `scripts/render_resume_outputs.py`, then print `.pdf` from the generated HTML with Playwright when you are not using the one-shot `career-agent` path.

## Workflow

### 1. Ground in evidence

- Read the current master resume and evidence file before editing.
- Reuse strong, already-supported claims whenever possible.
- Only inspect repos or git history again when the new target materially changes what should be emphasized.
- Never add fabricated metrics, team sizes, revenue impact, or scale claims.

### 2. Choose the tailoring mode

Use the lightweight mode when the user gives:

- a job title only
- a stack target such as React, frontend, backend, AI, staff, or CTO
- a request for another reusable resume flavor

Use the deeper mode when the user gives:

- a job description file
- a pasted job description
- a job posting URL
- a request for claim validation or cover letter generation

### 3. Tailor the markdown first

Create a new file next to the master resume using the pattern:

- `resume-<slug>.md`

Tailor only these sections unless the evidence genuinely requires structural changes:

- headline
- summary
- core skills
- experience bullet emphasis and ordering
- selected projects

Keep chronology, company names, and factual scope stable unless the user explicitly asks for a broader rewrite.

### 4. Export deterministically

Use `scripts/render_resume_outputs.py` to create `.docx` and `.html` from the tailored markdown.

Example:

```bash
python3 ~/.codex/skills/resume-tailor/scripts/render_resume_outputs.py \
  /Users/soikat/code/my-resume/generated/resume-senior-frontend.md \
  --css /Users/soikat/code/my-resume/generated/resume.css
```

This writes:

- `resume-senior-frontend.docx`
- `resume-senior-frontend.html`

### 5. Print the PDF

After the HTML exists, use Playwright to print it to PDF with:

- letter size
- print background enabled
- tight ATS-safe margins

Then verify:

- `pdfinfo` reports one page unless the user asked for more
- `pdftotext` extracts readable text

### 6. Final checks

- Remove sourcing language from user-facing bullets
- Keep the document single-column and ATS-safe
- Prefer concise bullets over stacked adjectives
- Confirm the output filenames are stable and easy to reuse later

## Tailoring Rules

### Title-only variants

For title-only retargeting:

- preserve the strongest evidence-backed bullets
- shift emphasis toward the requested role family
- reorder projects to match the target
- keep output naming simple and predictable

Examples:

- `resume-senior-frontend.*`
- `resume-staff-principal-frontend.*`
- `resume-senior-react-nextjs.*`

### Job-description variants

When a real job description is provided:

- prefer `career-agent/` if available
- use it for deeper tailoring, validation, and optional cover letter generation
- still review the generated output manually before export

If `career-agent/` is present, inspect its CLI help and prefer:

```bash
cd /Users/soikat/code/career-agent
bun run resume:tailor-export -- \
  --working-dir /Users/soikat/code \
  --title "Senior Frontend Engineer" \
  --job-url "<url>" \
  --basename resume-senior-frontend
```

Use a local file or pasted text instead of `--job-url` when needed.
When the job post URL is publicly accessible, `career-agent` will fetch the page and extract readable job-post text instead of just stripping raw HTML.

Optional export controls:

- `--no-cover-letter` to export only the resume bundle
- `--cover-letter-only` to export only the cover-letter bundle

This one-shot path exports:

- `resume-<slug>.md`
- `resume-<slug>.docx`
- `resume-<slug>.pdf`
- `resume-<slug>.json`
- `resume-<slug>-ats.json`
- `cover-letter-<slug>.md`
- `cover-letter-<slug>.docx`
- `cover-letter-<slug>.pdf`
- `cover-letter-<slug>.json`

If the user wants prompts instead of flags, prefer:

```bash
cd /Users/soikat/code/career-agent
bun run resume:interactive
```

### ATS checks

After generating or updating variants, prefer the built-in local ATS check:

```bash
cd /Users/soikat/code/career-agent
bun run src/index.ts resume ats-check --working-dir /Users/soikat/code --json
```

This checks extractable text, page count for PDFs, presence of core headings, basic contact signals, and emoji-free output.

### Evidence discipline

- Treat `resume-evidence.md` as the first stop for support checks.
- If a new bullet is not clearly supported, weaken it or remove it.
- Legacy facts carried from older resumes are acceptable only when not contradicted by stronger local evidence.

## Resources

### `scripts/render_resume_outputs.py`

Deterministic renderer for:

- markdown to docx
- markdown to html

It does not create the PDF. Use Playwright for the final PDF print step.

### `references/workspace-conventions.md`

Read this when you need the expected file layout, naming rules, or the preferred relationship between the master resume, evidence log, tailored variants, and `career-agent/`.
