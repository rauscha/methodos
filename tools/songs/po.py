"""Polar Orbit (M8 guide, song 4): every phrase, chain and song row, as a model.

DRAFT, 2026-12-11, written by the central agent of the song-4 relay; not reviewed by Andrew.
Sheet: docs/songs/polar-orbit-parts.md (built by `python3 assemble.py po po_tpl.md ...`).
Plan: docs/m8-song4-plan.md. Voices: docs/songs/polar-orbit-instruments.md.

Rows are decimal here and hex in the sheet. One phrase is one bar (16 rows, a row is a
sixteenth, 6 ticks); one chain is eight phrases, one song row, eight bars.

FX lanes are filled from FX1 with no gaps (the kit draws FX by list order). REP repeats the
last command in its own lane (the manual's "^^ next to a FX lane", p. 77), so on the pad the
sweep lives in FX2 and CRD in FX1.

    python3 po.py          # the harmony and register checks
"""
import sys
sys.path.insert(0, sys.path[0])
from common import *

P = {}
def ph(num, *a, **k):
    P[num] = Phrase(num, *a, **k)


def counted(rows, labels):
    """A drum-style staff line: '| kick 1, 2& · rim 3 |'; '?' marks a CHA hit."""
    out = {}
    for x in rows:
        if x.n is None or x.n == "OFF":
            continue
        lab = labels.get((x.n, x.i), labels.get(x.i, x.n))
        beat = x.r // 4 + 1
        sub = ["", "e", "&", "a"][x.r % 4]
        chance = any(f.startswith("CHA") for f in x.fx)
        out.setdefault(lab, []).append(f"{beat}{sub}" + ("?" if chance else ""))
    if not out:
        return "| no notes |"
    return "| " + " · ".join(f"{k} {', '.join(v)}" for k, v in out.items()) + " |"


# ======================================================================= track 1
# Kick (00) and rim (01) from row 04; the hiss (0A) where the drums rest (rows 00-03, 09-0B).
DR = {("C-2", "00"): "kick", ("D-6", "01"): "rim"}

def drums(num, title, step, rows, about=""):
    ph(num, 1, title, step, rows, drum=DR, about=about)
    P[num].staff_override = counted(rows, DR)

drums("10", "kick, soft (row 04)", 9, [Row(0, "C-2", "58", "00"), Row(6, "C-2", "48", "00")],
      about="Beat 1 and the “and” of 2, softer than phrase 11: the pulse arriving.")
drums("11", "kick", 7, [Row(0, "C-2", "68", "00"), Row(6, "C-2", "58", "00")],
      about="Beat 1 and the “and” of 2. No click and no snare yet.")
drums("12", "kick and rim", 7, [Row(0, "C-2", "68", "00"), Row(6, "C-2", "58", "00"),
      Row(8, "D-6", "50", "01", note="beat 3 only: half-time")],
      about="The rim on beat 3 only. Track 1 plays one instrument at a time: the rim cuts the kick's tail two rows after it, when it has already died away.")
drums("13", "kick and a late rim", 7, [Row(0, "C-2", "68", "00"), Row(6, "C-2", "58", "00"),
      Row(8, "D-6", "4C", "01", fx=["MTT 06"], note="six eighth-ticks late, about 24 ms: a hair behind the beat")])
drums("14", "kick, late rim and a ghost", 7, [Row(0, "C-2", "68", "00"), Row(6, "C-2", "58", "00"),
      Row(8, "D-6", "4C", "01", fx=["MTT 06"]),
      Row(14, "D-6", "20", "01", note="a ghost on the “and” of 4, barely there")])

HISS = "| C7 hiss, held (noise: no pitch) |"
ph("15", 1, "hiss (instrument 0A)", 4, [Row(0, "C-7", "60", "0A", note="the set's hiss; held, slow in (2.9 s)")],
   about="Instrument 0A on track 1, which is free here: the drums only play in rows 04 to 08.",
   staff=HISS, tie_out=True)
ph("16", 1, "hiss fading out, bar 5", 9, [Row(0, fx=["VOL 00"], note="no change: gives the REP a command to repeat"),
   Row(1, fx=["REP F8"], note="volume down a little every row")],
   staff="| C7 hiss (tied), fading |", tie_in="C7")
ph("17", 1, "hiss off, bar 7", 9, [Row(8, "OFF", fx=["REP 00"], note="stops the REP; the release (3.7 s) finishes the fade")],
   staff="| hiss (tied) half, released |", tie_in="C7")
ph("18", 1, "hiss fading in (row 09)", 9, [Row(0, "C-7", "60", "0A", fx=["VOL A0"], note="starts 60 below its level"),
   Row(1, fx=["REP 08"], note="volume up a little every row")], staff=HISS, tie_out=True)
