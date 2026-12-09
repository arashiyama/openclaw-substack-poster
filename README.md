# openclaw-substack-poster

A small, shareable CLI + OpenClaw skill for drafting/publishing Substack posts **without browser automation**.

## Security

This project **never** ships with any Substack cookies/tokens.

- Provide credentials via environment variable:
  - `SUBSTACK_SID` (required)
  - `SUBSTACK_PUBLICATION_URL` (required)

Do **not** commit `.env` files or cookies. This repo includes a `.gitignore` for common secret files.

## Usage

Install (with uv):

```bash
uv venv
source .venv/bin/activate
uv pip install -e .
```

Set environment:

```bash
export SUBSTACK_PUBLICATION_URL="https://yourpub.substack.com/"
export SUBSTACK_SID="..."
```

Create a draft from Markdown:

```bash
substack-poster draft --md article.md --title "My title" --subtitle "Optional subtitle"
```

Publish a draft (no email by default):

```bash
substack-poster publish --draft-id 123456
```

Publish and send email:

```bash
substack-poster publish --draft-id 123456 --send-email
```

## Status

Working MVP for `draft` + `publish` is in place; next up: update/status, front-matter parsing, and OpenClaw skill wrapper scripts.

## Support

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/W5D52C410W)
