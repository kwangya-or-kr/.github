"""색과 공통 스타일. 색은 홈페이지 디자인 토큰(layouts/kwangya/css/tokens.css)과 같은 값이다."""

LIGHT = {
    "ink": "#1F2221", "muted": "#6B6F6B", "line": "#DEDCD4", "card": "#F8F8F4",
    "accent": "#3B563F", "accent2": "#7E9A83", "dune_far": "#EFEDE3", "dune_near": "#E4E2D5",
    "sun": "#F1DFB4", "star": "none", "seal": "#3B563F",
}
DARK = {
    "ink": "#E6EAE6", "muted": "#9EA79F", "line": "#2C3730", "card": "#161D18",
    "accent": "#A3C4A9", "accent2": "#6F9077", "dune_far": "#18201B", "dune_near": "#212B25",
    "sun": "#E5C88E", "star": "#E6EAE6", "seal": "#4F7457",
}
THEMES = {"light": LIGHT, "dark": DARK}

SANS = ("-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Pretendard','Malgun Gothic',"
        "'Noto Sans KR',sans-serif")


def base_style(c: dict) -> str:
    return (
        f"text{{font-family:{SANS}}}"
        f".ink{{fill:{c['ink']}}}.muted{{fill:{c['muted']}}}.accent{{fill:{c['accent']}}}"
        f".card{{fill:{c['card']};stroke:{c['line']}}}"
        f".chip{{fill:none;stroke:{c['accent2']};stroke-opacity:.7}}"
        f".ic{{fill:none;stroke:{c['accent']};stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}}"
        # 기본값을 보이는 상태로 두어, 움직임을 끈 기기에서도 내용이 그대로 나온다.
        "@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}"
        ".r{animation:rise .8s cubic-bezier(.2,.7,.2,1) both}"
    )


REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def svg(width: int, height: int, c: dict, body: str, extra: str = "", label: str = "") -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img"><title>{label}</title>'
        f"<style>{base_style(c)}{extra}{REDUCED}</style>{body}</svg>\n"
    )
