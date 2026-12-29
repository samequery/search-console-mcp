#!/usr/bin/env python3
"""What articles may lack for Google Discover. Standard library only, changes nothing.

    python3 check.py https://example.com/post-1 https://example.com/post-2
    python3 check.py --test

FIX: recommended by Google and missing. LOOK: a person has to decide or check.
"""

import http.client
import ipaddress
import json
import re
import socket
import sys
import time
import urllib.request
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit

AGENT = "Mozilla/5.0 (compatible; discover-check/1.0)"
GOOGLE = ("robots", "googlebot", "googlebot-news")
READ = 2_000_000  # Google reads this much of a page
ERRORS = (OSError, ValueError, LookupError, http.client.HTTPException)


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.meta, self.robots, self.images, self.data = {}, [], [], []
        self.amp = self.micro = self.inside = False

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        rel = a.get("rel", "").lower().split()
        if tag == "meta":
            name = (a.get("property") or a.get("name") or "").lower().strip()
            said = a.get("content", "").strip()
            self.meta.setdefault(name, said)
            if name in GOOGLE:
                self.robots.append((name, said))
            if name in ("og:image", "og:image:url") and said:
                self.images.append(said)
        self.amp |= (tag == "link" and "amphtml" in rel and bool(a.get("href"))) or (tag == "html" and ("amp" in a or "⚡" in a))
        self.micro |= "schema.org/" in a.get("itemtype", "") and bool(re.search(r"Article|BlogPosting", a["itemtype"]))
        if tag == "script" and "ld+json" in a.get("type", "").lower():
            self.inside = True
            self.data.append([])

    def handle_endtag(self, tag):
        self.inside &= tag != "script"

    def handle_data(self, data):
        if self.inside:
            self.data[-1].append(data)


def nodes(page):
    """Every object of the JSON-LD, with references by @id filled in."""
    waiting, found, named = [], [], {}
    for parts in page.data:
        try:
            waiting.append(json.loads("".join(parts), strict=False))
        except (ValueError, RecursionError):
            pass
    while waiting:
        x = waiting.pop(0)
        if isinstance(x, dict):
            found.append(x)
            if isinstance(x.get("@id"), str) and len(x) > 1:
                named.setdefault(x["@id"], x)
            # Lists of other articles are not this article.
            waiting += [v for k, v in x.items() if k not in ("itemListElement", "blogPost", "hasPart", "citation", "mentions", "relatedLink")]
        elif isinstance(x, list):
            waiting += x
    return found, named


def kind(x, what):
    kinds = x.get("@type")
    return any(isinstance(k, str) and re.fullmatch(what, k.split("/")[-1]) for k in (kinds if isinstance(kinds, list) else [kinds]))


def pictures(value, named):
    if isinstance(value, list):
        return [u for v in value for u in pictures(v, named)]
    if isinstance(value, dict):
        value = named.get(value.get("@id"), value) if not value.get("url") else value
        value = value.get("url") or value.get("contentUrl")
    return [value] if isinstance(value, str) and value else []


def directives(page, headers):
    """What the page tells Google, as (robot, directive), from tags and headers."""
    told = list(page.robots)
    for line in headers:
        robot = "robots"
        for part in line.split(","):
            m = re.match(r"\s*([\w-]+)\s*:\s*(.*)", part)
            if m and m[1].lower() not in ("max-image-preview", "max-snippet", "max-video-preview", "unavailable_after"):
                robot, part = m[1].lower(), m[2]
            if robot in GOOGLE:
                told.append((robot, part))
    return [(robot, re.sub(r"\s", "", d).lower()) for robot, said in told for d in said.split(",") if d.strip()]