ph("19", 1, "hiss, fade-in done (row 09 bar 4)", 9, [Row(0, fx=["REP 00"], note="back at full level: stop")],
   staff="| C7 hiss (tied) |", tie_in="C7")

# ======================================================================= track 2: ticks
# 02 TELEMETRY (DIGITAL MOD): COL 00 + RNL FF on every hit, a new byte each time.
# 03 GEIGER (CLOCKED NOISE): no COL. Lanes: FX1 COL, FX2 RNL, FX3 CHA/MTT/RET, so CHA's left
# side (X) covers the note and its COL/RNL together.
TL = {"02": "data", "03": "click"}

def T(r, n, v, cha=None, mtt=None, ret=None, note=""):
    """A telemetry hit (instrument 02)."""
    fx = ["COL 00", "RNL FF"]
    if cha:
        fx.append(f"CHA {cha}F")
    elif mtt:
        fx.append(f"MTT {mtt}")
    elif ret:
        fx.append(f"RET {ret}")
    return Row(r, n, v, "02", fx=fx, note=note)

def G(r, n, v, cha=None, mtt=None, note=""):
    """A Geiger click (instrument 03)."""
    fx = [f"CHA {cha}F"] if cha else ([f"MTT {mtt}"] if mtt else [])
    return Row(r, n, v, "03", fx=fx, note=note)

def ticks(num, title, step, rows, about=""):
    ph(num, 2, title, step, rows, drum={}, about=about)
    P[num].staff_override = counted(rows, TL)

ticks("20", "sparse a (row 03)", 9, [T(2, "G-7", "28", cha="8"), T(7, "F-7", "20", mtt="03"), G(11, "C-7", "24", cha="6")],
      about="Three hits, two of them on a coin toss. The data has only just started.")
ticks("21", "sparse b (row 03)", 9, [T(5, "A-7", "24", cha="8"), T(10, "F-7", "2C"), G(14, "G-6", "20", cha="6")])
ticks("22", "on a", 6, [T(1, "F-7", "24", cha="A"), T(3, "G-7", "30", mtt="02"), G(6, "C-7", "20", cha="8"),
      T(9, "A-7", "2C", cha="8"), T(11, "F-7", "34"), T(14, "G-7", "24", cha="6")],
      about="Six slots, four on chance; one nudged late (MTT 02, 8 ms). Every telemetry hit carries COL 00 and RNL FF: a different byte each time.")
ticks("23", "on b", 6, [T(2, "G-7", "2C"), T(5, "F-7", "24", cha="8"), G(7, "G-6", "20", cha="A"),
      T(10, "A-7", "30", mtt="03"), T(13, "F-7", "28", cha="8"), G(15, "C-7", "1C", cha="6")])
ticks("24", "on, with a roll", 6, [T(1, "F-7", "24", cha="A"), T(4, "G-7", "30", mtt="02"), G(9, "C-7", "20", cha="8"),
      T(12, "A-7", "34", ret="43", note="a roll: every 3 ticks, each a little quieter, until row E"),
      T(14, "F-7", "20", cha="6")])
FULL_A = [T(1, "F-7", "30", cha="B"), T(2, "G-7", "28"), T(4, "A-7", "34", mtt="03"), G(6, "C-7", "24"),
          T(7, "F-7", "2C", cha="8"), T(9, "G-7", "38"), T(11, "A-7", "2C", cha="A"), G(12, "G-6", "20", cha="8"),
          T(14, "F-7", "34", mtt="02"), T(15, "G-7", "24", cha="6")]
ticks("25", "full a", 6, FULL_A, about="Ten slots, five on chance.")
ticks("26", "full b", 6, [T(2, "A-7", "30"), T(3, "F-7", "24", cha="8"), T(5, "G-7", "34", mtt="03"), G(7, "C-7", "28", cha="A"),
      T(8, "F-7", "2C"), T(10, "A-7", "38", cha="B"), T(13, "G-7", "30"), G(14, "G-6", "24", cha="8"), T(15, "F-7", "28", cha="6")])
ticks("27", "full, with a roll", 6, [T(1, "F-7", "30", cha="B"), T(2, "G-7", "28"), T(4, "A-7", "34", mtt="03"), G(6, "C-7", "24"),
      T(9, "G-7", "38"), T(12, "A-7", "38", ret="43", note="the roll"), T(14, "F-7", "24")])
ticks("28", "full a, seeded", 6, [Row(0, fx=["SED 2A"], note="the same random results from here, every pass")] + FULL_A,
      about="Phrase 25 with SED 2A on row 0 (no note): rows 07 and 08 both start with it, so the satellite sends the same packet twice.")
