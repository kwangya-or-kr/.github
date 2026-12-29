"""광야를 걷는 세 사람. 모래 언덕의 높이를 식으로 정하고, 같은 식으로 걷는 길을 만든다."""

from math import pi, sin

STEPS = 48


def dune(x: float, width: float, base: float, amp: float, phase: float) -> float:
    t = x / width * 2 * pi
    return base - amp * (sin(t + phase) + 0.35 * sin(2.3 * t + phase * 1.7))


def dune_path(width: int, height: int, base: float, amp: float, phase: float, fill: str) -> str:
    points = " ".join(f"{x},{dune(x, width, base, amp, phase):.1f}" for x in range(0, width + 1, 10))
    return f'<polygon fill="{fill}" points="0,{height} {points} {width},{height}"/>'


def walk_keyframes(name: str, width: int, base: float, amp: float, phase: float) -> str:
    frames = []
    for i in range(STEPS + 1):
        x = -40 + (width + 80) * i / STEPS
        frames.append(f"{100 * i / STEPS:.2f}%{{transform:translate({x:.1f}px,{dune(x, width, base, amp, phase):.1f}px)}}")
    return f"@keyframes {name}{{{''.join(frames)}}}"


def walker(index: int, width: int, base: float, amp: float, phase: float, seconds: int, start: float) -> str:
    """start는 처음 서 있는 자리(0~1). 뒤따르는 사람은 간격만큼 뒤에서 출발한다."""
    at = start - index * 34 / (width + 80)
    x = -40 + (width + 80) * at
    y = dune(x, width, base, amp, phase)
    size = (1.0, 0.92, 0.84)[index]
    staff = '<path class="staff" d="M8.5 0L7.5-25"/>' if index == 0 else ""
    step = f"animation-delay:-{index * .23:.2f}s"
    return (
        f'<g style="transform:translate({x:.1f}px,{y:.1f}px);animation:walk {seconds}s linear -{seconds * at:.2f}s infinite">'
        f'<g transform="scale({size})"><g class="bob" style="{step}">{staff}'
        f'<g class="leg" style="{step}"><path d="M-1-7L-1 1"/></g><g class="leg b" style="{step}"><path d="M1-7L1 1"/></g>'
        f'<path class="w{index}" d="M0-21C3.8-21 4.8-15 5.6-3.4Q0-2-5.6-3.4C-4.8-15-3.8-21 0-21Z"/>'
        f'<circle class="w{index}" cx=".8" cy="-24" r="4.1"/></g></g></g>'
    )


def scene_style(c: dict, width: int, base: float, amp: float, phase: float) -> str:
    return (
        walk_keyframes("walk", width, base, amp, phase)
        + "@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-1.2px)}}"
        "@keyframes leg{0%,100%{transform:rotate(17deg)}50%{transform:rotate(-17deg)}}"
        "@keyframes twinkle{0%,100%{opacity:.25}50%{opacity:.9}}"
        ".bob{animation:bob .7s ease-in-out infinite}"
        ".leg{transform-origin:0 -7px;animation:leg 1.4s ease-in-out infinite}.leg.b{animation-direction:reverse}"
        f".leg path,.staff{{stroke:{c['accent']};stroke-width:1.9;stroke-linecap:round;fill:none}}.staff{{stroke-width:1.3}}"
        f".w0,.w2{{fill:{c['accent']}}}.w1{{fill:{c['accent2']}}}"
        f".star{{fill:{c['star']};animation:twinkle 4s ease-in-out infinite}}"
    )


def sky(c: dict, stars: list[tuple[float, float, float]], sun: tuple[float, float, float]) -> str:
    if c["star"] == "none":
        return f'<circle cx="{sun[0]}" cy="{sun[1]}" r="{sun[2]}" fill="{c["sun"]}"/>'
    x, y, r = sun
    moon = f'<path fill="{c["sun"]}" d="M{x + r * .3:.1f} {y - r * .95:.1f}A{r} {r} 0 1 0 {x + r * .95:.1f} {y + r * .3:.1f}A{r * .8:.1f} {r * .8:.1f} 0 0 1 {x + r * .3:.1f} {y - r * .95:.1f}Z"/>'
    dots = "".join(f'<circle class="star" cx="{sx}" cy="{sy}" r="{sr}" style="animation-delay:-{i * .7:.1f}s"/>'
                   for i, (sx, sy, sr) in enumerate(stars))
    return moon + dots


def dunes_with_walkers(c: dict, width: int, height: int, base: float, seconds: int, start: float) -> str:
    amp, phase = 7, 0.6
    walkers = "".join(walker(i, width, base, amp, phase, seconds, start) for i in range(3))
    return (
        f'<clipPath id="k"><rect width="{width}" height="{height}" rx="12"/></clipPath><g clip-path="url(#k)">'
        + dune_path(width, height, base - 11, 8, 3.6, c["dune_far"])
        + walkers
        + dune_path(width, height, base, amp, phase, c["dune_near"])
        + "</g>"
    )
