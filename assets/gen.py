"""Generate animated sequence-diagram SVGs (dark + light) for the profile README.
Pure SVG + CSS keyframes: no scripts, no external fonts or requests."""
import os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "dark":  dict(bg="#0d1117", panel="#161b22", line="#30363d", text="#e6edf3", muted="#8b949e",
                  accent="#58a6ff", bad="#f85149", good="#3fb950", warn="#d29922"),
    "light": dict(bg="#ffffff", panel="#f6f8fa", line="#d0d7de", text="#1f2328", muted="#59636e",
                  accent="#0969da", bad="#cf222e", good="#1a7f37", warn="#9a6700"),
}
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"


class Seq:
    def __init__(self, w, h, cycle, theme):
        self.w, self.h, self.cycle, self.t = w, h, cycle, THEMES[theme]
        self.css, self.body, self.n = [], [], 0

    def _fade(self, start, dur=0.35):
        """Class that appears at `start` seconds and stays until the cycle resets."""
        self.n += 1
        c, T = f"e{self.n}", self.cycle
        a, b = start / T * 100, (start + dur) / T * 100
        self.css.append(
            f"@keyframes k{self.n}{{0%,{a:.2f}%{{opacity:0}}{b:.2f}%,94%{{opacity:1}}100%{{opacity:0}}}}"
            f".{c}{{opacity:0;animation:k{self.n} {T}s linear infinite}}")
        return c

    def _draw(self, start, length, dur=0.6):
        """Class that strokes a path in from `start`."""
        self.n += 1
        c, T = f"e{self.n}", self.cycle
        a, b = start / T * 100, (start + dur) / T * 100
        self.css.append(
            f"@keyframes k{self.n}{{0%,{a:.2f}%{{stroke-dashoffset:{length};opacity:1}}"
            f"{b:.2f}%,94%{{stroke-dashoffset:0;opacity:1}}100%{{stroke-dashoffset:0;opacity:0}}}}"
            f".{c}{{stroke-dasharray:{length};stroke-dashoffset:{length};animation:k{self.n} {T}s ease-out infinite}}")
        return c

    def text(self, x, y, s, size=13, color="text", anchor="middle", weight=400, at=None):
        cls = f' class="{self._fade(at)}"' if at is not None else ""
        s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        self.body.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{self.t[color]}" '
                         f'text-anchor="{anchor}" font-weight="{weight}"{cls}>{s}</text>')

    def lane(self, x, top, bottom, label, bw=124):
        self.body.append(f'<line x1="{x}" y1="{top}" x2="{x}" y2="{bottom}" stroke="{self.t["line"]}" stroke-dasharray="3 4"/>')
        self.body.append(f'<rect x="{x-bw/2}" y="{top-30}" width="{bw}" height="26" rx="5" fill="{self.t["panel"]}" stroke="{self.t["line"]}"/>')
        self.text(x, top - 12, label, size=13, color="text", weight=600)

    def arrow(self, x1, x2, y, label, at, color="accent", label_color="text"):
        d = 1 if x2 > x1 else -1
        L = abs(x2 - x1)
        c = self.t[color]
        self.body.append(f'<path d="M{x1},{y} L{x2-d*7},{y}" stroke="{c}" stroke-width="1.6" fill="none" class="{self._draw(at, L)}"/>')
        self.body.append(f'<path d="M{x2-d*8},{y-4.5} L{x2},{y} L{x2-d*8},{y+4.5}" fill="{c}" class="{self._fade(at+0.5, 0.15)}"/>')
        self.text((x1 + x2) / 2, y - 7, label, size=12.5, color=label_color, at=at + 0.1)

    def note(self, x, y, w, s, at, color="warn"):
        c = self._fade(at)
        self.body.append(f'<g class="{c}"><rect x="{x-w/2}" y="{y-15}" width="{w}" height="22" rx="4" '
                         f'fill="{self.t["panel"]}" stroke="{self.t[color]}"/></g>')
        self.text(x, y, s, size=12, color=color, at=at)

    def divider(self, y, label, at):
        c = self._fade(at)
        self.body.append(f'<line x1="16" y1="{y}" x2="{self.w-16}" y2="{y}" stroke="{self.t["line"]}" class="{c}"/>')
        self.text(self.w / 2, y + 18, label, size=12, color="muted", at=at)

    def svg(self, title, desc):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-labelledby="t d" font-family="{MONO}">'
                f'<title id="t">{title}</title><desc id="d">{desc}</desc>'
                f'<style>{"".join(self.css)}'
                f'@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important;stroke-dashoffset:0!important}}}}</style>'
                f'<rect width="100%" height="100%" rx="8" fill="{self.t["bg"]}" stroke="{self.t["line"]}"/>'
                + "".join(self.body) + "</svg>")


