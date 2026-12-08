"""Generate the animated profile header in light and dark variants.

Run: python scripts/generate_profile_svgs.py
Writes header, divider and tech stack SVGs in light and dark variants (transparent background, no frame).
"""
import base64
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(text="#1c2520", sub="#4b574e", muted="#8a958a", accent="#5b7a4f", soft="#c9d6c0"),
    "dark": dict(text="#eef2ea", sub="#b9c4b4", muted="#7f8b7d", accent="#a9c29a", soft="#3b4a3d"),
}
SANS = "'Pretendard','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR','Segoe UI',sans-serif"
MONO = "'JetBrains Mono',Consolas,'SFMono-Regular',monospace"
FLOW = [("Client", 420), ("API", 540), ("Redis", 660), ("DB", 780)]

STYLE = """
.f{opacity:0;animation:rise .8s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.pulse{animation:pulse 2.4s ease-in-out infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.25}}
.draw{stroke-dasharray:440;stroke-dashoffset:440;animation:draw 1.6s .4s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes draw{to{stroke-dashoffset:0}}
.flow{stroke-dasharray:2 6;animation:dash 1s linear infinite}
@keyframes dash{to{stroke-dashoffset:-16}}
"""


def header(c):
    y = 214
    first, last = FLOW[0][1], FLOW[-1][1]
    nodes = "\n".join(
        f'<g class="f" style="animation-delay:{.6 + i * .15:.2f}s">'
        f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="{c["accent"]}" stroke-width="2"/>'
        f'<circle class="pulse" style="animation-delay:{i * .4:.1f}s" cx="{x}" cy="{y}" r="3" fill="{c["accent"]}"/>'
        f'<text x="{x}" y="{y + 34}" text-anchor="middle" fill="{c["sub"]}" font-family="{MONO}" font-size="13">{name}</text></g>'
        for i, (name, x) in enumerate(FLOW)
    )
    packets = "\n".join(
        f'<circle r="3" fill="{c["accent"]}"><animateMotion dur="3s" begin="{b}s" repeatCount="indefinite" '
        f'path="M{first + 10} {y} H{last - 10}"/></circle>'
        for b in (0, 1, 2)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="270" viewBox="0 0 1200 270" role="img" aria-label="주상혁 · Java · Spring Boot 백엔드 개발자">
<style>{STYLE}</style>
<g font-family="{SANS}">
<text class="f" x="600" y="34" text-anchor="middle" fill="{c["muted"]}" font-family="{MONO}" font-size="13" letter-spacing="3">JU SANGHYEOK</text>
<text class="f" style="animation-delay:.12s" x="600" y="112" text-anchor="middle" fill="{c["text"]}" font-size="68" font-weight="800" letter-spacing="-2">주상혁</text>
<text class="f" style="animation-delay:.22s" x="600" y="152" text-anchor="middle" fill="{c["sub"]}" font-size="20" font-weight="500">Java · Spring Boot 백엔드 개발자</text>
<path class="f" style="animation-delay:.5s" d="M{first + 10} {y} H{last - 10}" stroke="{c["soft"]}" stroke-width="2" fill="none"/>
<path class="flow" d="M{first + 10} {y} H{last - 10}" stroke="{c["accent"]}" stroke-width="2" fill="none" opacity=".55"/>
{packets}
{nodes}
</g>
</svg>
"""


def divider(c):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="240" height="24" viewBox="0 0 240 24" role="img" aria-label="divider">
<style>.flow{{stroke-dasharray:2 6;animation:dash 1.2s linear infinite}}@keyframes dash{{to{{stroke-dashoffset:-16}}}}</style>
<path d="M20 12 H220" stroke="{c["soft"]}" stroke-width="2"/>
<path class="flow" d="M20 12 H220" stroke="{c["accent"]}" stroke-width="2" opacity=".5"/>
<circle cx="120" cy="12" r="4" fill="{c["accent"]}"/>
</svg>
"""


ICONS = Path(__file__).resolve().parent / "icons"
STACK = [
    ("BACKEND", [("java", "Java"), ("spring", "Spring Boot"), ("springsecurity", "Security"), ("kafka", "Kafka"), ("flyway", "Flyway")],
     "Spring MVC · Spring Data JPA · MyBatis · JDBC · OAuth 2.0 · JWT · WebSocket · STOMP"),
    ("DATABASE", [("mysql", "MySQL"), ("postgresql", "PostgreSQL"), ("oracle", "Oracle"), ("redis", "Redis")], None),
    ("FRONTEND", [("react", "React"), ("typescript", "TypeScript"), ("javascript", "JavaScript"), ("vitejs", "Vite")], None),
    ("DEPLOY & OPS", [("linux", "Linux"), ("docker", "Docker"), ("nginx", "Nginx"), ("githubactions", "Actions"),
                      ("aws", "AWS"), ("runpod", "RunPod")], None),
    ("TEST", [("junit", "JUnit 5"), ("k6", "k6"), ("playwright", "Playwright")], None),
    ("ML & MOBILE", [("android", "Android"), ("kotlin", "Kotlin"), ("tensorflow", "TF Lite"), ("python", "Python"),
                     ("onnx", "ONNX"), ("mediapipe", "MediaPipe")], None),
]


def icon_uri(key, theme):
    candidates = [ICONS / f"{key}-{theme}.svg", ICONS / f"{key}.svg", ICONS / f"{key}.png"]
    path = next(c for c in candidates if c.exists())
    mime = "image/png" if path.suffix == ".png" else "image/svg+xml"
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def stack(c, theme):
    label_x, icon_x, step, size = 0, 190, 86, 34
    parts, y, n = [], 6, 0
    for r, (label, items, extra) in enumerate(STACK):
        parts.append(
            f'<text class="f" style="animation-delay:{r * .1:.2f}s" x="{label_x}" y="{y + 22}" fill="{c["accent"]}" '
            f'font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="2">{escape(label)}</text>'
        )
        for i, (key, name) in enumerate(items):
            cx = icon_x + i * step + size / 2
            d = .1 + r * .1 + i * .04
            parts.append(
                f'<g class="f" style="animation-delay:{d:.2f}s">'
                f'<image href="{icon_uri(key, theme)}" x="{cx - size / 2}" y="{y}" width="{size}" height="{size}" preserveAspectRatio="xMidYMid meet"/>'
                f'<text x="{cx}" y="{y + size + 18}" text-anchor="middle" fill="{c["sub"]}" font-size="12">{escape(name)}</text></g>'
            )
            n += 1
        y += size + 30
        if extra:
            parts.append(
                f'<text class="f" style="animation-delay:{.3 + r * .1:.2f}s" x="{icon_x}" y="{y + 16}" fill="{c["muted"]}" font-size="12.5">{escape(extra)}</text>'
            )
            y += 30
        if r < len(STACK) - 1:
            parts.append(f'<path d="M{label_x} {y + 6} H900" stroke="{c["soft"]}" stroke-opacity=".7"/>')
        y += 26
    height = y - 10
    body = "\n".join(parts)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}" role="img" aria-label="Tech Stack">
<style>{STYLE}</style>
<g font-family="{SANS}">
{body}
</g>
</svg>
"""


def main():
    for name, colors in THEMES.items():
        (ASSETS / f"header-{name}.svg").write_text(header(colors), encoding="utf-8")
        (ASSETS / f"divider-{name}.svg").write_text(divider(colors), encoding="utf-8")
        (ASSETS / f"stack-{name}.svg").write_text(stack(colors, name), encoding="utf-8")


if __name__ == "__main__":
    main()
