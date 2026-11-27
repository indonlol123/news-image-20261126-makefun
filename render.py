#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page.

A single-page newspaper (1024x1024) built with Pillow and DejaVu fonts.
Everything is fixed: same fonts, same colours, no clock, no random
numbers, so two runs produce the same PNG bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "entry.png")

CREAM = (248, 244, 233)
INK = (20, 20, 20)
FAINT = (96, 92, 84)
CRIMSON = (170, 28, 34)
OCEAN = (30, 70, 130)
LEAF = (32, 110, 62)
OCHRE = (176, 124, 12)
CARD = (255, 253, 246)
EDGE = (206, 198, 178)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


TITLE = lambda s: load("DejaVuSerif-Bold.ttf", s)
BODY = lambda s: load("DejaVuSerif.ttf", s)
SANS = lambda s: load("DejaVuSans.ttf", s)
SANS_B = lambda s: load("DejaVuSans-Bold.ttf", s)


def fit_text(canvas, text, fnt, width):
    """Split text into lines that each fit inside width pixels."""
    out, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if canvas.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def draw_lines(canvas, x, y, lines, fnt, colour, step):
    for line in lines:
        canvas.text((x, y), line, font=fnt, fill=colour)
        y += step
    return y


def draw_card(canvas, box, number, tag, headline, blurb, source, tint):
    """One story card: number + coloured tag, headline, blurb, source."""
    x, y, w, h = box
    canvas.rectangle([x, y, x + w, y + h], fill=CARD, outline=EDGE, width=1)
    pad = 12
    ix, iy = x + pad, y + pad
    iw = w - 2 * pad
    canvas.text((ix, iy), number, font=SANS_B(13), fill=tint)
    canvas.text((ix + 34, iy), tag, font=SANS_B(12), fill=tint)
    iy += 24
    head_f = TITLE(19)
    lines = fit_text(canvas, headline, head_f, iw)[:2]
    iy = draw_lines(canvas, ix, iy, lines, head_f, INK, 24)
    iy += 5
    body_f = SANS(13)
    lines = fit_text(canvas, blurb, body_f, iw)[:2]
    iy = draw_lines(canvas, ix, iy, lines, body_f, INK, 18)
    canvas.text((ix, iy + 6), source, font=SANS(10), fill=FAINT)


