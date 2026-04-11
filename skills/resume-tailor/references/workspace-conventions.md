# Workspace Conventions

## Canonical Files

Preferred canonical source files:

- `my-resume/generated/resume-master.md`
- `my-resume/generated/resume-evidence.md`
- `my-resume/generated/resume.css`

Treat these as the default source of truth when they exist.

## Variant Naming

Use lowercase hyphenated filenames:

- `resume-senior-frontend.md`
- `resume-senior-frontend.docx`
- `resume-senior-frontend.html`
- `resume-senior-frontend.pdf`

Use the same basename across all exported formats.

## Output Strategy

1. Tailor markdown first.
2. Render `.docx` and `.html`.
3. Print `.pdf` from the generated HTML.
4. Verify one-page fit unless the user asked for two pages.

## When To Reopen Evidence

Reopen repo evidence when:

- the user wants a materially different role family
- the project ordering should change significantly
- a new claim is being introduced
- older bullets are too generic for the target

Otherwise prefer reusing and reordering already-supported content from:

- `resume-master.md`
- `resume-evidence.md`

## `career-agent` Usage

If the repo contains `career-agent/` and the environment has `OPENAI_API_KEY`, use it when:

- the user provides a real job description or URL
- the user wants a cover letter
- the user wants explicit claim validation

Typical flow:

1. Ingest source material if needed.
2. Tailor for the target title and job description.
3. Review the generated artifacts.
4. Export the approved result.

For the current workspace, prefer:

1. `resume tailor-export`
2. `resume ats-check`

## Guardrails

- Do not invent metrics.
- Do not let source notes leak into the final resume text.
- Keep ATS output single-column and conservative by default.
- Prefer strong specific nouns over vague seniority adjectives.