def access_control(theme):
    s = Seq(600, 400, 14, theme)
    C, A, D = 90, 300, 510
    s.text(20, 26, "broken access control · IDOR", size=12, color="muted", anchor="start")
    s.lane(C, 72, 380, "client · user 1", bw=150)
    s.lane(A, 72, 380, "API")
    s.lane(D, 72, 380, "database")
    s.arrow(C, A, 108, "GET /rest/basket/2", 0.6)
    s.arrow(A, D, 140, "SELECT … WHERE id = 2", 1.6)
    s.arrow(D, A, 172, "basket #2 · owner: user 2", 2.6, color="muted")
    s.arrow(A, C, 204, "200 OK  · user 2's basket", 3.6, color="bad", label_color="bad")
    s.note(C + 60, 236, 250, "no server-side ownership check", 4.6, color="bad")
    s.divider(258, "same request, with the fix", 6.4)
    s.arrow(C, A, 304, "GET /rest/basket/2", 7.2)
    s.note(A + 105, 336, 250, "basket.owner ≠ session.user", 8.2, color="warn")
    s.arrow(A, C, 364, "403 Forbidden", 9.2, color="good", label_color="good")
    return s.svg("Broken access control (IDOR) and its fix",
                 "User 1 requests basket 2. Without an ownership check the API returns it with 200 OK. "
                 "With a server-side check comparing the basket owner to the session user, the API returns 403 Forbidden.")


def request_trace(theme):
    s = Seq(600, 470, 16, theme)
    C, S = 130, 470
    s.text(20, 26, "one request, packet by packet", size=12, color="muted", anchor="start")
    s.lane(C, 72, 452, "client")
    s.lane(S, 72, 452, "resolver / server", bw=180)
    rows = [
        ("DNS",  C, S, "query A + AAAA  example.com", "accent", "text"),
        ("",     S, C, "answer  A record", "muted", "text"),
        ("TCP",  C, S, "SYN", "accent", "text"),
        ("",     S, C, "SYN, ACK", "muted", "text"),
        ("",     C, S, "ACK", "accent", "text"),
        ("HTTP", C, S, "GET / HTTP/1.1  · readable on the wire", "warn", "warn"),
        ("",     S, C, "200 OK  · body in plaintext", "warn", "warn"),
        ("TLS",  C, S, "ClientHello  · SNI: example.com", "accent", "text"),
        ("",     S, C, "ServerHello  · rest of handshake encrypted", "muted", "text"),
        ("",     C, S, "application data  ████████", "good", "good"),
    ]
    y, t = 104, 0.6
    for phase, a, b, label, col, lcol in rows:
        if phase:
            if y > 110:
                y += 8
            s.text(24, y + 4, phase, size=11.5, color="muted", anchor="start", weight=600, at=t)
        s.arrow(a, b, y, label, t, color=col, label_color=lcol)
        y += 33
        t += 1.05
    return s.svg("A web request traced from DNS to TLS 1.3",
                 "DNS A and AAAA queries, the TCP three-way handshake, a plaintext HTTP exchange, "
                 "then a TLS 1.3 handshake where the SNI is still visible before application data is encrypted.")


for name, fn in [("access-control", access_control), ("request-trace", request_trace)]:
    for th in THEMES:
        with open(f"{OUT}/{name}-{th}.svg", "w") as f:
            f.write(fn(th))
print("ok")