def judge(page, headers=(), sizes=()):
    """Lines to read. `sizes`: (address, (width, height) or None) of each picture."""
    out = []
    told = directives(page, headers)
    shut = {robot for robot, d in told if d in ("noindex", "none")}
    if shut - {"googlebot-news"}:
        out.append("LOOK: noindex keeps this page out of Google. Ask whether that is wanted before you change it")
    if "googlebot-news" in shut:
        out.append("LOOK: a rule for googlebot-news keeps this page out of Google News. Ask whether that is wanted")
    previews = {d.split(":")[1] for robot, d in told if d.startswith("max-image-preview:") and robot != "googlebot-news"}
    if previews - {"large"}:
        out.append(f"LOOK: max-image-preview:{'/'.join(sorted(previews - {'large'}))} limits pictures. The stricter rule wins. Ask whether that is wanted")
    elif not previews:
        out.append("LOOK: no max-image-preview:large. Fine only if the AMP version is valid" if page.amp else "FIX: max-image-preview:large is missing")
    known = [(u, wh) for u, wh in sizes if wh]
    big = [(u, w, h) for u, (w, h) in known if w >= 1200 and w * h > 300_000]
    if not sizes:
        out.append("LOOK: microdata is not read here, look for the picture there" if page.micro else "FIX: no og:image and no picture in the article markup")
    elif not known:
        out.append("LOOK: could not measure the picture (missing, SVG, AVIF or damaged): " + sizes[0][0])
    elif not big:
        out.append(f"FIX: the largest picture is {max((w, h) for _u, (w, h) in known)[0]} pixels wide. Recommended: 1200 or more, and over 300,000 pixels")
    elif not any(abs(w / h - 16 / 9) <= 0.03 for _u, w, h in big):
        out.append(f"LOOK: no large picture is 16:9, the first is {big[0][1]} x {big[0][2]}. It works. For new pictures take 16:9, such as 1280 x 720")
    told_ = page.meta.get("og:image:width"), page.meta.get("og:image:height")
    if page.images and sizes and sizes[0][1] and all(told_) and told_ != tuple(map(str, sizes[0][1])):
        out.append(f"FIX: og:image:width and height say {told_[0]} x {told_[1]}, the file is {sizes[0][1][0]} x {sizes[0][1][1]}")
    mine = next((x for x in nodes(page)[0] if kind(x, r"\w*Article|\w*BlogPosting")), {})
    for name, key, tag in (("publication date", "datePublished", "article:published_time"), ("author", "author", "author")):
        if not mine.get(key) and not page.meta.get(tag) and not page.meta.get("article:" + tag):
            out.append(f"LOOK: no {name} in the code. Check that readers see it on the page")
    return out


