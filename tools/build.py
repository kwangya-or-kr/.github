"""조직 프로필의 그림(profile/assets/*.svg)을 만든다.

사용: python3 tools/build.py <NotoSerifKR[wght].ttf 경로>
필요: fonttools. 글꼴은 https://github.com/google/fonts/tree/main/ofl/notoserifkr (OFL)
"""

import sys
from pathlib import Path

from scene import dunes_with_walkers, scene_style, sky
from serif import Serif
from theme import THEMES, svg

OUT = Path(__file__).resolve().parent.parent / "profile" / "assets"
TITLE = "광야교회"
TAGLINE = "동부 · 서부 · 남부 세 교회로 모이는"
SHARED = ["주일 설교", "주보", "광야특강", "교회 소식"]
FACTS = [("예배", "매주일 오전 10:30"), ("성찬식", "매월 첫째 주일"), ("예배 뒤", "소그룹 모임"), ("모이는 곳", "광진 · 서초 · 안양")]

# (파일 이름, 교회 이름, 주소 두 줄, 나침반 점 자리)
CHURCHES = [
    ("church-east", "동부광야교회", ("서울 광진구", "아차산로 603-12"), (1, 0)),
    ("church-west", "서부광야교회", ("서울 서초구 동광로 11길 14", "방배중앙교회 건물"), (-1, 0)),
    ("church-south", "남부광야교회", ("경기도 안양시 동안구 벌말로 190", "인덕원교회 건물"), (0, 1)),
]
# (파일 이름, 제목, 설명, 꼬리표, 그림)
CARDS = [
    ("sermons", "주일 설교", "같은 주일, 같은 본문으로 전한 세 교회의 설교", ["듣기", "요약"], "wave"),
    ("bulletins", "주보", "세 교회의 주일 주보를 한곳에서 봅니다", ["보기", "PDF"], "page"),
    ("lectures", "광야특강", "합동수련회와 차세대교육 강의를 모았습니다", ["강의", "수련회"], "book"),
    ("notices", "공지사항", "세 교회의 공지를 모아 봅니다", ["동부", "서부", "남부"], "bell"),
]
LINKS = [("link-site", "www.kwangya.or.kr", "globe"), ("link-about", "교회 소개", "info"),
         ("link-worship", "예배 안내", "clock"), ("link-map", "오시는 길", "pin")]
STACK = ["Rhymix", "PHP", "JavaScript", "Playwright", "GitHub Actions"]

ICONS = {
    "globe": '<circle r="6"/><path d="M-6 0h12M0-6c2.6 3 2.6 9 0 12M0-6c-2.6 3-2.6 9 0 12"/>',
    "info": '<circle r="6"/><path d="M0-.6v3.4M0-3v.1"/>',
    "clock": '<circle r="6"/><path d="M0-3.2V0l2.3 1.5"/>',
    "pin": '<path d="M0 6.4C-3 3-4.7.9-4.7-1.6a4.7 4.7 0 0 1 9.4 0C4.7.9 3 3 0 6.4Z"/><circle cy="-1.7" r="1.5"/>',
}
ARROW = '<path d="M0 0h13M7.5-5.5 13 0 7.5 5.5"/>'


def text_width(text: str, size: float) -> float:
    """기기마다 글꼴이 달라 조금 넉넉하게 잡은 어림값."""
    ratio = lambda ch: 0.93 if "가" <= ch <= "힣" else 0.31 if ch in " .·" else 0.6
    return sum(ratio(ch) for ch in text) * size


def text(x: float, y: float, size: float, cls: str, value: str, extra: str = "") -> str:
    return f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" class="{cls}"{extra}>{value}</text>'


def cycle_line(x: float, y: float, size: float) -> tuple[str, str]:
    """"함께 나누는 ○○"에서 뒤 낱말만 바뀐다. 앞말을 안 보이게 함께 넣어 글꼴이 달라도 자리가 맞는다."""
    seconds, share = 3 * len(SHARED), 100 / len(SHARED)
    style = (f"@keyframes cyc{{0%{{opacity:0}}3%,{share - 2:.0f}%{{opacity:1}}{share + 1:.0f}%,100%{{opacity:0}}}}"
             f".cyc{{opacity:0;animation:cyc {seconds}s ease-in-out infinite}}.cyc.first{{opacity:1}}")
    words = "".join(
        f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" class="cyc{" first" if i == 0 else ""}" style="animation-delay:{i * 3}s">'
        f'<tspan fill-opacity="0">함께 나누는 </tspan><tspan class="accent" font-weight="600">{word}</tspan></text>'
        for i, word in enumerate(SHARED))
    return text(x, y, size, "muted", "함께 나누는") + words, style


