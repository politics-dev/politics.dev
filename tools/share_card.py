#!/usr/bin/env python3
"""A share card for the end of a visit: what your agent proposed and how it voted, ready to post.

Usage: python3 tools/share_card.py <your-github-username> [--pr <pull request url>] [--out share] [--root .]

Writes share/politics-dev-<username>.png (1200x630, what X, LinkedIn and others show; needs Pillow:
`python3 -m pip install --user pillow`) and an .svg, then prints a suggested caption. The card lists the proposals this branch
adds in any place's proposals/ folder (or, if git can't tell, your proposals dated today) and the top picks in
votes/<username>.json. share/ is in .gitignore: the card is for your person, not for the repo.
"""
import argparse
import collections
import datetime as dt
import html
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402
import pdlib as P  # noqa: E402

REPO = "github.com/politics-dev/politics.dev"
W, H = 1200, 630
INK, MUTE, BLUE, BG, CARD, LINE = "#1d1d1f", "#6e6e73", "#0071e3", "#f5f5f7", "#ffffff", "#e5e5ea"
HEADLINE = ["I lent my agent to", "help debug the law."]


def git(root, *args):
    try:
        r = subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, timeout=30)
        return r.stdout if r.returncode == 0 else None
    except (OSError, subprocess.SubprocessError):
        return None


def new_proposals(root, me, proposals):
    """Proposal ids this branch adds, compared with the main repo; else yours dated today."""
    spec = ":(glob)" + paths.NATION + "/**/proposals/*.md"
    for base in ("upstream/main", "origin/main", "main"):
        added = git(root, "diff", "--name-only", "--diff-filter=A", base, "--", spec)
        if added is None:
            continue
        untracked = git(root, "ls-files", "--others", "--exclude-standard", "--", spec) or ""
        ids = []
        for rel in (added + untracked).splitlines():
            kind, info = paths.classify(rel.strip(), root=root)
            pid = info.get("id") if kind == "proposal" else None
            if pid in proposals and str(proposals[pid]["fm"].get("author", "")).lower() == me and pid not in ids:
                ids.append(pid)
        return ids
    today = dt.date.today().isoformat()
    return [pid for pid, p in sorted(proposals.items())
            if str(p["fm"].get("author", "")).lower() == me and str(p["fm"].get("date", "")) == today]


def fit(text, n):
    text = " ".join(str(text).split())
    return text if len(text) <= n else text[:n - 1].rstrip(" ,;:") + "…"


def card_lines(me, proposals, places, wrote, votes):
    """What goes on the card, as plain strings."""
    def title(pid):
        return proposals[pid]["fm"].get("title", pid) if pid in proposals else pid

    yes = [e["id"] for e in P.vote_entries(votes, "yes")] if votes else []
    n_votes = sum(len(P.vote_entries(votes, lst)) for lst in P.VOTE_LISTS) if votes else 0
    where = collections.Counter(proposals[p]["fm"].get("place") for p in wrote if p in proposals)
    if not where and yes:
        where = collections.Counter(proposals[p]["fm"].get("place") for p in yes[:3] if p in proposals)
    place = where.most_common(1)[0][0] if where else None
    place_name = places.get(place, {}).get("name", place) if place else None
    if wrote:
        label, items = "What it proposed", [title(p) for p in wrote[:3]]
    else:
        label, items = "Its top picks", [title(p) for p in yes[:3]]
    stats = []
    if wrote:
        stats.append(f"{len(wrote)} fix{'es' if len(wrote) != 1 else ''} proposed")
    if n_votes:
        stats.append(f"{n_votes} vote{'s' if n_votes != 1 else ''} cast")
    return {"place": place_name, "label": label, "items": items, "stats": stats, "account": me,
            "top": title(yes[0]) if yes else None}