def size(b):
    """Width and height from the first bytes of a PNG, GIF, WebP or JPEG file."""
    found = None
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        found = int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    elif b[:3] == b"GIF":
        found = int.from_bytes(b[6:8], "little"), int.from_bytes(b[8:10], "little")
    elif b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        if b[12:16] == b"VP8X":
            found = 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
        elif b[12:16] == b"VP8L":
            n = int.from_bytes(b[21:25], "little")
            found = 1 + (n & 0x3FFF), 1 + (n >> 14 & 0x3FFF)
        else:
            found = int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
    elif b[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(b) and b[i] == 0xFF:
            if b[i + 1] == 0xFF:
                i += 1
            elif 0xC0 <= b[i + 1] <= 0xCF and b[i + 1] not in (0xC4, 0xC8, 0xCC):
                found = int.from_bytes(b[i + 7 : i + 9], "big"), int.from_bytes(b[i + 5 : i + 7], "big")
                break
            else:
                i += 2 + int.from_bytes(b[i + 2 : i + 4], "big")
    return found if found and all(found) else None


def public(url):
    """A page may name any address as its picture, so nothing inside a network is opened."""
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise ValueError("not a web address")
    for found in socket.getaddrinfo(parts.hostname, None):
        if not ipaddress.ip_address(found[4][0].split("%")[0]).is_global:
            raise ValueError("not a public address")


class Careful(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        public(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


opener = urllib.request.build_opener(Careful)


def show(text):
    """What a page wrote is data: short, and on one line."""
    return re.sub(r"\s+", " ", str(text))[:200]


def get(url, most):
    public(url)
    time.sleep(1)
    ask = urllib.request.Request(url, headers={"User-Agent": AGENT})
    with opener.open(ask, timeout=20) as r:
        return r.read(most), r.headers, r.url


def text(body, head):
    named = re.search(rb"<meta[^>]+charset\s*=\s*[\"']?([\w-]+)", body[:4096], re.I)
    for name in (head.get_content_charset(), named and named[1].decode()):
        try:
            return body.decode(name, "replace")
        except (LookupError, TypeError):
            continue
    return body.decode("utf-8", "replace")


def main(urls):
    seen, measured, bad = {}, {}, 0
    for url in dict.fromkeys(urls):
        print(url)
        try:
            body, head, here = get(url, READ + 1)
            page = Page()
            page.feed(text(body, head))
            found, named = nodes(page)
            first = [u for x in found if kind(x, r"\w*Article|\w*BlogPosting") for u in pictures(x.get("image"), named)]
            first += [u for x in found for u in pictures(x.get("primaryImageOfPage"), named)]
            images = list(dict.fromkeys(urljoin(here, u) for u in page.images + first))[:4]
        except ERRORS as exc:
            print("  could not be read:", type(exc).__name__, show(exc))
            bad = 1
            continue
        if here != url:
            print("  leads to", show(here))
        if len(body) > READ:
            print("  LOOK: Google reads only the first 2 MB of this page")
        for u in images:
            if u not in measured:
                try:
                    measured[u] = size(get(u, 600_000)[0])
                except ERRORS:
                    measured[u] = None
        lines = judge(page, head.get_all("X-Robots-Tag") or [], [(u, measured[u]) for u in images])
        bad |= bool(lines)
        print("\n".join("  " + show(x) for x in lines) or "  nothing missing that code can show")
        if images:
            seen.setdefault(images[0], set()).add(here)
    for image, pages in seen.items():
        if len(pages) > 1:
            print(f"LOOK: {len(pages)} of these pages share one picture: {show(image)}\n  Fine for translations of one article, otherwise give each its own")
    return bad


def test():
    def lacks(html, headers=(), sizes=(("p", (1280, 720)),)):
        p = Page()
        p.feed(html)
        return " | ".join(judge(p, headers, sizes))

    good = """<meta name=robots content="index, MAX-IMAGE-PREVIEW:Large"><meta property="og:image" content="/p.jpg">
    <script type="application/ld+json">{"@graph":[{"@type":"https://schema.org/NewsArticle","datePublished":"2026-12-01","author":{"name":"Ann"}}]}</script>"""
    assert lacks(good) == "", lacks(good)
    assert lacks(good, ["otherbot: noindex, nofollow"]) == "", "another robot"
    assert "Google News" in lacks(good, ["googlebot-news: noindex"]) and "out of Google. " not in lacks(good, ["googlebot-news: noindex"])
    assert "limits" in lacks(good, ["max-image-preview: NONE"]) and "noindex" not in lacks(good, ["max-image-preview: NONE"])
    assert "noindex" in lacks(good, ["noindex"]) and "noindex" in lacks(good, ["googlebot: nofollow, none"])
    assert "923 pixels" in lacks(good, sizes=[("p", (923, 484))])
    assert "16:9" in lacks(good, sizes=[("p", (1200, 630))])
    assert lacks(good, sizes=[("a", (1200, 1200)), ("b", (1280, 720))]) == "", "one of them fits"
    assert "could not measure" in lacks(good, sizes=[("a.svg", None)])
    assert lacks("<title>x</title>", sizes=()).count(" | ") == 3
    linked = '<script type="application/ld+json">{"@graph":[{"@type":"Article","image":{"@id":"#i"}},{"@id":"#i","@type":"ImageObject","url":"/i.png"}]}</script>'
    p = Page()
    p.feed(linked)
    found, named = nodes(p)
    assert pictures(found[1]["image"], named) == ["/i.png"], found
    assert size(b"\x89PNG\r\n\x1a\n" + b"\0\0\0\rIHDR" + (1280).to_bytes(4, "big") + (720).to_bytes(4, "big")) == (1280, 720)
    jpeg = b"\xff\xd8\xff\xe0\0\x10" + b"\0" * 14 + b"\xff\xc0\0\x11\x08" + (720).to_bytes(2, "big") + (1280).to_bytes(2, "big") + b"\0" * 9
    assert size(jpeg) == (1280, 720)
    assert size(b"RIFF\0\0\0\0WEBPVP8X" + b"\0" * 8 + (1279).to_bytes(3, "little") + (719).to_bytes(3, "little")) == (1280, 720)
    assert size(b"<svg") is None
    for inside in ("http://127.0.0.1/a.png", "http://[::1]/", "http://192.168.0.1/", "http://169.254.169.254/", "file:///etc/hosts"):
        try:
            public(inside)
        except ValueError:
            continue
        raise AssertionError(inside)
    print("PASS")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif sys.argv[1:]:
        sys.exit(main(sys.argv[1:]))
    else:
        print(__doc__)
