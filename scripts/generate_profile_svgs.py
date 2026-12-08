"""Generate the animated SVGs used by the profile README.

Run: python scripts/generate_profile_svgs.py
Writes assets/header.svg, assets/stack.svg, assets/footer.svg and assets/cards/*.svg.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

BG_FROM, BG_TO = "#151a17", "#273129"
TEXT, SUB, MUTED = "#f5f6f2", "#c7d1c1", "#8f9b8b"
ACCENT, ACCENT_DEEP = "#afc19f", "#657861"
LINE = "#39473b"
SANS = "'Pretendard','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR','Segoe UI',sans-serif"
MONO = "'JetBrains Mono',Consolas,'SFMono-Regular',monospace"

BASE_STYLE = """
.f{opacity:0;animation:rise .8s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.pulse{animation:pulse 2.4s ease-in-out infinite}
@keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}}
.shine{animation:shine 5s ease-in-out infinite}
@keyframes shine{0%{transform:translateY(-120px)}60%,100%{transform:translateY(420px)}}
"""


def t(text):
    return escape(text)


def text_width(text, size):
    width = 0.0
    for ch in text:
        if ord(ch) > 0x1100:
            width += size * 0.98
        elif ch == " ":
            width += size * 0.32
        elif ch.isupper() or ch.isdigit():
            width += size * 0.63
        else:
            width += size * 0.54
    return width


def defs(extra=""):
    return f"""<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG_FROM}"/><stop offset="1" stop-color="{BG_TO}"/></linearGradient>
  <linearGradient id="accent" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="{ACCENT_DEEP}"/><stop offset="1" stop-color="#c8d6bb"/></linearGradient>
  <linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e4eedb" stop-opacity="0"/><stop offset=".5" stop-color="#e4eedb" stop-opacity=".9"/><stop offset="1" stop-color="#e4eedb" stop-opacity="0"/></linearGradient>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M 28 0 L 0 0 0 28" fill="none" stroke="#d6e0d2" stroke-opacity=".06"/></pattern>
  {extra}
</defs>"""


def chips(items, x, y, max_width, size=12, delay=0.0, step=0.05):
    out, cx, cy = [], x, y
    for i, label in enumerate(items):
        w = text_width(label, size) * 1.06 + 22
        if cx + w > x + max_width:
            cx, cy = x, cy + 32
        out.append(
            f'<g class="f" style="animation-delay:{delay + i * step:.2f}s">'
            f'<rect x="{cx:.1f}" y="{cy}" width="{w:.1f}" height="24" rx="12" fill="#0f1310" fill-opacity=".55" stroke="{ACCENT_DEEP}" stroke-opacity=".7"/>'
            f'<text x="{cx + w / 2:.1f}" y="{cy + 16}" text-anchor="middle" fill="{SUB}" font-size="{size}" font-weight="600">{t(label)}</text></g>'
        )
        cx += w + 8
    return "\n".join(out), cy + 24


def svg(width, height, body, label, extra_defs="", style=""):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="{t(label)}">
<style>{BASE_STYLE}{style}</style>
{defs(extra_defs)}
<g font-family="{SANS}">
{body}
</g>
</svg>
"""


def frame(width, height):
    return (
        f'<rect width="{width}" height="{height}" rx="20" fill="url(#bg)"/>'
        f'<rect width="{width}" height="{height}" rx="20" fill="url(#grid)"/>'
        f'<rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="19.5" fill="none" stroke="{LINE}"/>'
    )


