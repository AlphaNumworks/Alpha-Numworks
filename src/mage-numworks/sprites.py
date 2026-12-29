from operator import index
from pathlib import Path
import kandinsky

SIZE = 16

def list_sprites():
    return sorted(
        path.stem
        for path in Path.cwd().iterdir()
        if path.suffix == ".spr" and path.is_file()
    )


def draw_sprite(name, x, y, scale: int = 0, /):
    if not isinstance(name, str):
        raise TypeError("sprite name must be a string")

    if scale > 4: scale = 4
    if scale < 1: scale = 1
    scale = int(scale)

    filename = name + ".spr"
    path = Path(filename)
    if path.name != filename:
        raise ValueError("sprite name must be a basename")
    data = path.read_bytes()
    if len(data) != SIZE ** 2: #validate the file
        raise ValueError(f"{filename} must contain exactly 256 bytes")

    x, y = index(x), index(y)
    for offset, p in enumerate(data):
        opacity = p & 3
        if opacity == 0:
            continue

        row, column = divmod(offset, SIZE)
        px, py = x + column * scale, y + row * scale
        # https://github.com/AlphaNumworks/Alpha-Sprites/blob/de30056e42449013921b0a33bf456c67b7354fed/views/CanvaView.hpp#L32-L35
        red = ((p >> 6) * 85)
        green = (((p >> 4) & 3) * 85)
        blue = (((p >> 2) & 3) * 85)
        if opacity < 3:
            bg_red, bg_green, bg_blue = kandinsky.get_pixel(px, py)
            weight = opacity * 85
            background_weight = 256 - weight
            red = ((red * weight + (bg_red) * background_weight) >> 8)
            green = ((green * weight + (bg_green) * background_weight) >> 8)
            blue = ((blue * weight + (bg_blue) * background_weight) >> 8)
        kandinsky.fill_rect(px, py, scale, scale, (red, green, blue))

def draw_sprites(sprites, /):
    for name, x, y in sprites:
        draw_sprite(name, x, y)
