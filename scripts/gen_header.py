"""Generate assets/header-dark.svg and assets/header-light.svg for the profile README.

Self-contained SVGs: no external fonts or images, so GitHub's image proxy renders them as-is.
Usage: python scripts/gen_header.py assets
"""
import sys
from pathlib import Path

W, H = 1200, 340
MONO = "'JetBrains Mono','Cascadia Code','SFMono-Regular',Consolas,Menlo,monospace"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"

TERM_BG = "#0b0f17"
PHRASES = ["Immortal Vault", "ZeroTilt", "alt:V tooling", "Telegram bots"]
SLOT = 4.0  # seconds per phrase
CYCLE = SLOT * len(PHRASES)
FS = 20  # terminal font size
CW = FS * 0.6  # forced monospace advance via textLength

THEMES = {
    "dark": dict(bg1="#0d1117", bg2="#161b22", border="#30363d", fg="#e6edf3", muted="#8b949e",
                 accent1="#a371f7", accent2="#2f81f7", blob1="#7c3aed", blob2="#0891b2", blob_op="0.45"),
    "light": dict(bg1="#ffffff", bg2="#f6f8fa", border="#d0d7de", fg="#1f2328", muted="#59636e",
                  accent1="#8250df", accent2="#0969da", blob1="#c4b5fd", blob2="#a5f3fc", blob_op="0.7"),
}


def pct(seconds: float) -> str:
    return f"{seconds / CYCLE * 100:.3f}%"


def phrase_css() -> str:
    """Each phrase: a cover rect (with the cursor on its left edge) slides right to reveal text, then back."""
    type_t, hold_t, erase_t = 1.1, 2.4, 0.4
    css = []
    for i, p in enumerate(PHRASES):
        w = len(p) * CW
        css.append(
            f"@keyframes c{i}{{0%{{transform:translateX(0)}}{pct(type_t)}{{transform:translateX({w:.1f}px)}}"
            f"{pct(type_t + hold_t)}{{transform:translateX({w:.1f}px)}}{pct(type_t + hold_t + erase_t)}"
            f"{{transform:translateX(0)}}100%{{transform:translateX(0)}}}}"
        )
        css.append(
            # Starts at 0 so a phrase waiting for its delay (fill-mode both) stays hidden.
            f"@keyframes v{i}{{0%{{opacity:0}}0.01%{{opacity:1}}{pct(SLOT - 0.01)}{{opacity:1}}{pct(SLOT)}{{opacity:0}}100%{{opacity:0}}}}"
        )
        anim = f"{CYCLE}s linear {i * SLOT}s infinite both"
        css.append(f".p{i}{{animation:v{i} {anim}}} .p{i} .cov{{animation:c{i} {anim}}}")
    return "\n".join(css)


def svg(t: dict) -> str:
    term_x, term_y, term_w, term_h = 650, 58, 500, 224
    tx = term_x + 26
    lines = [
        (f'<tspan fill="#7ee787">~</tspan> <tspan fill="#8b949e">$</tspan> cat stack.toml', "#e6edf3"),
        (f'<tspan fill="#79c0ff">backend </tspan> <tspan fill="#8b949e">=</tspan> <tspan fill="#a5d6ff">"C# / .NET"</tspan>', None),
        (f'<tspan fill="#79c0ff">frontend</tspan> <tspan fill="#8b949e">=</tspan> <tspan fill="#a5d6ff">"TypeScript · Vue"</tspan>', None),
        (f'<tspan fill="#79c0ff">systems </tspan> <tspan fill="#8b949e">=</tspan> <tspan fill="#a5d6ff">"Rust"</tspan>', None),
        (f'<tspan fill="#7ee787">~</tspan> <tspan fill="#8b949e">$</tspan> now --building', "#e6edf3"),
    ]
    line_y0, lh = term_y + 70, 28
    term_text = "\n".join(
        f'<text x="{tx}" y="{line_y0 + i * lh}" fill="{c or "#e6edf3"}">{s}</text>' for i, (s, c) in enumerate(lines)
    )
    py = line_y0 + len(lines) * lh
    px = tx + 2 * CW  # after "› "
    phrases = "\n".join(
        f'<g class="p{i}"><text x="{px}" y="{py}" fill="#d2a8ff" textLength="{len(p) * CW:.1f}" '
        f'lengthAdjust="spacing">{p}</text>'
        f'<g class="cov"><rect x="{px}" y="{py - FS}" width="{len(p) * CW + 4:.1f}" height="{FS + 8}" fill="{TERM_BG}"/>'
        f'<rect class="cur" x="{px + 1}" y="{py - FS + 3}" width="10" height="{FS + 2}" fill="#d2a8ff"/></g></g>'
        for i, p in enumerate(PHRASES)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Yuri Ratkevich (litolax) - full-stack developer">
<title>Yuri Ratkevich — full-stack developer</title>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent1']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient>
  <filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="60"/></filter>
  <clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{t['muted']}" opacity="0.18"/></pattern>
</defs>
<style>
  .b1{{animation:drift1 18s ease-in-out infinite alternate}}
  .b2{{animation:drift2 22s ease-in-out infinite alternate}}
  @keyframes drift1{{to{{transform:translate(140px,40px)}}}}
  @keyframes drift2{{to{{transform:translate(-160px,-30px)}}}}
  .cur{{animation:blink 1s steps(1) infinite}}
  @keyframes blink{{50%{{opacity:0}}}}
  .fade{{animation:fade .9s ease-out both}}
  .d1{{animation-delay:.15s}} .d2{{animation-delay:.3s}} .d3{{animation-delay:.45s}}
  @keyframes fade{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
  @media (prefers-reduced-motion: reduce){{.b1,.b2,.cur,.fade{{animation:none}}}}
{phrase_css()}
</style>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#dots)"/>
  <g filter="url(#blur)" opacity="{t['blob_op']}">
    <circle class="b1" cx="180" cy="60" r="150" fill="{t['blob1']}"/>
    <circle class="b2" cx="1000" cy="300" r="170" fill="{t['blob2']}"/>
  </g>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="{t['border']}"/>

<g font-family="{SANS}">
  <text class="fade" x="60" y="112" font-size="22" fill="{t['muted']}">Hi there, I'm</text>
  <text class="fade d1" x="56" y="180" font-size="64" font-weight="700" fill="url(#name)">Yuri Ratkevich</text>
  <text class="fade d2" x="60" y="226" font-size="24" fill="{t['fg']}">Full-stack developer · C# / .NET · TypeScript · Rust</text>
  <text class="fade d3" x="60" y="268" font-size="18" fill="{t['muted']}" font-family="{MONO}">@litolax · Poland</text>
</g>

<g font-family="{MONO}" font-size="{FS}">
  <rect x="{term_x}" y="{term_y}" width="{term_w}" height="{term_h}" rx="12" fill="{TERM_BG}" stroke="{t['border']}"/>
  <circle cx="{term_x + 22}" cy="{term_y + 22}" r="6" fill="#ff5f57"/>
  <circle cx="{term_x + 42}" cy="{term_y + 22}" r="6" fill="#febc2e"/>
  <circle cx="{term_x + 62}" cy="{term_y + 22}" r="6" fill="#28c840"/>
  <text x="{term_x + term_w / 2}" y="{term_y + 27}" font-size="13" fill="#6e7681" text-anchor="middle">litolax — zsh</text>
  {term_text}
  <text x="{tx}" y="{py}" fill="#d2a8ff">›</text>
  {phrases}
</g>
</svg>
"""


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        (out / f"header-{name}.svg").write_text(svg(theme), encoding="utf-8")
        print("wrote", out / f"header-{name}.svg")