# ---------------------------------------------------------------- header
def header():
    w, h = 1200, 380
    phrases = [
        "동시에 몰리는 요청을 안전하게 처리합니다",
        "측정한 숫자로 병목을 찾고 고칩니다",
        "배포와 운영까지 끝까지 연결합니다",
    ]
    phrase_svg = "\n".join(
        f'<text class="phrase" style="animation-delay:{i * 4}s" x="68" y="262" fill="{TEXT}" font-size="21" font-weight="600">'
        f'<tspan fill="{ACCENT}">› </tspan>{t(p)}</text>'
        for i, p in enumerate(phrases)
    )
    nodes = [
        ("CLIENT", "React", 742, 118, 104),
        ("API", "Spring Boot", 880, 118, 122),
        ("CACHE", "Redis", 1036, 118, 96),
        ("QUEUE", "Worker", 880, 206, 122),
        ("DB", "PostgreSQL", 1036, 206, 96),
    ]
    node_svg = "\n".join(
        f'<g class="f" style="animation-delay:{0.6 + i * 0.12:.2f}s">'
        f'<rect x="{x}" y="{y}" width="{nw}" height="46" rx="10" fill="#1b221d" stroke="{ACCENT_DEEP}"/>'
        f'<text x="{x + nw / 2}" y="{y + 19}" text-anchor="middle" fill="{ACCENT}" font-family="{MONO}" font-size="10" letter-spacing="1.5">{name}</text>'
        f'<text x="{x + nw / 2}" y="{y + 35}" text-anchor="middle" fill="{TEXT}" font-size="13" font-weight="600">{t(sub)}</text></g>'
        for i, (name, sub, x, y, nw) in enumerate(nodes)
    )
    paths = [
        ("M846 141 H880", 0.0),
        ("M1002 141 H1036", 0.5),
        ("M941 164 V206", 1.0),
        ("M1002 229 H1036", 1.5),
        ("M1084 164 V206", 2.0),
    ]
    path_svg = "\n".join(
        f'<path d="{d}" class="flow" stroke="{ACCENT}" stroke-width="1.6" fill="none"/>'
        f'<circle r="3.5" fill="#e4eedb"><animateMotion dur="1.6s" begin="{b}s" repeatCount="indefinite" path="{d}"/></circle>'
        for d, b in paths
    )
    logs = [
        "✓ seat lock acquired · 12ms",
        "✓ outbox event published",
        "✓ 47,994 frames · 0 dropped",
    ]
    log_svg = "\n".join(
        f'<text class="log" style="animation-delay:{i * 1.4:.1f}s" x="742" y="{292 + i * 0}" fill="{SUB}" font-family="{MONO}" font-size="12">{t(line)}</text>'
        for i, line in enumerate(logs)
    )
    style = """
.phrase{opacity:0;animation:cycle 12s infinite}
@keyframes cycle{0%{opacity:0;transform:translateY(10px)}4%,29%{opacity:1;transform:none}33%,100%{opacity:0;transform:translateY(-10px)}}
.log{opacity:0;animation:logs 4.2s infinite}
@keyframes logs{0%{opacity:0}6%,30%{opacity:1}36%,100%{opacity:0}}
.flow{stroke-dasharray:3 5;animation:dash 1s linear infinite}
@keyframes dash{to{stroke-dashoffset:-16}}
.drift{animation:drift 12s ease-in-out infinite alternate}
@keyframes drift{from{transform:translate(0,0)}to{transform:translate(-120px,40px)}}
.caret{animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
"""
    glow = '<radialGradient id="glow"><stop offset="0" stop-color="#7d9476" stop-opacity=".35"/><stop offset="1" stop-color="#7d9476" stop-opacity="0"/></radialGradient>'
    body = f"""{frame(w, h)}
<circle class="drift" cx="900" cy="120" r="360" fill="url(#glow)"/>
<path d="M0 320 C220 286 365 354 565 315 S920 278 1200 312" fill="none" stroke="#c2d0b7" stroke-opacity=".1" stroke-width="1.5"/>
<g class="f" style="animation-delay:.05s"><circle class="pulse" cx="72" cy="66" r="4.5" fill="{ACCENT}"/>
<text x="88" y="71" fill="{SUB}" font-size="13" font-weight="700" letter-spacing="3">BACKEND DEVELOPER · JAVA · SPRING BOOT</text></g>
<text class="f" style="animation-delay:.15s" x="64" y="158" fill="{TEXT}" font-size="66" font-weight="800" letter-spacing="-2">주상혁</text>
<text class="f" style="animation-delay:.25s" x="68" y="200" fill="{SUB}" font-size="20" font-weight="500">데이터 일관성 · 동시성 제어 · 성능 개선</text>
<rect class="f" style="animation-delay:.35s" x="68" y="226" width="420" height="1" fill="{ACCENT_DEEP}"/>
{phrase_svg}
<text class="f" style="animation-delay:.45s" x="68" y="318" fill="{MUTED}" font-family="{MONO}" font-size="12" letter-spacing="1.5">CONCURRENCY / CACHING / RELIABLE PROCESSING / DEPLOYMENT</text>
<g class="f" style="animation-delay:.4s">
<rect x="712" y="52" width="440" height="276" rx="14" fill="#0f1310" fill-opacity=".72" stroke="{ACCENT_DEEP}" stroke-opacity=".7"/>
<path d="M712 92 H1152" stroke="{ACCENT_DEEP}" stroke-opacity=".5"/>
<circle cx="734" cy="72" r="4.5" fill="#83917f"/><circle cx="750" cy="72" r="4.5" fill="#a4b19d"/><circle cx="766" cy="72" r="4.5" fill="#5f6d5c"/>
<text x="788" y="76" fill="{MUTED}" font-family="{MONO}" font-size="11" letter-spacing="1.5">request-flow.log</text>
</g>
{node_svg}
{path_svg}
<text class="f" style="animation-delay:1.2s" x="742" y="292" fill="{ACCENT}" font-family="{MONO}" font-size="12">$</text>
<g transform="translate(14 0)">{log_svg}</g>
<rect class="caret" x="742" y="302" width="8" height="2" fill="{ACCENT}"/>
"""
    return svg(w, h, body, "주상혁 · Backend Developer", extra_defs=glow, style=style)


