"""Typeset the lighthouse's local print run and pack the two vanilla poster UV regions."""
from pathlib import Path
from random import Random
from PIL import Image, ImageDraw, ImageFont, ImageChops

FONTS = Path('/usr/share/fonts/opentype/urw-base35')
CREAM, RED, INK, GOLD, TEAL = '#eddaa9', '#ac3624', '#192e37', '#e7a33f', '#246364'


def sheet(paper, ink, height=608):
    im = Image.new('RGB', (470, height), paper)
    d = ImageDraw.Draw(im)
    d.rectangle((10, 10, 459, height - 11), outline=ink, width=4)
    d.rectangle((16, 16, 453, height - 17), outline=ink, width=1)

    def line(y, text, width, h, color=ink, face='NimbusSansNarrow-Bold'):
        font = ImageFont.truetype(str(FONTS / (face + '.otf')), 124)
        x0, y0, x1, y1 = font.getbbox(text)
        mask = Image.new('L', (x1-x0, y1-y0))
        ImageDraw.Draw(mask).text((-x0, -y0), text, font=font, fill=255)
        im.paste(color, ((470-width)//2, y, (470-width)//2+width, y+h),
                 mask.resize((width, h), Image.Resampling.LANCZOS))
    return im, d, line


def station():
    im, d, line = sheet(CREAM, INK)
    line(33, 'LAST LIGHT', 400, 91, RED)
    line(139, 'R  A  D  I  O', 394, 38)
    d.rectangle((31, 196, 438, 506), TEAL)
    d.ellipse((117, 222, 355, 460), GOLD)
    d.polygon([(32, 252), (235, 302), (32, 346)], CREAM)
    d.polygon([(438, 242), (235, 302), (438, 344)], CREAM)
    d.polygon([(175, 462), (210, 308), (260, 308), (294, 462)], INK)
    d.polygon([(195, 376), (267, 345), (277, 388), (184, 421)], RED)
    d.rectangle((201, 278, 269, 311), INK)
    d.rectangle((212, 286, 258, 303), CREAM)
    d.polygon([(190, 278), (235, 245), (280, 278)], INK)
    d.polygon([(31, 470), (170, 435), (255, 428), (438, 481), (438, 506), (31, 506)], INK)
    for y in (479, 493):
        for x in range(45, 395, 50):
            d.arc((x, y-9, x+49, y+7), 0, 180, CREAM, 3)
    line(529, 'POINT LOOKOUT', 375, 42)
    return im


def show_print(filename, size=(470, 608)):
    artwork = Path(__file__).resolve().parents[1] / 'art' / filename
    with Image.open(artwork) as poster:
        return poster.convert('RGB').resize(size, Image.Resampling.LANCZOS)


def midnight():
    return show_print('after-midnight-coffee.png')


def curiosities():
    return show_print('wasteland-curiosities-cow.png')


def on_air():
    im, d, line = sheet(RED, CREAM, 363)
    line(46, 'ON AIR', 391, 195, CREAM)
    d.line((34, 266, 436, 266), CREAM, 4)
    line(288, 'PLEASE KEEP QUIET', 364, 32, CREAM)
    return im


def print_run(out):
    from dds_dxt import save_dds
    root = out / 'textures' / 'llr'
    root.mkdir(parents=True, exist_ok=True)
    # Poster01 occupies the upper right of the atlas, Poster02 the upper left.
    for n, poster in enumerate((station(), midnight(), curiosities(), show_print("hazel-nightbird.png"))):
        atlas = Image.new('RGB', (1024, 1024), INK)
        atlas.paste(poster, (554, 0))
        if n == 0:
            atlas.paste(on_air().resize((510, 393)), (1, 2))
        rng = Random(379+n)
        draw = ImageDraw.Draw(atlas)
        for _ in range(3700):
            x, y = rng.randrange(1024), rng.randrange(608)
            draw.line((x, y, x+rng.randrange(1, 4), y), rng.choice((CREAM, INK)))
        grain = Image.frombytes('L', atlas.size, rng.randbytes(1024*1024)).point(lambda i: 215+i//7)
        atlas = ImageChops.multiply(atlas, grain.convert('RGB'))
        save_dds(atlas, root / f'print{n}.dds', fmt='DXT1', mipmaps=True)
    # Preserve Poster01 UVs at double resolution. The artwork includes its own wear.
    board = show_print('listener-wall.png', (940, 1216))
    atlas = Image.new('RGBA', (2048, 2048), '#59351e')
    atlas.paste(board, (1108, 0))
    save_dds(atlas, root / 'print4.dds', fmt='DXT1', mipmaps=True)
    save_dds(Image.new('RGBA', (32, 32), (128, 128, 255, 12)), root / 'paper_n.dds', fmt='DXT5', mipmaps=True)