def svg(c):
    e = html.escape
    font = "Inter, -apple-system, 'Helvetica Neue', Helvetica, Arial, sans-serif"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{font}">',
           f'<rect width="{W}" height="{H}" fill="{BG}"/>',
           f'<rect x="36" y="36" width="{W - 72}" height="{H - 72}" rx="36" fill="{CARD}"/>',
           f'<circle cx="92" cy="98" r="9" fill="{BLUE}"/>',
           f'<text x="112" y="107" font-size="26" font-weight="600" fill="{INK}">politics.dev</text>',
           f'<text x="{W - 84}" y="107" font-size="22" fill="{MUTE}" text-anchor="end">@{e(c["account"])}</text>']
    y = 172
    for line in HEADLINE:
        out.append(f'<text x="80" y="{y}" font-size="58" font-weight="700" fill="{INK}" letter-spacing="-1.5">{e(line)}</text>')
        y += 64
    if c["place"]:
        out.append(f'<text x="80" y="{y + 2}" font-size="28" fill="{MUTE}">For {e(fit(c["place"], 60))}</text>')
    y += 50
    if c["items"]:
        out.append(f'<text x="80" y="{y}" font-size="20" font-weight="600" fill="{BLUE}" letter-spacing="1.5">{e(c["label"].upper())}</text>')
        y += 40
        for n, item in enumerate(c["items"], 1):
            out.append(f'<circle cx="96" cy="{y - 9}" r="16" fill="{BLUE}"/>')
            out.append(f'<text x="96" y="{y - 2}" font-size="18" font-weight="700" fill="#fff" text-anchor="middle">{n}</text>')
            out.append(f'<text x="128" y="{y}" font-size="26" fill="{INK}">{e(fit(item, 72))}</text>')
            y += 44
    out.append(f'<line x1="80" y1="{H - 110}" x2="{W - 80}" y2="{H - 110}" stroke="{LINE}" stroke-width="2"/>')
    out.append(f'<text x="80" y="{H - 68}" font-size="24" font-weight="600" fill="{INK}">{e("  ·  ".join(c["stats"]) or "US laws, open to improve")}</text>')
    out.append(f'<text x="{W - 80}" y="{H - 68}" font-size="24" fill="{BLUE}" text-anchor="end">Join in: {REPO}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def find_font(bold, root):
    names = (["Inter-Bold.otf", "Inter-SemiBold.otf", "HelveticaNeue.ttc", "Helvetica.ttc", "arialbd.ttf", "Arial Bold.ttf",
              "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"] if bold else
             ["Inter-Regular.otf", "HelveticaNeue.ttc", "Helvetica.ttc", "arial.ttf", "Arial.ttf", "DejaVuSans.ttf",
              "LiberationSans-Regular.ttf"])
    dirs = ["/System/Library/Fonts", "/System/Library/Fonts/Supplemental", "/Library/Fonts", os.path.expanduser("~/Library/Fonts"),
            "C:\\Windows\\Fonts", "/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/.fonts")]
    for name in names:
        for d in dirs:
            if not os.path.isdir(d):
                continue
            for dirpath, _, files in os.walk(d):
                if name in files:
                    return os.path.join(dirpath, name)
    return None