# ---------------------------------------------------------------- cards
def card_body(x0, idx, label, title, sub, bullets, highlight, tags, col_width, delay=0.1):
    parts = [
        f'<g class="f" style="animation-delay:{delay:.2f}s"><text x="{x0}" y="54" fill="{ACCENT}" font-family="{MONO}" font-size="13" font-weight="700">{idx}</text>'
        f'<text x="{x0 + 30}" y="54" fill="{MUTED}" font-family="{MONO}" font-size="11" letter-spacing="1.6">{t(label)}</text></g>',
        f'<text class="f" style="animation-delay:{delay + .08:.2f}s" x="{x0}" y="96" fill="{TEXT}" font-size="30" font-weight="800" letter-spacing="-.5">{t(title)}</text>',
        f'<text class="f" style="animation-delay:{delay + .14:.2f}s" x="{x0}" y="124" fill="{SUB}" font-size="14.5" font-weight="500">{t(sub)}</text>',
    ]
    y = 158
    for i, b in enumerate(bullets):
        parts.append(
            f'<g class="f" style="animation-delay:{delay + .2 + i * .07:.2f}s"><rect x="{x0}" y="{y - 8}" width="6" height="6" rx="1.5" fill="{ACCENT}"/>'
            f'<text x="{x0 + 16}" y="{y}" fill="{SUB}" font-size="13.5">{t(b)}</text></g>'
        )
        y += 25
    if highlight:
        hw = text_width(highlight, 12.5) * 1.1 + 36
        parts.append(
            f'<g class="f" style="animation-delay:{delay + .45:.2f}s"><rect x="{x0}" y="{y - 4}" width="{hw:.1f}" height="26" rx="7" fill="{ACCENT}" fill-opacity=".12" stroke="{ACCENT}" stroke-opacity=".45"/>'
            f'<circle class="pulse" cx="{x0 + 13}" cy="{y + 9}" r="3.5" fill="{ACCENT}"/>'
            f'<text x="{x0 + 24}" y="{y + 13.5}" fill="{TEXT}" font-size="12.5" font-weight="700">{t(highlight)}</text></g>'
        )
        y += 36
    chip_svg, _ = chips(tags, x0, y + 2, col_width, delay=delay + .5)
    parts.append(chip_svg)
    return "\n".join(parts)


def accent_bar(h):
    return (
        f'<clipPath id="bar"><rect x="0" y="24" width="4" height="{h - 48}" rx="2"/></clipPath>'
        f'<g clip-path="url(#bar)"><rect x="0" y="24" width="4" height="{h - 48}" fill="{ACCENT_DEEP}"/>'
        f'<rect class="shine" x="0" y="0" width="4" height="110" fill="url(#beam)"/></g>'
    )