ticks("29", "thinning a (row 09)", 9, [T(3, "G-7", "24", cha="6"), T(9, "F-7", "20", cha="4"), G(13, "C-7", "1C", cha="4")])
ticks("2A", "thinning b (row 09)", 9, [T(6, "A-7", "1C", cha="4"), T(12, "F-7", "18", cha="3")])

# ======================================================================= track 3: bass (04)
def bass(num, title, step, n, v, about="", flats=False, note=""):
    ph(num, 3, title, step, [Row(0, n, v, "04", note=note)], about=about, flats=flats, tie_out=True)

bass("30", "F pedal (A, bar 1)", 3, "F-1", "58", about="One note held for two bars. Instrument 04 plays its own octave (F2) inside the patch, so nothing doubles it.")
bass("31", "F pedal restruck, soft (A, bars 3 and 7)", 3, "F-1", "40", note="softly: since 6.6 the envelope picks up from where it is")
bass("32", "F pedal restruck (A, bar 5)", 3, "F-1", "4C")
bass("33", "D (B, bars 1–2): Dm11", 3, "D-2", "58", about="Under the frozen stack the same five notes read as Dm11.")
bass("34", "B♭ (B, bars 3–4): B♭maj13♯11", 3, "A#1", "54", flats=True)
bass("35", "F (B, bars 5–6): Fmaj9", 3, "F-1", "54")
bass("36", "C (B, bars 7–8): C6 add 4", 3, "C-2", "54")
bass("37", "the last F (row 0A)", 9, "F-1", "50", note="held until the OFF in bar 6")

# ======================================================================= track 4: pad (05)
# FX1 always CRD; the sweep's CUT/REP in FX2 and RTO in FX3, so REP never repeats a CRD.
def pad_staff(bank):
    return {"00": "| F3, bank 00: F3 C4 G4 A4 E5 (Fmaj9), held |",
            "01": "| bank 01: F3 B3 G4 A4 D5 (G/F), held |"}[bank]

ph("40", 4, "strike F-3, Fmaj9", 2, [Row(0, "F-3", "70", "05", fx=["CRD 00"], note="one note for the whole row; CRD 00 makes sure the bank is Fmaj9")],
   staff=pad_staff("00"), tie_out=True,
   about="Struck at the top of every song row: playback can start on any row, and Live mode can cue any chain. Since 6.6 the strike picks up from the current level, so it shouldn't be heard (Unverified).")
ph("41", 4, "CRD 01: G/F", 2, [Row(0, fx=["CRD 01"], note="no note: C4 sinks to B3, E5 to D5; no re-attack")], staff=pad_staff("01"))
ph("42", 4, "CRD 00: Fmaj9", 2, [Row(0, fx=["CRD 00"], note="back up: B3 to C4, D5 to E5")], staff=pad_staff("00"))
ph("43", 4, "strike, filter shut, opening (row 00 bar 1)", 2, [
    Row(0, "F-3", "70", "05", fx=["CRD 00", "CUT 10"], note="the cutoff nearly shut"),
    Row(1, fx=["CRD 00", "REP 04", "RTO 70"], note="REP 04: most likely 1 a row (REP counts quarters since 3.0); RTO stops it at 70, the instrument's own CUTOFF")],
   staff="| F3, bank 00, filter closed and opening over six bars |", tie_out=True,
   about="The opening. From row 1 the cutoff climbs one step a row: 96 rows, six bars, from 10 to 70.")
ph("44", 4, "CRD 01, sweep off (row 00 bar 7)", 2, [Row(0, fx=["CRD 01", "REP 00"], note="the filter has reached 70; REP 00 ends the REP so it can't leak into row 01")],
   staff=pad_staff("01"))
ph("45", 4, "strike, filter closing (row 0A bar 1)", 9, [
    Row(0, "F-3", "70", "05", fx=["CRD 00", "CUT 70"], note="from where it lives"),
    Row(1, fx=["CRD 00", "REP FC", "RTO 10"], note="down 1 a row, stopping at 10")],
   staff="| F3, bank 00, filter closing over six bars |", tie_out=True)
ph("46", 4, "OFF, sweep off (row 0A bar 7)", 9, [Row(0, "OFF", fx=["CRD 00", "REP 00"], note="stays on Fmaj9; the release takes 3.7 s")],
   staff="| (Fmaj9, tied) released: rest whole |", tie_in="F3")

# ======================================================================= track 5: bells (06)
# Always G-5: table 06 (TIC 00) picks the pitch, one table row per bell that rings.
BL = {"06": "bell"}

def bells(num, title, step, rows, about=""):
    ph(num, 5, title, step, rows, drum={}, about=about)
    P[num].staff_override = counted(rows, BL)

