# openclaw-substack-poster (WIP)

A generic, shareable OpenClaw skill + CLI wrapper for posting to Substack using cookie-based auth.

## Goals
- Generic (works for any Substack publication)
- Script/API-based (no browser automation)
- Supports draft/create/update/publish
- Safe defaults: **draft by default**, publish only when explicitly requested

## Auth
- Uses `SUBSTACK_SID` (cookie value) provided via environment variable or secret manager.
- Publication target via `SUBSTACK_PUBLICATION_URL` (e.g. `https://example.substack.com/`).

## Planned Commands
- `scripts/substack_post.py draft --md <file> --title ... [--subtitle ...]`
- `scripts/substack_post.py publish --draft-id <id> [--send-email true|false]`
- `scripts/substack_post.py status --post-id <id>`

## Notes
- Source reference: Jonathan's private repo `arashiyama/substack` (cloned via `gh`).