def project_card(p, w=580, h=330):
    body = frame(w, h) + accent_bar(h) + card_body(
        34, p["idx"], p["label"], p["title"], p["sub"], p["bullets"], p.get("highlight"), p["tags"], w - 68
    )
    arrow = (
        f'<g class="f" style="animation-delay:.3s"><text class="nudge" x="{w - 34}" y="54" text-anchor="end" fill="{ACCENT}" font-size="15" font-weight="700">↗</text></g>'
    )
    style = ".nudge{animation:nudge 2.4s ease-in-out infinite}@keyframes nudge{0%,100%{transform:none}50%{transform:translate(3px,-3px)}}"
    return svg(w, h, body + arrow, p["title"], style=style)


def pair_card():
    w, h = 1200, 340
    left = card_body(
        34, "01", "TEAM OF 4 · 2026.11 – 12 · LIVE EXAM & PROCTORING", "pAIr",
        "AI 활용 역량 진단 플랫폼 — 기업 실전 시험과 카메라 감독 담당",
        [
            "회차·초대·입장, 서버 시각 기준 동시 시작과 마감 자동 제출",
            "웹캠·휴대폰 사진을 GPU 추론 서버로 분석하는 감독 (D-FINE · RTMW)",
            "RunPod 추론 서버 켜기·끄기 자동화, 증거 사진 보관과 자동 파기",
        ],
        None,
        ["Java 21", "Spring Boot", "WebSocket", "PostgreSQL", "React", "TypeScript", "Python", "ONNX Runtime GPU", "RunPod"],
        640,
    )
    metrics = [
        ("20명", "GPU 1장으로 동시 감독", 1.0),
        ("0 / 47,994", "20분 부하 중 버린 사진", 1.0),
        ("0.10s", "경고 지연 p95 (목표 3초)", 0.97),
    ]
    mx, my = 770, 40
    m_svg = [
        f'<g class="f" style="animation-delay:.3s"><rect x="{mx}" y="{my}" width="396" height="260" rx="14" fill="#0f1310" fill-opacity=".6" stroke="{ACCENT_DEEP}" stroke-opacity=".7"/>'
        f'<text x="{mx + 24}" y="{my + 34}" fill="{MUTED}" font-family="{MONO}" font-size="11" letter-spacing="1.6">LOAD TEST · RTX A4500 × 1</text></g>'
    ]
    for i, (value, label, ratio) in enumerate(metrics):
        y = my + 82 + i * 66
        d = 0.5 + i * 0.25
        m_svg.append(
            f'<g class="f" style="animation-delay:{d:.2f}s">'
            f'<text x="{mx + 24}" y="{y}" fill="{TEXT}" font-size="28" font-weight="800">{t(value)}</text>'
            f'<text x="{mx + 372}" y="{y - 4}" text-anchor="end" fill="{SUB}" font-size="12.5">{t(label)}</text>'
            f'<rect x="{mx + 24}" y="{y + 12}" width="348" height="4" rx="2" fill="{LINE}"/>'
            f'<rect x="{mx + 24}" y="{y + 12}" width="{348 * ratio:.0f}" height="4" rx="2" fill="url(#accent)" class="fill" style="animation-delay:{d + .2:.2f}s"/></g>'
        )
    style = (
        ".fill{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:fill 1.4s cubic-bezier(.2,.7,.2,1) forwards}"
        "@keyframes fill{to{transform:scaleX(1)}}"
    )
    body = frame(w, h) + accent_bar(h) + left + "\n".join(m_svg)
    return svg(w, h, body, "pAIr", style=style)


