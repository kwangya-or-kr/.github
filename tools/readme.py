"""profile/README.md를 만든다. 사용: python3 tools/readme.py"""

from pathlib import Path

SITE = "https://www.kwangya.or.kr"
OUT = Path(__file__).resolve().parent.parent / "profile" / "README.md"
DARK = "(prefers-color-scheme: dark)"
NARROW = "(max-width: 600px)"

LINKS = [("link-site", "/", "홈페이지 www.kwangya.or.kr"), ("link-about", "/about#intro", "교회 소개"),
         ("link-worship", "/about#worship", "예배 안내"), ("link-map", "/about#map", "오시는 길")]
CHURCHES = [("church-east", "/about#map-east", "동부광야교회 오시는 길: 서울 광진구 아차산로 603-12"),
            ("church-west", "/about#map-west", "서부광야교회 오시는 길: 서울 서초구 동광로 11길 14 방배중앙교회 건물"),
            ("church-south", "/about#map-south", "남부광야교회 오시는 길: 경기도 안양시 동안구 벌말로 190 인덕원교회 건물")]
CARDS = [("sermons", "/sermons", "주일 설교: 같은 주일, 같은 본문으로 전한 세 교회의 설교"),
         ("bulletins", "/bulletins", "주보: 세 교회의 주일 주보"),
         ("lectures", "/special_lectures", "광야특강: 합동수련회와 차세대교육 강의"),
         ("notices", "/notices", "공지사항: 세 교회의 공지")]
STACK = ["Rhymix", "PHP", "JavaScript", "Playwright", "GitHub Actions"]
HEADER_ALT = ("광야교회. 동부·서부·남부 세 교회로 모입니다. 예배는 매주일 오전 10시 30분, 성찬식은 매월 첫째 주일이며 "
              "예배 뒤에는 소그룹으로 모입니다.")


def source(media: str, name: str) -> str:
    return f'<source media="{media}" srcset="assets/{name}.svg">'


def picture(name: str, alt: str, width: int | None = None, narrow: str | None = None) -> str:
    small = source(f"{NARROW} and {DARK}", f"{narrow}-dark") + source(NARROW, f"{narrow}-light") if narrow else ""
    size = f' width="{width}"' if width else ""
    return f'<picture>{small}{source(DARK, f"{name}-dark")}<img alt="{alt}" src="assets/{name}-light.svg"{size}></picture>'


def linked(items: list[tuple[str, str, str]], width: int | None = None) -> str:
    return " ".join(f'<a href="{SITE}{path}">{picture(name, alt, width)}</a>' for name, path, alt in items)


def main() -> None:
    parts = [
        picture("header", HEADER_ALT, 840, "header-mobile"),
        linked(LINKS),
        "### 세 교회", linked(CHURCHES, 276),
        "### 말씀과 소식", linked(CARDS[:2], 418), linked(CARDS[2:], 418),
        "### 홈페이지를 만드는 도구",
        " ".join(picture(f"stack-{name.lower().replace(' ', '-')}", name) for name in STACK),
    ]
    OUT.write_text("\n\n".join(parts) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