def B(r, v, cha=None, fx=(), note=""):
    f = list(fx) + ([f"CHA {cha}F"] if cha else [])
    return Row(r, "G-5", v, "06", fx=f, note=note)

bells("50", "sparse a", 9, [B(4, "48"), B(10, "38", cha="A")])
bells("51", "sparse b", 9, [B(0, "40", cha="8"), B(8, "48"), B(14, "30", cha="6")])
bells("52", "the signal found (row 01 bar 1)", 9, [Row(0, fx=["SED 07"], note="seed: row 01's dropouts are the same every time"),
      B(4, "48", fx=["THO 00"], note="the table back to its row 0: the tune always starts on A5")],
      about="SED 07 on row 0 (no note), and THO 00 on the first bell. Phrase 50 otherwise, without its chance hit.")
bells("53", "fuller a", 5, [B(0, "4C"), B(4, "40", cha="B"), B(8, "48"), B(12, "38", cha="8")],
      about="Every bell is G-5 on instrument 06; its table chooses the note. CHA's X is the note's chance out of F.")
bells("54", "fuller b", 5, [B(2, "44"), B(6, "3C", cha="A"), B(10, "48"), B(14, "34", cha="8")])
FULL_BELL_A = [B(2, "3C", cha="B"), B(4, "48"), B(8, "50"), B(10, "3C", cha="A"), B(12, "44")]
bells("55", "full a", 5, [B(0, "50")] + FULL_BELL_A,
      about="Six of the eight eighth-note slots, two of them on chance. Never all eight: each bell cuts the last one's tail, and the gaps are where the tail and the echoes live.")
bells("56", "full b", 5, [B(0, "4C"), B(4, "44"), B(6, "38", cha="B"), B(8, "4C"), B(12, "48"), B(14, "34", cha="8")])
bells("57", "full c", 5, [B(2, "44"), B(4, "4C"), B(6, "38", cha="A"), B(10, "48"), B(12, "40"), B(14, "38", cha="B")])
bells("58", "full a, seeded", 5, [B(0, "50", fx=["SED 07"], note="seed: the same dropouts every time this chain plays")] + FULL_BELL_A,
      about="Phrase 55 with SED 07 on its first bell.")
bells("59", "thinning", 9, [B(2, "40"), B(8, "3C", cha="8"), B(12, "34", cha="6")])
bells("5A", "the last bells a", 9, [B(4, "38")])
bells("5B", "the last bells b", 9, [B(8, "30", cha="8")])

# ======================================================================= track 6: lead (07)
ph("60", 6, "theme bar 1 (and 5): Fmaj9", 8, [Row(0, "A-5", "58", "07"), Row(8, "G-5", "50", "07"),
   Row(12, "E-5", "50", "07", note="tied into the next bar (FE in the chain)")], tie_out=True,
   about="The falling sigh, A G E. Bar 2 of the theme is FE in the chain: E5 simply holds, and its vibrato arrives.")
ph("62", 6, "theme bar 3: G/F", 8, [Row(0, "D-5", "54", "07"),
   Row(8, "B-5", "5C", "07", fx=["PSL 0C"], note="slides up a sixth over an eighth note: the Lydian B, the one note only the A section has")],
   tie_out=True)
ph("63", 6, "theme bar 4: G/F", 8, [Row(8, "A-5", "50", "07")], tie_in="B5", tie_out=True)
ph("64", 6, "theme bar 6: Fmaj9", 8, [Row(0, "C-5", "50", "07", note="the low point")], tie_out=True)
ph("65", 6, "theme bar 7: G/F", 8, [Row(0, "D-5", "54", "07"), Row(8, "G-5", "54", "07")], tie_out=True)
ph("66", 6, "theme bar 8: G/F", 8, [Row(0, "A-5", "58", "07", fx=["PSL 06"], note="slides up a step; held over the bar line into the next row")],
   tie_out=True)
ph("67", 6, "theme bar 3 varied (row 07): the turn", 9, [Row(0, "D-5", "54", "07"),
   Row(6, "B-5", "50", "07", fx=["PSL 03"], note="a quick scoop up to B"), Row(7, "A-5", "48", "07"),
   Row(8, "B-5", "5C", "07", note="the long B, on time")], tie_out=True)
ph("68", 6, "theme bar 8 varied (row 07): the climb to C6", 9, [Row(0, "A-5", "58", "07", fx=["PSL 06"]),
   Row(8, "C-6", "54", "07", fx=["PSL 06"], note="up a third; held into row 08, where the counter-line starts on F6")], tie_out=True)