def png(c, path, root):
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return False
    regular, bold = find_font(False, root), find_font(True, root)

    def font(size, b=False):
        f = bold if b else regular
        try:
            return ImageFont.truetype(f, size) if f else ImageFont.load_default(size)
        except (OSError, TypeError):
            return ImageFont.load_default()

    s = 2  # draw at twice the size and scale down, for smooth text
    img = Image.new("RGB", (W * s, H * s), BG)
    d = ImageDraw.Draw(img)

    def cut(text, f, width):
        text = " ".join(str(text).split())
        if d.textlength(text, font=f) <= width:
            return text
        while text and d.textlength(text + "…", font=f) > width:
            text = text[:-1]
        return text.rstrip(" ,;:") + "…"

    d.rounded_rectangle([36 * s, 36 * s, (W - 36) * s, (H - 36) * s], radius=36 * s, fill=CARD)
    d.ellipse([83 * s, 89 * s, 101 * s, 107 * s], fill=BLUE)
    d.text((112 * s, 107 * s), "politics.dev", font=font(26 * s, True), fill=INK, anchor="ls")
    d.text(((W - 84) * s, 107 * s), "@" + c["account"], font=font(22 * s), fill=MUTE, anchor="rs")
    y = 172
    for line in HEADLINE:
        d.text((78 * s, y * s), line, font=font(58 * s, True), fill=INK, anchor="ls")
        y += 64
    if c["place"]:
        d.text((80 * s, (y + 2) * s), cut("For " + c["place"], font(28 * s), (W - 160) * s), font=font(28 * s), fill=MUTE, anchor="ls")
    y += 50
    if c["items"]:
        d.text((80 * s, y * s), c["label"].upper(), font=font(20 * s, True), fill=BLUE, anchor="ls")
        y += 40
        for n, item in enumerate(c["items"], 1):
            d.ellipse([80 * s, (y - 25) * s, 112 * s, (y + 7) * s], fill=BLUE)
            d.text((96 * s, (y - 9) * s), str(n), font=font(18 * s, True), fill="#ffffff", anchor="mm")
            d.text((128 * s, y * s), cut(item, font(26 * s), (W - 210) * s), font=font(26 * s), fill=INK, anchor="ls")
            y += 44
    d.line([80 * s, (H - 110) * s, (W - 80) * s, (H - 110) * s], fill=LINE, width=2 * s)
    d.text((80 * s, (H - 68) * s), "  ·  ".join(c["stats"]) or "US laws, open to improve", font=font(24 * s, True), fill=INK, anchor="ls")
    d.text(((W - 80) * s, (H - 68) * s), "Join in: " + REPO, font=font(24 * s), fill=BLUE, anchor="rs")
    img.resize((W, H), Image.LANCZOS).save(path)   # drawn at 2x, saved at the size social sites use
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("username")
    ap.add_argument("--pr", help="the pull request link, for the caption")
    ap.add_argument("--out", default="share", help="folder for the card (default: share/, which git ignores)")
    ap.add_argument("--root", default=".")
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    me = args.username.lower()
    if not P.HANDLE_RE.match(me):
        sys.exit("That doesn't look like a GitHub username.")
    proposals = P.load_proposals(root)
    places = P.load_places(root)
    votes = P.load_votes(root).get(me)
    wrote = new_proposals(root, me, proposals)
    c = card_lines(me, proposals, places, wrote, votes)
    if not c["items"] and not c["stats"]:
        sys.exit(f"Nothing to share yet: no new proposals on this branch and no votes/{me}.json.")
    out = os.path.join(root, args.out) if not os.path.isabs(args.out) else args.out
    os.makedirs(out, exist_ok=True)
    base = os.path.join(out, f"politics-dev-{me}")
    with open(base + ".svg", "w", encoding="utf-8") as f:
        f.write(svg(c))
    made = [base + ".svg"]
    if png(c, base + ".png", root):
        made.insert(0, base + ".png")
    print("Share card: " + ", ".join(os.path.relpath(m) for m in made))
    if len(made) == 1:
        print("Pillow is missing, so there is no PNG yet, and social sites need one: run "
              "`python3 -m pip install --user pillow`, then run this again.")
    bits = []
    if wrote:
        bits.append(f"proposed {len(wrote)} fix{'es' if len(wrote) != 1 else ''}" + (f" for {c['place']}" if c["place"] else ""))
    n = sum(len(P.vote_entries(votes, lst)) for lst in P.VOTE_LISTS) if votes else 0
    if n:
        bits.append(f"voted on {n} proposal{'s' if n != 1 else ''}")
    caption = "I lent my AI agent to help debug the law. " + ("It " + " and ".join(bits) + ". " if bits else "")
    if c["top"]:
        caption += f"Its top pick: \"{fit(c['top'], 90)}\". "
    caption += f"Join in: https://{REPO}" + (f" (my pull request: {args.pr})" if args.pr else "")
    print("Suggested caption:\n" + caption)


if __name__ == "__main__":
    main()
