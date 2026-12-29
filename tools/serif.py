"""제목 글자를 도형으로 바꾼다. README 그림 안에서는 웹 글꼴을 받을 수 없어 Noto Serif KR을 윤곽선으로 넣는다."""

import io
from functools import lru_cache
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer


class Serif:
    def __init__(self, path: Path, chars: str):
        self._path, self._chars = path, chars
        self._font = lru_cache(maxsize=None)(self._load)

    def _load(self, weight: int) -> TTFont:
        font = TTFont(self._path)
        options = Options()
        options.layout_features = []
        subsetter = Subsetter(options)
        subsetter.populate(text=self._chars)
        subsetter.subset(font)
        buffer = io.BytesIO()
        font.save(buffer)
        buffer.seek(0)
        return instancer.instantiateVariableFont(TTFont(buffer), {"wght": weight})

    def path(self, text: str, x: float, y: float, size: float, weight: int, cls: str, track: float = -0.02) -> str:
        font = self._font(weight)
        glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
        scale, pos, parts = size / font["head"].unitsPerEm, x, []
        for char in text:
            name = cmap[ord(char)]
            pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
            glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, pos, y)))
            parts.append(pen.getCommands())
            pos += glyphs[name].width * scale + size * track
        return f'<path class="{cls}" d="{"".join(parts)}"/>'