ph("69", 6, "the long B fading (row 09 bar 4)", 9, [Row(0, fx=["VOL 00"], note="no change: the command the REP repeats"),
   Row(1, fx=["REP F8"], note="volume down a little every row")], tie_in="B5",
   staff="| B5 (tied) whole, fading |")
ph("6A", 6, "OFF (row 09 bar 6)", 9, [Row(0, "OFF", fx=["REP 00"], note="the release (0.6 s) and the delay take what's left")],
   staff="| rest whole (the OFF ends the fade) |")

CL = [("90", "F-5", "54", "bar 1, over D: the third of Dm11", None),
      ("91", "E-5", "50", "bar 2, over D: the ninth", None),
      ("92", "D-5", "50", "bar 3, over B♭: the third", None),
      ("93", "E-5", "54", "bar 4, over B♭: the ♯11, the sweetest note in B", "PSL 06"),
      ("94", "C-5", "4C", "bar 5, over F: the fifth", None),
      ("95", "D-5", "50", "bar 6, over F: the sixth (the sky's D)", None),
      ("96", "G-5", "54", "bars 7–8, over C: held two bars, a step under the A theme's A5", "PSL 06")]
for num, n, v, t, psl in CL:
    ph(num, 6, "counter-line, " + t, 8, [Row(0, n, v, "07", fx=[psl] if psl else [],
       note="a slow slide up from the note before" if psl else "")], tie_out=True)
# Applied by the orchestrating session (2026-12-11): the first note enters on beat 3, so the
# theme's last note (A5; C6 in row 07) is held over the bar line for two beats first.
P["90"].rows = [Row(8, "F-5", "54", "07", note="enters on beat 3: until then the theme's last note holds over the bar line")]
P["90"].title = "counter-line, bar 1, over D: the third of Dm11, from beat 3"
P["90"].staff_override = "| (the theme's last note, tied) half  F5 half → |"
P["90"].about = ("One long note a bar, following the bass from above. The first one waits until beat 3, so "
                 "the theme's last note (A5, the fifth of Dm11) rings over the bar line for two beats. Row 08 "
                 "plays these same phrases an octave up: chain 63 has 0C in every TSP cell.")

# ======================================================================= track 7: sky (08)
ph("70", 7, "sky on F (A)", 4, [Row(0, "F-4", "60", "08", note="the pad's root, an octave up")],
   staff="| F4 grains, held |", tie_out=True)
ph("71", 7, "sky on D (B)", 4, [Row(0, "D-4", "60", "08", note="the B section's first bass note; it holds under all four")],
   staff="| D4 grains, held |", tie_out=True)

# ======================================================================= track 8: dust (09)
ph("80", 8, "dust", 4, [Row(0, "C-8", "60", "09", note="sparse pops; held")], staff="| C8 crackle, held (no pitch) |", tie_out=True)

# ======================================================================= shared
ph("FD", "any", "OFF", 9, [Row(0, "OFF")], about="Shared: an OFF on row 0 starts the release of whatever the track holds.",
   staff="| rest whole (the OFF on row 0 releases the note) |")
ph("FE", "any", "empty", 2, [], about="Shared: empty. Whatever is sounding carries on.",
   staff="| no new note (whatever is sounding carries on) |")
ph("FC", "any", "the end: HOP FF", 9, [Row(15, fx=["HOP FF"], note="HOP FF stops this track (manual p. 77)")],
   about="Shared: the last phrase of every track in row 0B. Row F's HOP FF stops the track instead of letting it loop back to row 00.",
   staff="| no new note; the track stops after row F |")