def more_card(w=580, h=330):
    lines = ["프로젝트별 문제 → 해결 → 측정 기록", "아키텍처 다이어그램과 데이터 흐름", "측정 조건과 한계까지 함께 정리"]
    items = "\n".join(
        f'<g class="f" style="animation-delay:{.3 + i * .1:.2f}s"><text x="34" y="{158 + i * 28}" fill="{SUB}" font-size="14"><tspan fill="{ACCENT}">→ </tspan>{t(s)}</text></g>'
        for i, s in enumerate(lines)
    )
    body = f"""{frame(w, h)}{accent_bar(h)}
<g class="f" style="animation-delay:.1s"><text x="34" y="54" fill="{ACCENT}" font-family="{MONO}" font-size="13" font-weight="700">++</text>
<text x="64" y="54" fill="{MUTED}" font-family="{MONO}" font-size="11" letter-spacing="1.6">PORTFOLIO</text></g>
<text class="f" style="animation-delay:.18s" x="34" y="96" fill="{TEXT}" font-size="30" font-weight="800">더 자세한 이야기는</text>
<text class="f" style="animation-delay:.24s" x="34" y="124" fill="{SUB}" font-size="14.5">포트폴리오 사이트에서 프로젝트마다 깊게 다룹니다</text>
{items}
<g class="f" style="animation-delay:.7s"><rect x="34" y="256" width="226" height="42" rx="21" fill="url(#accent)"/>
<text x="147" y="282" text-anchor="middle" fill="#111512" font-size="14" font-weight="800">포트폴리오 보러 가기 <tspan class="nudge">→</tspan></text></g>
"""
    style = ".nudge{animation:nudge 1.6s ease-in-out infinite}@keyframes nudge{0%,100%{transform:none}50%{transform:translateX(4px)}}"
    return svg(w, h, body, "Portfolio", style=style)


PROJECTS = {
    "smartticketing": dict(
        idx="02", label="FULL STACK · CONCURRENCY · REDIS", title="SmartTicketing",
        sub="선호 영화관·좌석 기반 예매와 취소표 자동 선점",
        bullets=["회차·구역 단위 잠금으로 좌석 동시 선점 제어", "Redis Sorted Set 기반 접속 대기열과 순번 조회", "Transactional Outbox 기반 취소 이벤트 처리"],
        highlight="상영시간표 JDBC 결과 행 146,400 → 7,200 (약 95%↓)",
        tags=["Java 21", "Spring Boot", "MySQL", "Redis", "React", "k6", "AWS"],
    ),
    "realtimechat": dict(
        idx="03", label="DISTRIBUTED · WEBSOCKET · PUB/SUB", title="RealTimeChat",
        sub="WebSocket 기반 분산 실시간 채팅 서비스",
        bullets=["STOMP over WebSocket 실시간 메시지 송수신", "Redis Pub/Sub으로 서버 인스턴스 간 메시지 전달", "Nginx 앞단과 Docker 기반 다중 인스턴스 구성"],
        highlight="k6 기능 테스트 HTTP 실패율 0% · WebSocket 연결 성공",
        tags=["Java 21", "Spring Boot", "STOMP", "Redis Pub/Sub", "Docker", "Nginx"],
    ),
    "meetup": dict(
        idx="04", label="FULL STACK · MAP · GROUP PLANNING", title="Meet-Up",
        sub="모임 장소 결정부터 귀가 경로와 정산까지",
        bullets=["모임 방 생성과 참여자 장소 후보 투표", "지도 기반 참여자 출발지와 장소 탐색", "귀가 경로·대중교통 연동과 목적별 정산"],
        highlight="Kakao Maps 지도 · OAuth2 로그인 · WebSocket 연동",
        tags=["Java 21", "Spring Boot", "Spring Security", "Redis", "Oracle", "React"],
    ),
    "ems": dict(
        idx="05", label="FULL STACK · EQUIPMENT OPERATIONS", title="Equipment Management",
        sub="공장 장비와 상태 변경 이력을 관리하는 웹 애플리케이션",
        bullets=["장비 정보와 상태 변경 이력 관리", "검색·필터·대시보드와 변경 이력 조회", "Spring Boot REST API와 React 연동"],
        highlight="장비 수정 + 변경 이력 저장을 한 트랜잭션으로 묶어 정합성 보장",
        tags=["Spring Boot", "Spring Data JPA", "Oracle", "React"],
    ),
    "swingfit": dict(
        idx="06", label="ANDROID · ON-DEVICE VISION", title="SwingFit",
        sub="AI 기반 골프 스윙 영상 분석 Android 앱",
        bullets=["TensorFlow Lite로 단말기 안에서 골프공 검출", "Coarse/Fine Search와 Tracking으로 임팩트 탐색", "공의 궤적과 발사각·캐리 거리 추정 시각화"],
        highlight="GPU Delegate 실패 시 XNNPACK CPU로 자동 전환",
        tags=["Kotlin", "Android", "TensorFlow Lite", "GPU Delegate", "ExoPlayer"],
    ),
}


