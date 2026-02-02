import argparse
import os
import sys

from substack import Api
from substack.post import Post


def require_env(name: str) -> str:
    v = os.environ.get(name)
    if not v:
        print(f"ERROR: Missing required env var: {name}", file=sys.stderr)
        sys.exit(2)
    return v


def api_from_env() -> Api:
    publication_url = require_env("SUBSTACK_PUBLICATION_URL")
    sid = require_env("SUBSTACK_SID")
    # cookie name used by Substack is typically `substack.sid`
    cookies_string = f"substack.sid={sid}"
    return Api(publication_url=publication_url, cookies_string=cookies_string)


def cmd_draft(args: argparse.Namespace) -> int:
    api = api_from_env()
    user_id = api.get_user_id()

    with open(args.md, "r", encoding="utf-8") as f:
        markdown = f.read()

    post = Post(
        title=args.title,
        subtitle=(args.subtitle or "")[:256],
        user_id=user_id,
        audience=args.audience,
    )

    post.from_markdown(markdown, api=api)
    draft = api.post_draft(post.get_draft())

    # Common fields: id, slug, url (varies)
    print(draft)
    return 0


def cmd_publish(args: argparse.Namespace) -> int:
    api = api_from_env()

    draft_id = args.draft_id
    api.prepublish_draft(draft_id)
    api.publish_draft(draft_id, send=args.send_email)

    print({"published": True, "draft_id": draft_id, "send_email": args.send_email})
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="substack-poster")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_draft = sub.add_parser("draft", help="Create a draft from Markdown")
    p_draft.add_argument("--md", required=True, help="Path to Markdown file")
    p_draft.add_argument("--title", required=True)
    p_draft.add_argument("--subtitle", default="")
    p_draft.add_argument("--audience", default="everyone", choices=["everyone", "only_paid", "only_free"], help="Audience")
    p_draft.set_defaults(func=cmd_draft)

    p_pub = sub.add_parser("publish", help="Publish an existing draft")
    p_pub.add_argument("--draft-id", required=True, help="Draft id")
    p_pub.add_argument("--send-email", action="store_true", help="Send email to subscribers")
    p_pub.set_defaults(func=cmd_publish)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