# ======================================================================= chains
E7 = ["FE"] * 7
C = {
    # track 1
    "10": ["10"] * 8, "11": ["11"] * 8, "12": ["12", "12", "12", "13", "12", "12", "14", "13"],
    "13": ["15"] + E7, "14": ["15", "FE", "FE", "FE", "16", "FE", "17", "FE"],
    "15": ["18", "FE", "FE", "19", "FE", "FE", "FE", "FE"],
    # track 2
    "20": ["20", "21"] * 4, "21": ["22", "23", "22", "24"] * 2,
    "22": ["28", "26", "25", "27", "25", "26", "25", "27"], "23": ["22", "23", "20", "21", "29", "2A", "29", "2A"],
    # track 3
    "30": ["30", "FE", "31", "FE", "32", "FE", "31", "FE"], "31": ["33", "FE", "34", "FE", "35", "FE", "36", "FE"],
    "32": ["37", "FE", "FE", "FE", "FE", "FD", "FE", "FE"],
    # track 4
    "40": ["43", "FE", "41", "FE", "42", "FE", "44", "FE"], "41": ["40", "FE", "41", "FE", "42", "FE", "41", "FE"],
    "42": ["40"] + E7, "43": ["45", "FE", "41", "FE", "42", "FE", "46", "FE"],
    # track 5
    "50": ["52", "51", "50", "51", "50", "51", "50", "51"], "51": ["50", "51"] * 4,
    "52": ["53", "54"] * 4, "53": ["58", "56", "57", "56", "55", "56", "57", "56"],
    "54": ["55", "56", "53", "54", "50", "59", "51", "59"], "55": ["5A", "5B", "5A", "FE", "5A", "FE", "FE", "FE"],
    # track 6
    "60": ["60", "FE", "62", "63", "60", "64", "65", "66"], "61": ["90", "91", "92", "93", "94", "95", "96", "FE"],
    "62": ["60", "FE", "67", "63", "60", "64", "65", "68"], "63": ["90", "91", "92", "93", "94", "95", "96", "FE"],
    "64": ["60", "FE", "62", "69", "FE", "6A", "FE", "FE"],
    # tracks 7 and 8
    "70": ["70"] + E7, "71": ["71"] + E7,
    "80": ["80"] + E7, "81": ["80", "FE", "FE", "FD", "FE", "FE", "FE", "FC"],
    # row 0B: the hiss's last fade, ending in HOP FF (chain 14 is also row 03's, so a copy)
    "16": ["15", "FE", "FE", "FE", "16", "FE", "17", "FC"],
    # the end: the silence chain with HOP FF in its last bar (row 0B, tracks 2 to 7)
    "FD": ["FD"] + ["FE"] * 6 + ["FC"],
    # shared: the silence chain the finished song puts in every empty cell (spec.py)
    "FE": ["FD"] + E7,
}
CTSP = {"63": ["0C"] * 8}  # chain transpose per phrase (hex), as Low Tide's chains carry it

CORDER = ["13", "14", "15", "16", "10", "11", "12", "20", "21", "22", "23", "30", "31", "32", "40", "41", "42", "43",
          "50", "51", "52", "53", "54", "55", "60", "61", "62", "63", "64", "70", "71", "80", "81", "FE", "FD"]
CTRACK = {k: k[0] for k in CORDER}
CTRACK["FE"] = CTRACK["FD"] = "any"
CSTEP = {"13": 4, "14": 9, "15": 9, "16": 9, "10": 9, "11": 9, "12": 7, "20": 9, "21": 6, "22": 6, "23": 9,
         "30": 3, "31": 3, "32": 9, "40": 2, "41": 2, "42": 3, "43": 9,
         "50": 9, "51": 9, "52": 5, "53": 5, "54": 9, "55": 9,
         "60": 8, "61": 8, "62": 9, "63": 9, "64": 9, "70": 4, "71": 4, "80": 4, "81": 9, "FE": 9, "FD": 9}
CDESC = {
    "13": "hiss: struck, held", "14": "hiss: struck, fades from bar 5, off in bar 7",
    "15": "hiss: fades in over three bars", "16": "hiss: as 14, then HOP FF: the end (row 0B)",
    "10": "kick, soft", "11": "kick",
    "12": "kick and rim; the rim late in bars 4, 7 and 8; a ghost in bar 7",
    "20": "sparse data", "21": "data on, a roll every fourth bar", "22": "full data, seeded (the same packet each time)",
    "23": "thinning: on, sparse, then almost nothing",
    "30": "F pedal, restruck every two bars", "31": "the B line: D, B♭, F, C", "32": "the last F, off in bar 6",
    "40": "the opening: filter shut, opening over six bars; the banks alternate",
    "41": "the A pad: Fmaj9 and G/F, two bars each", "42": "the B pad: Fmaj9, frozen",
    "43": "the closing: filter shutting over six bars; off in bar 7",
    "50": "sparse bells; SED and THO: the signal arrives the same way every time", "51": "sparse bells, not seeded",
    "52": "fuller bells, not seeded", "53": "full bells, seeded: the same rhythm every row, the tune sliding through it",
    "54": "thinning bells", "55": "the last few bells",
    "60": "the theme", "61": "the counter-line", "62": "the theme varied: the turn, the climb to C6",
    "63": "the counter-line an octave up (TSP 0C)", "64": "the theme's first half; the long B fades",
    "70": "sky on F", "71": "sky on D", "80": "dust", "81": "dust, off in bar 4; HOP FF at the end",
    "FE": "silence: an OFF, then nothing (the finished song's empty cells)",
    "FD": "the end: an OFF, then nothing, then HOP FF (row 0B's silent tracks)"}

