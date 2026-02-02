# openclaw-substack-poster

A small, shareable CLI + OpenClaw skill for drafting/publishing Substack posts **without browser automation**.

## Security

This project **never** ships with any Substack cookies/tokens.

- Provide credentials via environment variable:
  - `SUBSTACK_SID` (required)
  - `SUBSTACK_PUBLICATION_URL` (required)

Do **not** commit `.env` files or cookies. This repo includes a `.gitignore` for common secret files.

## Status

WIP — scaffold created, implementation in progress.