# ---------------------------------------------------------------- stack
STACK = [
    ("BACKEND", ["Java 21", "Spring Boot", "Spring Security", "Spring Data JPA", "OAuth2", "WebSocket · STOMP", "Flyway"]),
    ("DATA", ["MySQL", "PostgreSQL", "Oracle", "Redis · Sorted Set · Pub/Sub", "AWS S3"]),
    ("FRONTEND", ["React", "TypeScript", "JavaScript", "Vite", "HTML5 · CSS3"]),
    ("MOBILE & AI", ["Kotlin · Android", "TensorFlow Lite", "Python", "ONNX Runtime GPU", "MediaPipe"]),
    ("INFRA & OPS", ["Docker", "AWS EC2", "Nginx", "GitHub Actions", "RunPod"]),
    ("TEST & MEASURE", ["k6", "Playwright", "JUnit 5"]),
]


def stack():
    w = 1200
    rows, y = [], 104
    for i, (label, items) in enumerate(STACK):
        d = 0.15 + i * 0.12
        rows.append(
            f'<g class="f" style="animation-delay:{d:.2f}s"><text x="40" y="{y + 17}" fill="{ACCENT}" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.6">{t(label)}</text></g>'
        )
        chip_svg, bottom = chips(items, 230, y, w - 270, size=13, delay=d + .05, step=.04)
        rows.append(chip_svg)
        y = bottom + 22
        if i < len(STACK) - 1:
            rows.append(f'<rect x="40" y="{y - 11}" width="{w - 80}" height="1" fill="{LINE}"/>')
    h = y + 14
    body = f"""{frame(w, h)}
<g class="f"><circle class="pulse" cx="44" cy="52" r="4.5" fill="{ACCENT}"/>
<text x="60" y="57" fill="{TEXT}" font-size="20" font-weight="800">Tech Stack</text>
<text x="{w - 40}" y="57" text-anchor="end" fill="{MUTED}" font-size="12.5">프로젝트에서 실제로 써 본 기술만 모았습니다</text></g>
<rect x="40" y="78" width="{w - 80}" height="1" fill="{ACCENT_DEEP}"/>
{chr(10).join(rows)}"""
    return svg(w, h, body, "Tech Stack")


# ---------------------------------------------------------------- footer
def footer():
    w, h = 1200, 150
    style = (
        ".wave{animation:wave 9s linear infinite}.wave2{animation:wave 14s linear infinite reverse}"
        "@keyframes wave{to{transform:translateX(-600px)}}"
    )
    wave = "M0 110 C150 80 300 140 450 110 S750 80 900 110 S1200 140 1350 110 S1650 80 1800 110 V150 H0 Z"
    body = f"""<rect width="{w}" height="{h}" rx="20" fill="url(#bg)"/>
<clipPath id="r"><rect width="{w}" height="{h}" rx="20"/></clipPath>
<g clip-path="url(#r)"><path class="wave2" d="{wave}" fill="{ACCENT_DEEP}" fill-opacity=".18" transform="translate(0 6)"/>
<path class="wave" d="{wave}" fill="{ACCENT_DEEP}" fill-opacity=".28"/></g>
<text class="f" x="600" y="64" text-anchor="middle" fill="{TEXT}" font-size="22" font-weight="800">꾸준히 배우고, 원인을 분석하고, 더 나은 구조를 고민합니다.</text>
<text class="f" style="animation-delay:.2s" x="600" y="92" text-anchor="middle" fill="{MUTED}" font-family="{MONO}" font-size="12" letter-spacing="2">THANKS FOR VISITING</text>"""
    return svg(w, h, body, "Footer", style=style)


def main():
    (ASSETS / "cards").mkdir(parents=True, exist_ok=True)
    (ASSETS / "header.svg").write_text(header(), encoding="utf-8")
    (ASSETS / "stack.svg").write_text(stack(), encoding="utf-8")
    (ASSETS / "footer.svg").write_text(footer(), encoding="utf-8")
    (ASSETS / "cards" / "pair.svg").write_text(pair_card(), encoding="utf-8")
    (ASSETS / "cards" / "more.svg").write_text(more_card(), encoding="utf-8")
    for key, p in PROJECTS.items():
        (ASSETS / "cards" / f"{key}.svg").write_text(project_card(p), encoding="utf-8")


if __name__ == "__main__":
    main()