# ======================================================================= song rows
SONG = [
    ("00", {1: "13", 4: "40", 7: "70", 8: "80"}),
    ("01", {1: "13", 4: "41", 5: "50", 7: "70", 8: "80"}),
    ("02", {1: "13", 3: "30", 4: "41", 5: "51", 7: "70", 8: "80"}),
    ("03", {1: "14", 2: "20", 3: "30", 4: "41", 5: "52", 7: "70", 8: "80"}),
    ("04", {1: "10", 2: "21", 3: "30", 4: "41", 5: "53", 7: "70", 8: "80"}),
    ("05", {1: "11", 2: "21", 3: "30", 4: "41", 5: "53", 6: "60", 7: "70", 8: "80"}),
    ("06", {1: "12", 2: "21", 3: "31", 4: "42", 5: "53", 6: "61", 7: "71", 8: "80"}),
    ("07", {1: "12", 2: "22", 3: "30", 4: "41", 5: "53", 6: "62", 7: "70", 8: "80"}),
    ("08", {1: "12", 2: "22", 3: "31", 4: "42", 5: "53", 6: "63", 7: "71", 8: "80"}),
    ("09", {1: "15", 2: "23", 3: "30", 4: "41", 5: "54", 6: "64", 7: "70", 8: "80"}),
    ("0A", {1: "13", 3: "32", 4: "43", 5: "55", 7: "70", 8: "80"}),
    ("0B", {1: "16", 2: "FD", 3: "FD", 4: "FD", 5: "FD", 6: "FD", 7: "FD", 8: "81"}),
]
FINAL_STEP = 9  # the finished song arrives at step 9 (the build) and stays for step 10

# Workbench song rows while the parts are built (steps 2 to 8): (row, track, chain, step, until),
# the shape tools/m8_overpass.py's W has. Row 00 is the A loop, row 01 the B loop.
W = [("00", 4, "40", 2, 2), ("00", 4, "41", 3, 8), ("01", 4, "42", 3, 8),
     ("00", 3, "30", 3, 8), ("01", 3, "31", 3, 8),
     ("00", 7, "70", 4, 8), ("01", 7, "71", 4, 8), ("00", 8, "80", 4, 8), ("01", 8, "80", 4, 8),
     ("00", 1, "13", 4, 6), ("01", 1, "13", 4, 6),
     ("00", 5, "53", 5, 8), ("01", 5, "52", 5, 8),
     ("00", 2, "21", 6, 8), ("01", 2, "22", 6, 8),
     ("00", 1, "12", 7, 8), ("01", 1, "12", 7, 8),
     ("00", 6, "60", 8, 8), ("01", 6, "61", 8, 8)]

TRACKS = [{"n": 1, "name": "Hiss", "step": 4, "until": 6}, {"n": 1, "name": "Kick, rim, hiss", "step": 7},
          {"n": 2, "name": "Ticks", "step": 6}, {"n": 3, "name": "Bass", "step": 3}, {"n": 4, "name": "Pad", "step": 2},
          {"n": 5, "name": "Bells", "step": 5}, {"n": 6, "name": "Lead", "step": 8},
          {"n": 7, "name": "Sky", "step": 4}, {"n": 8, "name": "Dust", "step": 4}]

# The pad's banks (intervals above F-3), for the roll and the demo, as Overpass's VOICING.
BANKS = {"00": ["00", "07", "0E", "10", "17"], "01": ["00", "06", "0E", "10", "15"]}
# The bells' table 06 (TIC 00): transposes above G-5, one per bell that rings; HOP shares row 6.
BELL_TABLE = ["02", "09", "07", "02", "00", "07", "0A"]

# ======================================================================= harmony
CH = {"Fmaj9": chord_set("F A C E G"), "G/F": chord_set("F G A B D"),
      "Dm11": chord_set("D F A C E G"), "B♭maj13♯11": chord_set("A# D F A C E G"),
      "F6/9": chord_set("F A C E G D"), "C6add4": chord_set("C E G A F D")}