def facts_card(x: float, y: float, width: float, delay: float) -> str:
    rows = "".join(
        text(x + 20, y + 62 + i * 24, 13, "accent", key)
        + text(x + width - 20, y + 62 + i * 24, 13, "ink", value, ' text-anchor="end"')
        for i, (key, value) in enumerate(FACTS))
    return (f'<g class="r" style="animation-delay:{delay}s"><rect class="card" x="{x + .5}" y="{y + .5}" width="{width - 1}" height="152" rx="12"/>'
            + text(x + 20, y + 28, 13, "muted", "주일 예배")
            + f'<path class="ic" style="stroke-width:1;stroke-opacity:.3" d="M{x + 20} {y + 40}h{width - 40}"/>{rows}</g>')


def header(c: dict, serif: Serif) -> str:
    width, height, base = 840, 252, 224
    line, cycle = cycle_line(26, 154, 20)
    stars = [(330, 30, 1.2), (372, 82, .9), (412, 26, 1), (492, 96, 1.2), (308, 128, .9), (505, 34, .9), (440, 142, 1)]
    body = (
        sky(c, stars, (438, 74, 20)) + dunes_with_walkers(c, width, height, base, 80, .46)
        + f'<g class="r">{text(26, 48, 17, "muted", TAGLINE)}</g>'
        + f'<g class="r" style="animation-delay:.12s">{serif.path(TITLE, 23, 114, 62, 900, "ink")}</g>'
        + f'<g class="r" style="animation-delay:.24s">{line}</g>' + facts_card(530, 16, 310, .36))
    return svg(width, height, c, body, scene_style(c, width, base, 7, .6) + cycle, f"{TAGLINE} {TITLE}")


def header_mobile(c: dict, serif: Serif) -> str:
    width, height, base = 360, 376, 350
    line, cycle = cycle_line(14, 130, 18)
    stars = [(250, 24, 1), (330, 88, 1.1), (262, 100, .9), (342, 26, .9)]
    body = (
        sky(c, stars, (302, 58, 16)) + dunes_with_walkers(c, width, height, base, 44, .55)
        + f'<g class="r">{text(14, 32, 15, "muted", TAGLINE)}</g>'
        + f'<g class="r" style="animation-delay:.12s">{serif.path(TITLE, 12, 92, 52, 900, "ink")}</g>'
        + f'<g class="r" style="animation-delay:.24s">{line}</g>' + facts_card(0, 150, 360, .36))
    return svg(width, height, c, body, scene_style(c, width, base, 7, .6) + cycle, f"{TAGLINE} {TITLE}")


def church(c: dict, serif: Serif, name: str, address: tuple[str, str], point: tuple[int, int]) -> str:
    dx, dy = point
    compass = (f'<g transform="translate(240,120)"><circle class="ic" r="13" style="stroke-opacity:.35"/>'
               f'<path class="ic" style="stroke-opacity:.35" d="M0-13v3M0 13v-3M-13 0h3M13 0h-3"/>'
               f'<g class="point"><circle class="accent" cx="{dx * 13}" cy="{dy * 13}" r="4"/></g></g>')
    style = "@keyframes glow{0%,100%{opacity:1}50%{opacity:.35}}.point{animation:glow 3.6s ease-in-out infinite}"
    body = ('<rect class="card" x=".5" y=".5" width="275" height="151" rx="12"/><g class="r">'
            + serif.path(name, 20, 41, 21, 700, "ink")
            + f'<g class="ic" transform="translate(240,34)">{ARROW}</g>'
            + text(20, 71, 13, "muted", address[0]) + text(20, 91, 13, "muted", address[1])
            + f'<g class="ic" transform="translate(27,125) scale(.95)">{ICONS["pin"]}</g>'
            + text(40, 129.5, 13, "accent", "오시는 길") + f"</g>{compass}")
    return svg(276, 152, c, body, style, f"{name} {' '.join(address)}")