def main():
    sheet = Image.new("RGB", (PAGE, PAGE), CREAM)
    canvas = ImageDraw.Draw(sheet)

    # ---- masthead ---------------------------------------------------
    canvas.rectangle([MARGIN, 30, PAGE - MARGIN, 33], fill=INK)
    name = "THE WORLD IN A DAY"
    name_f = TITLE(58)
    nw = canvas.textlength(name, font=name_f)
    canvas.text(((PAGE - nw) / 2, 44), name, font=name_f, fill=INK)
    dateline = "THURSDAY 26 NOVEMBER 2026  •  TWELVE STORIES FROM AROUND THE WORLD"
    dl_f = SANS_B(13)
    dw = canvas.textlength(dateline, font=dl_f)
    canvas.text(((PAGE - dw) / 2, 118), dateline, font=dl_f, fill=CRIMSON)
    canvas.rectangle([MARGIN, 146, PAGE - MARGIN, 149], fill=INK)

    # ---- lead story -------------------------------------------------
    lx, ly, lw = MARGIN, 166, PAGE - 2 * MARGIN
    canvas.text((lx, ly), "KUWAIT  •  DRONE STRIKE", font=SANS_B(14), fill=CRIMSON)
    lead_f = TITLE(38)
    head = "Two Italian technicians killed in drone strike on Kuwait"
    lines = fit_text(canvas, head, lead_f, lw)
    y = draw_lines(canvas, lx, ly + 28, lines, lead_f, INK, 46)
    deck_f = SANS(16)
    deck = ("Rome says two of its citizens died in the attack as Tehran denies "
            "any role — the latest flashpoint in a Gulf already on edge.")
    y = draw_lines(canvas, lx, y + 8, fit_text(canvas, deck, deck_f, lw),
                   deck_f, INK, 22) + 6
    canvas.text((lx, y), "Sources: BBC World, Al Jazeera", font=SANS(11), fill=FAINT)
    lead_bottom = y + 26
    canvas.rectangle([MARGIN, lead_bottom, PAGE - MARGIN, lead_bottom + 2],
                     fill=CRIMSON)

    # ---- story grid -------------------------------------------------
    stories = [
        ("02", "ECB", "Spain's Hernández de Cos to lead the ECB",
         "The Spanish economist succeeds Christine Lagarde at the European Central Bank.",
         "oneturn.news", OCEAN),
        ("03", "TRADE", "US proposes tariffs on 14 trade partners",
         "Washington cites industrial overcapacity as it raises duties on more countries.",
         "oneturn.news", OCHRE),
        ("04", "RED SEA", "Houthis strike Saudi Red Sea port",
         "The coalition says it downed a drone near Jeddah and a missile over Riyadh.",
         "webindia123", CRIMSON),
        ("05", "UKRAINE", "Trump urges Putin to pull back as war grinds on",
         "Zelensky warns of a new mass strike on energy infrastructure.",
         "The Hindu / The Guardian", CRIMSON),
        ("06", "GAZA", "Gaza strike kills nine, including Hamas minister",
         "Khaled Abu Nada, deputy education minister, is among the dead.",
         "bagrounds.org / Times of Israel", CRIMSON),
        ("07", "HEALTH", "Ebola cases in DR Congo pass 12,000",
         "The outbreak is now the second-largest in history, officials say.",
         "oneturn.news", LEAF),
        ("08", "HEALTH", "Cheaper HIV shot lenacapavir reaches Africa",
         "The long-acting injection rolls out at a lower price across Africa.",
         "oneturn.news", LEAF),
        ("09", "SPAIN", "Diesel tanker capsizes off Ibiza",
         "The vessel carried about 7,000 tonnes of diesel; one crew member died.",
         "oneturn.news", OCEAN),
        ("10", "SUDAN", "Drone strike kills 15 in Blue Nile",
         "The attack in Sudan's Blue Nile state adds to a mounting civilian toll.",
         "oneturn.news", CRIMSON),
        ("11", "BRITAIN", "UK net migration lowest since 1997",
         "Indians are the largest group both arriving and leaving, figures show.",
         "The Hindu", OCEAN),
        ("12", "EGYPT", "Giza fire death toll rises to 31",
         "Egypt's health minister visits the injured as the toll climbs.",
         "webindia123", OCHRE),
    ]

    grid_top = lead_bottom + 16
    gap = 14
    col_w = (PAGE - 2 * MARGIN - 2 * gap) // 3
    row_h = 148
    for idx, story in enumerate(stories):
        row, col = divmod(idx, 3)
        bx = MARGIN + col * (col_w + gap)
        by = grid_top + row * (row_h + gap)
        draw_card(canvas, (bx, by, col_w, row_h), *story)

    # ---- colophon: fills the twelfth grid cell ----------------------
    cx = MARGIN + 2 * (col_w + gap)
    cy = grid_top + 3 * (row_h + gap)
    canvas.rectangle([cx, cy, cx + col_w, cy + row_h], fill=INK)
    canvas.text((cx + 12, cy + 14), "ABOUT THIS PAGE",
                font=SANS_B(13), fill=(232, 214, 160))
    note_f = SANS(12)
    note = ("One page, twelve stories: the day's world news as reported on "
            "26 November 2026. Headlines are shortened for print; facts "
            "follow the sources named on each story.")
    ny = draw_lines(canvas, cx + 12, cy + 42,
                    fit_text(canvas, note, note_f, col_w - 24),
                    note_f, (238, 234, 222), 17)
    canvas.text((cx + 12, ny + 10), "Compiled 26 November 2026",
                font=SANS(10), fill=(180, 176, 164))

    # ---- footer -----------------------------------------------------
    fy = grid_top + 4 * row_h + 3 * gap + 12
    canvas.rectangle([MARGIN, fy, PAGE - MARGIN, fy + 1], fill=EDGE)
    foot = "The World in a Day  •  26 November 2026  •  Sources: BBC, Al Jazeera, The Hindu, The Guardian, Times of Israel, oneturn.news, webindia123, bagrounds.org"
    ff = SANS(10)
    fw = canvas.textlength(foot, font=ff)
    canvas.text(((PAGE - fw) / 2, fy + 8), foot, font=ff, fill=FAINT)

    sheet.save(TARGET, format="PNG", optimize=True)
    print("wrote", TARGET)


if __name__ == "__main__":
    main()