A_H = ["Fmaj9", "Fmaj9", "G/F", "G/F", "Fmaj9", "Fmaj9", "G/F", "G/F"]
B_H = ["Dm11", "Dm11", "B♭maj13♯11", "B♭maj13♯11", "F6/9", "F6/9", "C6add4", "C6add4"]
HARM = {r: A_H for r in ["00", "01", "02", "03", "04", "05", "07", "09", "0A"]}
HARM.update({"06": B_H, "08": B_H})
ALLOWED = {
    ("68", 8): "C6 over G/F: the variation's climb (plan: D G A C6); the eleventh of G, the fifth of the F bass, and the seventh of the Dm11 it is held into",
}
HARMONY = [  # for the spec's harmony list (bar, chord, roman, bass, upper, move, step)
    dict(bar=1, chord="Fmaj9", roman="I", bass="F", upper="F3 C4 G4 A4 E5", move="home: the five-note stack", step=2, hold=2),
    dict(bar=3, chord="G/F", roman="II/I", bass="F", upper="F3 B3 G4 A4 D5", move="C4 sinks to B3, E5 to D5: the Lydian ♯4", step=2, hold=2),
    dict(bar=5, chord="Fmaj9", roman="I", bass="F", upper="F3 C4 G4 A4 E5", move="back up", step=2, hold=2),
    dict(bar=7, chord="G/F", roman="II/I", bass="F", upper="F3 B3 G4 A4 D5", move="down again; the theme's A5 waits for Fmaj9", step=2, hold=2),
    dict(bar=9, chord="Dm11", roman="vi", bass="D", upper="F3 C4 G4 A4 E5", move="the stack frozen; the bass renames it", step=3, hold=2),
    dict(bar=11, chord="B♭maj13♯11", roman="IV", bass="B♭", upper="F3 C4 G4 A4 E5", move="E is the ♯11: the dreamiest", step=3, hold=2),
    dict(bar=13, chord="Fmaj9", roman="I", bass="F", upper="F3 C4 G4 A4 E5", move="home, with the sky's D: F6/9", step=3, hold=2),
    dict(bar=15, chord="C6 add 4", roman="V", bass="C", upper="F3 C4 G4 A4 E5", move="no B, no leading tone: it leans back to F", step=3, hold=2),
]


def pad_voicing(bank):
    return [parse("F-3") + int(x, 16) for x in BANKS[bank]]


def register_grid(row):
    """Per 16th of one song row: the lead's pitch and the pad's five notes (bank followed by CRD)."""
    cells = dict(SONG)[row]
    lead, pad = {}, {}
    if 6 in cells:
        cur = None
        tsp = CTSP.get(cells[6], [])
        for bar, phn in enumerate(C[cells[6]]):
            t = int(tsp[bar], 16) if tsp else 0
            rows = {x.r: x for x in P[phn].rows} if phn in P else {}
            for r in range(16):
                x = rows.get(r)
                if x is not None and x.n == "OFF":
                    cur = None
                elif x is not None and x.n:
                    cur = parse(x.n) + t
                lead[bar * 16 + r] = cur
    if 4 in cells:
        bank, on = None, False
        for bar, phn in enumerate(C[cells[4]]):
            rows = {x.r: x for x in P[phn].rows} if phn in P else {}
            for r in range(16):
                x = rows.get(r)
                if x is not None:
                    if x.n == "OFF":
                        on = False
                    elif x.n:
                        on, bank = True, "00"
                    for f in x.fx:
                        if f.startswith("CRD"):
                            bank = f.split()[1]
                pad[bar * 16 + r] = pad_voicing(bank) if on and bank else []
    return lead, pad


if __name__ == "__main__":
    u, e = check(SONG, C, P, CH, HARM, ALLOWED, skip_tracks=(1, 2, 5, 8))
    print("UNEXPECTED:", *u, sep="\n  ")
    print("EXPECTED:", *e, sep="\n  ")
    bell = {(parse("G-5") + int(x, 16)) % 12 for x in BELL_TABLE}
    for name, cs in CH.items():
        out = sorted(SHARP_NAMES[p] for p in bell - cs)
        print(f"bells over {name}: outside the chord: {out or 'none'}")
    names = SHARP_NAMES
    rubs = set()
    for row, _ in SONG:
        lead, pad = register_grid(row)
        for s, lp in lead.items():
            if lp is None:
                continue
            for pp in pad.get(s, []):
                d = abs(lp - pp)
                if d in (1, 13):
                    rubs.add((row, s // 16 + 1, f"{names[lp % 12]}{lp // 12}", f"{names[pp % 12]}{pp // 12}", d))
    print("lead/pad half steps and minor ninths (row, bar, lead, pad, semitones):")
    for x in sorted(rubs):
        print("  ", x)
    for k in ["60", "62", "63", "67", "68", "90", "96", "12", "14", "22", "25", "55", "52"]:
        print(k, P[k].staff())

THEADS = {"1": "Track 1: kick and rim (instruments 00, 01), and the hiss (0A) where they rest",
          "2": "Track 2: the ticks (instruments 02 TELEMETRY and 03 GEIGER)",
          "3": "Track 3: the bass (instrument 04)", "4": "Track 4: the pad (instrument 05)",
          "5": "Track 5: the bells (instrument 06; table 06 picks the pitch)",
          "6": "Track 6: the lead, the A theme (instrument 07)",
          "7": "Track 7: the sky (instrument 08)", "8": "Track 8: the dust (instrument 09)",
          "9": "Track 6: the lead, the B counter-line (instrument 07)",
          "shared": "Shared phrases (any track)"}
FIRST = ""