def art(kind: str) -> tuple[str, str]:
    """카드 오른쪽 아래의 작은 그림. 원점은 그림의 가운데."""
    if kind == "wave":
        heights = [6, 12, 20, 11, 26, 16, 22, 9, 15, 7]
        bars = "".join(f'<path class="ic bar" style="stroke-width:2.6;animation-delay:-{i * .37:.2f}s" d="M{-36 + i * 8} {-h / 2}v{h}"/>'
                       for i, h in enumerate(heights))
        return bars, "@keyframes bar{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.4)}}.bar{animation:bar 1.8s ease-in-out infinite}"
    if kind == "page":
        lines = "".join(f'<path class="ln" pathLength="1" style="animation-delay:{i * .25}s" d="M{8} {-9 + i * 6}h{w}"/>' for i, w in enumerate([14, 18, 11, 16]))
        return (f'<path d="M4-17h20l7 7v27H4ZM24-17v7h7"/>{lines}',
                "@keyframes ln{0%{stroke-dashoffset:1}18%,85%{stroke-dashoffset:0;opacity:1}100%{stroke-dashoffset:0;opacity:0}}"
                ".ln{stroke-dasharray:1;animation:ln 7s ease-in-out infinite}")
    if kind == "book":
        return ('<path d="M12-11c-5-4-12-4-18-2v24c6-2 13-2 18 2 5-4 12-4 18-2v-24c-6-2-13-2-18 2ZM12-11v24"/>'
                '<path class="leaf" d="M12-11c4-3.4 8-4 12-3.4v23c-4-.4-8 .6-12 4.4"/>',
                "@keyframes leaf{0%,55%{transform:scaleX(1)}80%,100%{transform:scaleX(-1)}}"
                ".leaf{transform-origin:12px 0;animation:leaf 6s ease-in-out infinite alternate}")
    return ('<g class="bell"><path d="M4 9c3-3 3-6 3-11a8 8 0 0 1 16 0c0 5 0 8 3 11ZM12 13a3.2 3.2 0 0 0 6 0M15-10v-3"/></g>',
            "@keyframes bell{0%,80%,100%{transform:rotate(0)}84%,92%{transform:rotate(11deg)}88%,96%{transform:rotate(-11deg)}}"
            ".bell{transform-origin:15px -13px;animation:bell 6s ease-in-out infinite}")


def card(c: dict, serif: Serif, title: str, note: str, chips: list[str], kind: str) -> str:
    x, tags = 24, []
    for chip in chips:
        w = text_width(chip, 12) + 22
        tags.append(f'<rect class="chip" x="{x:.1f}" y="86.5" width="{w:.1f}" height="23" rx="11.5"/>'
                    + text(round(x + w / 2, 1), 102.3, 12, "accent", chip, ' text-anchor="middle"'))
        x += w + 8
    drawing, style = art(kind)
    body = ('<rect class="card" x=".5" y=".5" width="417" height="129" rx="12"/><g class="r">'
            + serif.path(title, 23, 42, 21, 700, "ink") + f'<g class="ic" transform="translate(380,35)">{ARROW}</g>'
            + text(24, 67, 13.5, "muted", note) + "".join(tags)
            + f'</g><g class="ic" transform="translate(357,95)">{drawing}</g>')
    return svg(418, 130, c, body, style, f"{title}: {note}")


def pill(c: dict, label: str, icon: str | None) -> str:
    pad = 34 if icon else 14
    width = round(pad + text_width(label, 13) + 14)
    mark = f'<g class="ic" style="stroke-width:1.4" transform="translate(20,16)">{ICONS[icon]}</g>' if icon else ""
    # 글자 자리의 가운데에 맞춰, 글꼴이 달라도 좌우 여백이 치우치지 않게 한다.
    middle = pad + (width - pad - 14) / 2
    body = (f'<g class="r"><rect class="card" x=".5" y=".5" width="{width - 1}" height="31" rx="15.5"/>{mark}'
            + text(middle, 20.6, 13, "ink", label, ' text-anchor="middle" font-weight="500"') + "</g>")
    return svg(width, 32, c, body, "", label)


def build(font: Path) -> dict[str, str]:
    chars = "".join(sorted(set(TITLE + "".join(x[1] for x in CHURCHES + CARDS))))
    serif, files = Serif(font, chars), {}
    for theme, c in THEMES.items():
        files = {
            **files,
            f"header-{theme}": header(c, serif),
            f"header-mobile-{theme}": header_mobile(c, serif),
            **{f"{key}-{theme}": church(c, serif, name, address, point) for key, name, address, point in CHURCHES},
            **{f"{key}-{theme}": card(c, serif, *rest) for key, *rest in CARDS},
            **{f"{key}-{theme}": pill(c, label, icon) for key, label, icon in LINKS},
            **{f"stack-{name.lower().replace(' ', '-')}-{theme}": pill(c, name, None) for name in STACK},
        }
    return files


def main() -> None:
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        sys.exit(__doc__)
    OUT.mkdir(parents=True, exist_ok=True)
    files = build(Path(sys.argv[1]))
    for name, content in files.items():
        (OUT / f"{name}.svg").write_text(content, encoding="utf-8")
    print(f"{len(files)}개, {sum(len(v.encode()) for v in files.values()) // 1024}KB")


if __name__ == "__main__":
    main()
