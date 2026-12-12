# Polar Orbit: the parts

**DRAFT, 2026-12-11. Written by the central agent of the Song 4 relay; not reviewed by Andrew.**
The third sheet in the relay (plan, voices, parts, pages). It brings together
`docs/m8-song4-plan.md` (the plan, a DRAFT) and `docs/songs/polar-orbit-instruments.md` (the
voices, a DRAFT): every phrase, chain and song row, then a check of the whole. The phrases come
from `tools/songs/po.py`; the sheet is rebuilt with
`cd tools/songs && python3 assemble.py po po_tpl.md ../../docs/songs/polar-orbit-parts.md`.
Nothing here has been played on the device.

**Two decisions applied by the orchestrating session, 2026-12-11** (in `po.py`, and below as
changes 4 and 10): the counter-line's first note now enters on beat 3, so the theme's last note
holds over the bar line; and the song ends after row 0B (`HOP FF`) instead of looping.

## Changes, and the choices that are his

### Changes to the plan

1. **The hiss is on track 1** (instrument 0A, `C-7`), in rows 00–03 and 09–0B only, where the
   drums don't play. It fades out over bars 5–7 of row 03 (a `VOL` and `REP` fade, then an OFF) so
   it is gone a bar before the kick arrives in row 04, and fades back in over the first three bars
   of row 09. **Reason:** one track can't play the pops (09) and the hiss together (voices file,
   note 4); track 1 is the only track free in exactly the rows where a hiss can be heard. The
   orchestrating session made this call. **His choice:** without it, the dust is pops only and the
   reverb tail is the only bed.
2. **The sky is an octave up: F4 in the A rows, D4 in the B rows** (the plan said F3/D3).
   **Reason:** sine grains at 175 Hz murmur rather than shimmer (voices file, note 5). No new
   pitch: F is the pad's root, D the B section's first bass note. Made by the orchestrating session.
3. **Every held part is struck again at the top of every song row**, not once per section: the
   pad (`F-3`), sky, dust, hiss and bass. **Reason:** with one strike per section, playback
   started from a middle row is silent on those tracks, and step 10's Live mode cues chains, which
   then have to start with a note. Since 6.6 a same-instrument strike picks up the envelope from its
   current level (changelog; his notes), so the strike should be inaudible. **Unverified**
   (section 10, check 1), with a fallback that needs no new chains.
4. **The counter-line's first note enters on beat 3** (row 8 of phrase 90), not on the downbeat.
   **Applied by the orchestrating session** (it was offered here as his choice). The theme's last
   note is now held over the bar line for two beats before the counter-line's F5 (F6 in row 08)
   comes in: in row 06 the A5 sounds as the fifth of Dm11, the plan's "resolves by the harmony
   moving under it"; in row 08 the held note is row 07's C6, the seventh of Dm11. Played straight
   into row 06 or 08 (from the song view, or cued in Live mode), the first two beats of the lead are
   silent.
5. **The bass plays F1 only; no F2 doubling.** Instrument 04 plays its own octave inside the patch
   (voices file); the plan's "soft F2 octave allowed late in the row" is not used.
6. **Row 0B ends with the hiss, not the dust.** The sky's OFF is on bar 1 (it fades over about two
   bars), the dust's on bar 4, and the hiss fades out over bars 5–7, last. The plan's table had the
   dust last; its mood paragraph ends "until the hiss is all that's left", which this follows.
7. **The pad's last chord is Fmaj9.** In row 0A the bank stays on `00` in bar 7, where the A
   pattern would change to G/F: the OFF releases home, not the Lydian chord.
8. **The ticks use only F, G and A** (`F-7`, `G-7`, `A-7` on TELEMETRY), the three pitches every
   chord in the song contains, so the data never rubs against the harmony. The voices file
   suggested `C-7` to `G-7`; F7–A7 are 2.8–3.5 kHz, still the plan's "2–8 kHz feel". The Geiger
   clicks (`C-7`, `G-6`) set a clock, not a pitch.
9. **Row 08's counter-line an octave up is chain transpose**: chain 63 holds the same phrases as
   chain 61 with `0C` in every TSP cell, rather than seven new phrases. `tools/songs/spec.py` and
   `assemble.py` gained an optional TSP column for this (`po.CTSP`); Overpass and Faded Polaroid
   regenerate byte-identical.

10. **The song ends instead of looping.** **Applied by the orchestrating session.** Every track's
    last chain in row 0B ends in the shared phrase `FC`, whose row F holds `HOP FF` (manual p. 77:
    "HOPFF stops playback of the current track"). Chain 14 also plays in row 03, so row 0B's track 1
    gets a copy, chain 16, ending in FC; the dust's chain 81 (row 0B only) ends in FC; and tracks 2
    to 7 get chain FD, the silence chain with FC as its last bar. The earlier songs loop (an empty
    song row sends every track back to row 00); this is the first that stops. **Unverified**
    (section 10, check 16): that the hiss's release finishes before the stop, and what the transport
    does when all eight tracks have stopped.

### Changes to the voices file

Recorded at the top of `docs/songs/polar-orbit-instruments.md` too.

1. **REP values: `REP 04`, not `REP 01`, for one step a row.** Tim, 3.0 meetup [0:40:49]: REP's
   precision became "four times slower… you see the fraction here 0.25, .5". So `01` most likely
   adds a quarter a row, and the pad's 10-to-70 sweep would take 24 bars. Down is `REP FC`. The
   fades use `REP F8` / `REP 08` (two a row). **Unverified** (section 10, check 3).
2. **RTO is absolute.** Tim, 4.0 meetup [0:17:56]: RTO sets "the absolute stop position of whatever
   the effects command is". So if the cutoff command turns out to be relative, the sweep is
   `CUT A0`, `REP 04`, `RTO 70` (the voices file had `RTO 00`).
3. **The bells' `HOP 00` shares row 6** with the F6, as Overpass's stab table does (its HOP sits
   on the last note's row, which the guide already teaches). Row 7 is empty. The voices file's
   version (HOP on a row 7 of its own) is the fallback. Either way the count is the check: seven
   rings before A5 returns.
4. **The sky: notes `F-4`/`D-4`, and EQ `--` (none) instead of slot 05.** Slot 05 is a side-mode
   low cut at 500 Hz; with the sky now at 294–349 Hz it would fold the sky to mono, against the
   plan's "wide sky". The pad keeps slot 05.
5. **The hiss (0A) is played on track 1** (change 1 above).
6. **Telemetry notes `F-7`, `G-7`, `A-7`** (change 8 above).

### Open choices for Andrew

- The hiss on track 1 (change 1), and whether its fades should be longer or shorter.
- **Two rubs in the plan's fixed notes** (section 9): the counter-line's F5 over the pad's E5 in
  the first bar of each B row (a half step; F6 against E5 in row 08, a minor ninth). Both are the
  third and ninth of Dm11 a step apart, a cluster ambient pads use on purpose; if it bites on his
  speakers, the remedy would change a fixed note (F5 to A5), so it is only flagged.
- Row 08's octave-up line ends on G6, so the theme's return in row 09 starts a seventh lower (A5)
  instead of a step up. Keeping the plan's G6; the alternative is a G5 in bar 8 of row 08.

## 1. Header

| | |
|---|---|
| Title | Polar Orbit |
| Tempo | 78 BPM: a row (sixteenth) is 6 ticks, 0.19 s; a bar 3.08 s; a song row of eight bars 24.6 s |
| Key | F: the A rows in F Lydian (B natural), the B rows in F major (B♭) |
| Length | twelve song rows of eight bars, 96 bars, 4:55 |
| Groove | straight; no groove. MTT pushes the rim and some ticks a few milliseconds late |
| Samples | none: every sound is synthesized |

| Track | Part | Instruments |
|---|---|---|
| 1 | Kick and rim; the hiss where they rest | 00 WALL KICK, 01 DUST RIM; 0A HISS |
| 2 | Ticks | 02 TELEMETRY, 03 GEIGER |
| 3 | Bass | 04 GROUND |
| 4 | Pad | 05 SKY PAD |
| 5 | Bells | 06 SIGNAL (with table 06) |
| 6 | Lead | 07 WHISTLE |
| 7 | Sky | 08 AIR |
| 8 | Dust | 09 DUST |

**How to read the tables.** Rows are hex, 0 to F, as the M8 shows them; the JSON keys them in
decimal (`A`=10 … `F`=15). Velocities and FX values are hex. A phrase is one bar of sixteen rows;
a chain is eight phrases, one song row. "→" means the note carries on into the next bar. Drums,
ticks and bells are counted: "2&" is the "and" of beat 2, "3a" the last sixteenth of beat 3; a
"?" marks a hit with a CHA on it.

**FX lanes.** Commands fill FX1 first, with no empty lane before a used one. REP repeats the last
command **in its own lane** (the manual draws its "^^" marker "next to a FX lane", p. 77), so
wherever a REP runs, its lane holds nothing else: on the pad, `CRD` always sits in FX1 and the
sweep's `CUT`, `REP` in FX2, `RTO` in FX3.

## 2. Instruments used

Values are in `docs/songs/polar-orbit-instruments.md`.

| No. | Name | Type | Track | Character |
|---|---|---|---|---|
| 00 | WALL KICK | Wavsynth sine | 1 | a soft round thump, a slow pitch drop, no click; dies by itself |
| 01 | DUST RIM | Macrosynth FILTERED NOISE | 1 | a short, dry, dusty rim; dies by itself |
| 0A | HISS | Macrosynth FILTERED NOISE | 1 (rows 00–03, 09–0B) | the radio's hiss, barely there; holds until an OFF |
| 02 | TELEMETRY | Macrosynth DIGITAL MOD | 2 | a 64 ms chirp of data; a different byte each hit |
| 03 | GEIGER | Macrosynth CLOCKED NOISE | 2 | a 32 ms grainy click |
| 04 | GROUND | FM synth | 3 | a near-sine bass with its own quiet octave; holds until an OFF or the next note |
| 05 | SKY PAD | Hypersynth SINE ORGAN | 4 | the five-note stack; slow in (2.9 s), slow out (3.7 s) |
| 06 | SIGNAL | FM synth | 5 | a glass bell, a bar-long fade cut by the next bell; table 06 picks every pitch |
| 07 | WHISTLE | Wavsynth triangle | 6 | the wonky whistle; vibrato two beats into a note |
| 08 | AIR | Macrosynth GRANULAR CLOUD | 7 | a cloud of sine grains; about 6 s release |
| 09 | DUST | Macrosynth PARTICLE NOISE | 8 | sparse pops |

## 3. Harmony

### The stack

Five notes over a held `F-3`: **F3 C4 G4 A4 E5**, bank `00` (`00 07 0E 10 17`), and the Lydian bank
`01` (`00 06 0E 10 15`), **F3 B3 G4 A4 D5**. Only two voices move between them: C4 to B3, E5 to D5.

### A rows (00–05, 07, 09, 0A): the sky breathes, the ground holds

| Bars | Chord | Bass | Pad | How | Step |
|---|---|---|---|---|---|
| 1–2 | Fmaj9 | F1 | bank 00: F3 C4 G4 A4 E5 | the strike on row 0 (with `CRD 00`) | 2 |
| 3–4 | G/F (F Lydian) | F1, restruck softly | bank 01: F3 B3 G4 A4 D5 | `CRD 01` on a row with no note | 2 |
| 5–6 | Fmaj9 | F1, restruck | bank 00 | `CRD 00` | 2 |
| 7–8 | G/F | F1, restruck softly | bank 01 | `CRD 01` | 2 |

### B rows (06, 08): the sky holds, the ground moves

| Bars | Bass | Chord heard | Roman | Step |
|---|---|---|---|---|
| 1–2 | D2 | Dm11 | vi | 3 |
| 3–4 | B♭1 | B♭maj13♯11 (E is the ♯11) | IV | 3 |
| 5–6 | F1 | Fmaj9, with the sky's D: F6/9 | I | 3 |
| 7–8 | C2 | C6 add 4 (no B: no leading tone) | V, softened | 3 |

The pad stays on bank 00 the whole row. The B natural of the A rows is gone simply because the pad
never changes to bank 01: Lydian to major by doing less.

### The other parts against it

- **Bells:** D E F G A only, from the table. Every one is a chord tone or a ninth, eleventh or
  thirteenth of every chord: over Fmaj9 the D is the thirteenth, over G/F the E is the sixth of G
  (the major seventh of the F bass). Nothing outside F Lydian or F major.
- **Ticks:** F, G and A, common to every chord.
- **Sky:** F4 over the A rows (the root), D4 under all four B chords (root, third, sixth, ninth).
- **Lead:** the plan's notes, every one a chord tone or ninth of its bar; the one exception (C6 at
  the end of row 07) is listed in section 9.

## 4. The parts, and how they move

### The signal (bells, track 5)

The phrase says **when** a bell rings (eighth-note slots, rows 0, 2, 4 … E) and how loud; table 06
says **which note**, one table row per bell that rings: A5 E6 D6 A5 G5 D6 F6, round and round
(section 8). A bell that CHA skips doesn't trigger, so it doesn't move the table: the tune never
changes order, only its rhythm does. Seven notes against a rhythm built in eights and sixteens land
differently on the bar every time round.

- **Rows 01–02, sparse:** two or three slots a bar, about half of them on chance.
- **Row 03, fuller:** four a bar, two on chance.
- **Rows 04–08, full:** five or six of the eight slots, one or two on chance. **Never all eight**:
  each bell cuts the last one's tail, and the gaps are where the tail and the dotted-eighth echoes
  ring.
- **Row 09, thinning:** full, fuller, then sparse.
- **Row 0A:** three or four last bells in bars 1–5; nothing after bar 5, so the last one has
  died away before row 0B.

**SED, used and left out (step 5 teaches both).**

- **Row 01 (chain 50) has `SED 07`** on row 0 of its first bar and **`THO 00`** on its first
  bell. The signal arrives exactly the same way every time the song is played: same dropouts, and
  the tune starts on A5 even if playback started further down the song.
- **Rows 02 and 03 (chains 51, 52) have no SED**: their dropouts are new every pass.
- **Rows 04–08 (chain 53) have `SED 07`** on the first bell and **no THO**. Each of these five rows
  plays the same rhythm, dropouts and all, but the table carries on from wherever the last row left
  it, so the tune slides through the repeated rhythm: a different alignment every row. This is the
  plan's Music for Airports idea at its plainest.
- **Rows 09 and 0A (chains 54, 55) have no SED**: the signal breaks up differently every time.

### Telemetry (ticks, track 2)

Sixteenth-note slots, never on a fixed pattern. Every TELEMETRY hit carries `COL 00` in FX1 and
`RNL FF` in FX2: COLOR is relative and reset to `80` by each note's instrument number, so each hit
sends a random byte around `80` (voices file). The third lane holds one of: `CHA x F` (the hit's
chance; X covers everything to its left, so a skipped hit skips its byte too), `MTT 02`/`03` (8 to
12 ms late), or `RET 43` (a roll: a retrigger every 3 ticks, each a little quieter, until the next
hit two rows on). GEIGER clicks (instrument 03) are scattered between them. Densities: row 03 about
three hits a bar; rows 04–06 six slots; rows 07–08 ten; row 09 thinning to one or two.

**`SED 2A`** starts chain 22, the one rows 07 and 08 both play: the satellite sends the same packet
twice, overhead. Everywhere else the ticks are never the same twice.

### The pulse (track 1)

Kick (`C-2`, instrument 00) on beat 1 and the "and" of 2. From row 06 a rim (`D-6`, 01) on beat 3
only: half-time. In bars 4, 7 and 8 of chain 12 the rim is `MTT 06` late (six eighth-ticks, about
24 ms), and bar 7 has one ghost rim on the "and" of 4. Row 04 is the kick alone, softer (phrase 10).

### The ground (bass, track 3)

A rows: `F-1` on bar 1, restruck softly on bars 3, 5 and 7, each held two bars. B rows: `D-2`,
`A#1`, `F-1`, `C-2`, two bars each. Row 0A: one last `F-1`, released in bar 6.

### The sky (pad, track 4)

One `F-3` struck at the top of each song row and held; `CRD` on note-less rows changes the bank
(A rows) or doesn't (B rows). **Row 00** opens the filter: `CUT 10` on the strike, then on row 1
`REP 04` and `RTO 70`: one step a row for 96 rows, six bars, from nearly shut to the instrument's own
CUTOFF of `70`; `REP 00` in bar 7 turns the REP off so it can't run on into row 01 (a REP keeps
going across phrases and through new notes until a REP 00 or a new command stops it, manual p. 77;
RTO stops the value but not the REP, changelog). **Row 0A** closes it the same way, `CUT 70`,
`REP FC`, `RTO 10`, then an OFF in bar 7 (with `REP 00`) and a 3.7 s release.

### The theme and the counter-line (lead, track 6)

As the plan writes them. A rows (05, 07, 09): A5 G5 E5, E5 held, D5 then a slide up a sixth to
the long **B5** (`PSL 0C`), A5, the sigh again, C5, D5 G5, and A5 (`PSL 06`). Row 07 adds the turn
(B5 A5 before the long B5, scooped up with `PSL 03`) and ends climbing A5 to **C6**. Row 09 plays
bars 1–4 and stops on the long B5, which fades over bars 4–5 (`VOL 00`, then `REP F8`) and is
released in bar 6. B rows: one long note a bar, F5 (from beat 3, under the theme's held last
note) E5 D5 E5 C5 D5 G5 (held two bars), with slow
slides (`PSL 06`) into the E5 over B♭ and the G5; row 08 the same an octave up by chain TSP.

The vibrato needs no commands: the voices file's envelope fades it in over two beats, so the
quarter notes (G5, E5 in bar 1) are plain and every long note blooms.

### Air and dust (tracks 7 and 8)

Sky: `F-4` in A rows, `D-4` in B rows, struck at the top of each row; OFF at the start of row 0B.
Dust: `C-8` at the top of every row; OFF in bar 4 of row 0B.

### The end (row 0B)

Every track's last chain ends in phrase `FC`: `HOP FF` on its row F stops the track, so the song
stops after row 0B instead of looping back to row 00.

## 5. Song rows

### Working rows, steps 2 to 8

While the parts are built, two song rows hold the loops: row 00 the A section, row 01 the B
section. The song plays 00, 01, 00, 01… (an empty row 02 sends every track back to the top of its
list). Step numbers are when a cell arrives; "until" when it leaves.

| Row | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 |
|---|---|---|---|---|---|---|---|---|
| 00 (A) | 13 (4, until 6), then 12 (7) | 21 (6) | 30 (3) | 40 (2, until 2), then 41 (3) | 53 (5) | 60 (8) | 70 (4) | 80 (4) |
| 01 (B) | 13 (4, until 6), then 12 (7) | 22 (6) | 31 (3) | 42 (3) | 52 (5) | 61 (8) | 71 (4) | 80 (4) |

What each step does on the device:

1. **Plan and setup.** A new project at 78 BPM; the eight tracks and what goes on each; the free
   slots (instruments 00–0A, table 06, EQ 05–06). No phrases yet.
2. **The pad.** Instrument 05 and its two banks; phrases 40–44; chain 41 (the two banks, two bars
   each), then chain 40, the opening sweep, in row 00. Listen: the filter opening over six bars,
   then the strike on the next pass starting it shut again.
3. **The bass.** Phrases 30–36; chain 30 under row 00, chain 31 and the frozen pad (42) in row 01.
   Listen to the same five notes turn into Dm11, B♭maj13♯11, Fmaj9 and C6.
4. **Air and dust.** Sky 70/71, dust 80, and the hiss (chain 13) on track 1, which is empty until
   step 7. Hear how much the room changes with three quiet held notes.
5. **The bells.** Instrument 06, table 06, phrases 53–58. Row 00 plays chain 53 (seeded: the same
   every pass), row 01 chain 52 (not seeded: never the same). Count the tune: seven notes.
6. **The ticks.** Phrases 22–28; chain 21 in row 00, chain 22 (seeded) in row 01.
7. **The pulse.** Kick and rim, phrases 11–14, chain 12 in both rows; it replaces the hiss on
   track 1.
8. **The theme.** Phrases 60–66 and 90–96: chain 60 over the A loop, chain 61 over the B loop.

### The finished song, step 9

| Row | Section | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | What happens |
|---|---|---|---|---|---|---|---|---|---|---|
| 00 | Horizon | 13 | | | 40 | | | 70 | 80 | hiss, sky and dust; the pad fades in under a shut filter that opens over six bars |
| 01 | Signal found | 13 | | | 41 | 50 | | 70 | 80 | the first bells, sparse, seeded, the tune from its start |
| 02 | The ground | 13 | | 30 | 41 | 51 | | 70 | 80 | the F pedal |
| 03 | Data | 14 | 20 | 30 | 41 | 52 | | 70 | 80 | sparse ticks; bells fuller; the hiss fades out from bar 5 |
| 04 | Pulse | 10 | 21 | 30 | 41 | 53 | | 70 | 80 | the kick alone, soft; ticks on; bells full and seeded |
| 05 | The theme | 11 | 21 | 30 | 41 | 53 | 60 | 70 | 80 | the theme |
| 06 | Overhead: the pass | 12 | 21 | 31 | 42 | 53 | 61 | 71 | 80 | the rim on 3; the B line under the frozen stack; counter-line; sky on D |
| 07 | Zenith | 12 | 22 | 30 | 41 | 53 | 62 | 70 | 80 | full ticks, seeded; the theme varied |
| 08 | The pass again | 12 | 22 | 31 | 42 | 53 | 63 | 71 | 80 | the counter-line an octave up; the same ticks as row 07 |
| 09 | Losing signal | 15 | 23 | 30 | 41 | 54 | 64 | 70 | 80 | the drums gone, the hiss back; ticks and bells thin; the theme's first half, its B fading |
| 0A | Setting | 13 | | 32 | 43 | 55 | | 70 | 80 | the last bells; the last F (off in bar 6); the pad's filter closing, off in bar 7 |
| 0B | Hiss | 16 | FD | FD | FD | FD | FD | FD | 81 | the sky released at once, the dust in bar 4, the hiss fading out last; HOP FF stops every track at the end |

An empty cell is the silence chain FE (an OFF, then nothing), as in Low Tide: the finished song
fills every empty cell with it, because an empty cell on the M8 sends the track back to the top of
its list (manual p. 17). Row 0B is the exception: its cells hold chain FD (the silence chain
with `HOP FF` in its last bar), 16 and 81, all ending in phrase FC, so every track stops there.
The sky's FD starts with an OFF on row 0, which starts its 6-second release.

**Additive, then subtractive.** In: pad, sky, dust and hiss (00), bells (01), bass (02), ticks (03;
the hiss leaves), kick (04), lead (05), rim (06). Out: the drums (09, the hiss returns), the ticks
and the lead (09, gone by 0A), the bells, bass and pad (0A), sky and dust (0B), the hiss last.

### Step 10: Live mode and the mix

The song is finished; step 10 performs it and sets the space (voices file, section 3).

**Live mode** (manual p. 17): SHIFT+LEFT in the song view enters it; PLAY on a cell cues that
track's chain, which starts when the chain playing now finishes (LIVE QUANTIZE, in the project
view, changes that); SHIFT+PLAY stops a track. Every chain in this song starts with its own note,
so any cell can be cued. **The pass, performed:** with the cursor on row 00, cue tracks 4, 7 and 8,
then track 1 (the hiss); at each later row, cue the one new track where the table above brings it
in (5 at row 01, 3 at row 02, 2 at row 03, 1 at row 04, 6 at row 05), then stop them in roughly the
reverse order. LEFT+PLAY cues a whole song row at once, for the jump to the B rows.
**Unverified:** whether a cued track moves on down the song after its chain or loops the chain
(plan's open item). Either works for the pass; if it loops, the performer moves each track on by
hand.

## 6. Chains

| Chain | Track | Phrases in order (one bar each) | TSP | Step | What it is |
|---|---|---|---|---|---|
| 13 | 1 | 15 FE FE FE FE FE FE FE | — | 4 | hiss: struck, held |
| 14 | 1 | 15 FE FE FE 16 FE 17 FE | — | 9 | hiss: struck, fades from bar 5, off in bar 7 |
| 15 | 1 | 18 FE FE 19 FE FE FE FE | — | 9 | hiss: fades in over three bars |
| 16 | 1 | 15 FE FE FE 16 FE 17 FC | — | 9 | hiss: as 14, then HOP FF: the end (row 0B) |
| 10 | 1 | 10 10 10 10 10 10 10 10 | — | 9 | kick, soft |
| 11 | 1 | 11 11 11 11 11 11 11 11 | — | 9 | kick |
| 12 | 1 | 12 12 12 13 12 12 14 13 | — | 7 | kick and rim; the rim late in bars 4, 7 and 8; a ghost in bar 7 |
| 20 | 2 | 20 21 20 21 20 21 20 21 | — | 9 | sparse data |
| 21 | 2 | 22 23 22 24 22 23 22 24 | — | 6 | data on, a roll every fourth bar |
| 22 | 2 | 28 26 25 27 25 26 25 27 | — | 6 | full data, seeded (the same packet each time) |
| 23 | 2 | 22 23 20 21 29 2A 29 2A | — | 9 | thinning: on, sparse, then almost nothing |
| 30 | 3 | 30 FE 31 FE 32 FE 31 FE | — | 3 | F pedal, restruck every two bars |
| 31 | 3 | 33 FE 34 FE 35 FE 36 FE | — | 3 | the B line: D, B♭, F, C |
| 32 | 3 | 37 FE FE FE FE FD FE FE | — | 9 | the last F, off in bar 6 |
| 40 | 4 | 43 FE 41 FE 42 FE 44 FE | — | 2 | the opening: filter shut, opening over six bars; the banks alternate |
| 41 | 4 | 40 FE 41 FE 42 FE 41 FE | — | 2 | the A pad: Fmaj9 and G/F, two bars each |
| 42 | 4 | 40 FE FE FE FE FE FE FE | — | 3 | the B pad: Fmaj9, frozen |
| 43 | 4 | 45 FE 41 FE 42 FE 46 FE | — | 9 | the closing: filter shutting over six bars; off in bar 7 |
| 50 | 5 | 52 51 50 51 50 51 50 51 | — | 9 | sparse bells; SED and THO: the signal arrives the same way every time |
| 51 | 5 | 50 51 50 51 50 51 50 51 | — | 9 | sparse bells, not seeded |
| 52 | 5 | 53 54 53 54 53 54 53 54 | — | 5 | fuller bells, not seeded |
| 53 | 5 | 58 56 57 56 55 56 57 56 | — | 5 | full bells, seeded: the same rhythm every row, the tune sliding through it |
| 54 | 5 | 55 56 53 54 50 59 51 59 | — | 9 | thinning bells |
| 55 | 5 | 5A 5B 5A FE 5A FE FE FE | — | 9 | the last few bells |
| 60 | 6 | 60 FE 62 63 60 64 65 66 | — | 8 | the theme |
| 61 | 6 | 90 91 92 93 94 95 96 FE | — | 8 | the counter-line |
| 62 | 6 | 60 FE 67 63 60 64 65 68 | — | 9 | the theme varied: the turn, the climb to C6 |
| 63 | 6 | 90 91 92 93 94 95 96 FE | 0C | 9 | the counter-line an octave up (TSP 0C) |
| 64 | 6 | 60 FE 62 69 FE 6A FE FE | — | 9 | the theme's first half; the long B fades |
| 70 | 7 | 70 FE FE FE FE FE FE FE | — | 4 | sky on F |
| 71 | 7 | 71 FE FE FE FE FE FE FE | — | 4 | sky on D |
| 80 | 8 | 80 FE FE FE FE FE FE FE | — | 4 | dust |
| 81 | 8 | 80 FE FE FD FE FE FE FC | — | 9 | dust, off in bar 4; HOP FF at the end |
| FE | any | FD FE FE FE FE FE FE FE | — | 9 | silence: an OFF, then nothing (the finished song's empty cells) |
| FD | any | FD FE FE FE FE FE FE FC | — | 9 | the end: an OFF, then nothing, then HOP FF (row 0B's silent tracks) |

## 7. Phrases

### Track 1: kick and rim (instruments 00, 01), and the hiss (0A) where they rest

#### Phrase 10 · track 1 · kick, soft (row 04) · step 9

Beat 1 and the “and” of 2, softer than phrase 11: the pulse arriving.

Staff: | kick 1, 2& |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-2 | 58 | 00 |  |  |  | 9 |  |
| 6 | C-2 | 48 | 00 |  |  |  | 9 |  |

#### Phrase 11 · track 1 · kick · step 7

Beat 1 and the “and” of 2. No click and no snare yet.

Staff: | kick 1, 2& |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-2 | 68 | 00 |  |  |  | 7 |  |
| 6 | C-2 | 58 | 00 |  |  |  | 7 |  |

#### Phrase 12 · track 1 · kick and rim · step 7

The rim on beat 3 only. Track 1 plays one instrument at a time: the rim cuts the kick's tail two rows after it, when it has already died away.

Staff: | kick 1, 2& · rim 3 |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-2 | 68 | 00 |  |  |  | 7 |  |
| 6 | C-2 | 58 | 00 |  |  |  | 7 |  |
| 8 | D-6 | 50 | 01 |  |  |  | 7 | beat 3 only: half-time |

#### Phrase 13 · track 1 · kick and a late rim · step 7

Staff: | kick 1, 2& · rim 3 |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-2 | 68 | 00 |  |  |  | 7 |  |
| 6 | C-2 | 58 | 00 |  |  |  | 7 |  |
| 8 | D-6 | 4C | 01 | MTT 06 |  |  | 7 | six eighth-ticks late, about 24 ms: a hair behind the beat |

#### Phrase 14 · track 1 · kick, late rim and a ghost · step 7

Staff: | kick 1, 2& · rim 3, 4& |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-2 | 68 | 00 |  |  |  | 7 |  |
| 6 | C-2 | 58 | 00 |  |  |  | 7 |  |
| 8 | D-6 | 4C | 01 | MTT 06 |  |  | 7 |  |
| E | D-6 | 20 | 01 |  |  |  | 7 | a ghost on the “and” of 4, barely there |

#### Phrase 15 · track 1 · hiss (instrument 0A) · step 4

Instrument 0A on track 1, which is free here: the drums only play in rows 04 to 08.

Staff: | C7 hiss, held (noise: no pitch) |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-7 | 60 | 0A |  |  |  | 4 | the set's hiss; held, slow in (2.9 s) |

#### Phrase 16 · track 1 · hiss fading out, bar 5 · step 9

Staff: | C7 hiss (tied), fading |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 |  |  |  | VOL 00 |  |  | 9 | no change: gives the REP a command to repeat |
| 1 |  |  |  | REP F8 |  |  | 9 | volume down a little every row |

#### Phrase 17 · track 1 · hiss off, bar 7 · step 9

Staff: | hiss (tied) half, released |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 8 | OFF |  |  | REP 00 |  |  | 9 | stops the REP; the release (3.7 s) finishes the fade |

#### Phrase 18 · track 1 · hiss fading in (row 09) · step 9

Staff: | C7 hiss, held (noise: no pitch) |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-7 | 60 | 0A | VOL A0 |  |  | 9 | starts 60 below its level |
| 1 |  |  |  | REP 08 |  |  | 9 | volume up a little every row |

#### Phrase 19 · track 1 · hiss, fade-in done (row 09 bar 4) · step 9

Staff: | C7 hiss (tied) |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 |  |  |  | REP 00 |  |  | 9 | back at full level: stop |

### Track 2: the ticks (instruments 02 TELEMETRY and 03 GEIGER)

#### Phrase 20 · track 2 · sparse a (row 03) · step 9

Three hits, two of them on a coin toss. The data has only just started.

Staff: | data 1&?, 2a · click 3a? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 2 | G-7 | 28 | 02 | COL 00 | RNL FF | CHA 8F | 9 |  |
| 7 | F-7 | 20 | 02 | COL 00 | RNL FF | MTT 03 | 9 |  |
| B | C-7 | 24 | 03 | CHA 6F |  |  | 9 |  |

#### Phrase 21 · track 2 · sparse b (row 03) · step 9

Staff: | data 2e?, 3& · click 4&? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 5 | A-7 | 24 | 02 | COL 00 | RNL FF | CHA 8F | 9 |  |
| A | F-7 | 2C | 02 | COL 00 | RNL FF |  | 9 |  |
| E | G-6 | 20 | 03 | CHA 6F |  |  | 9 |  |

#### Phrase 22 · track 2 · on a · step 6

Six slots, four on chance; one nudged late (MTT 02, 8 ms). Every telemetry hit carries COL 00 and RNL FF: a different byte each time.

Staff: | data 1e?, 1a, 3e?, 3a, 4&? · click 2&? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 1 | F-7 | 24 | 02 | COL 00 | RNL FF | CHA AF | 6 |  |
| 3 | G-7 | 30 | 02 | COL 00 | RNL FF | MTT 02 | 6 |  |
| 6 | C-7 | 20 | 03 | CHA 8F |  |  | 6 |  |
| 9 | A-7 | 2C | 02 | COL 00 | RNL FF | CHA 8F | 6 |  |
| B | F-7 | 34 | 02 | COL 00 | RNL FF |  | 6 |  |
| E | G-7 | 24 | 02 | COL 00 | RNL FF | CHA 6F | 6 |  |

#### Phrase 23 · track 2 · on b · step 6

Staff: | data 1&, 2e?, 3&, 4e? · click 2a?, 4a? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 2 | G-7 | 2C | 02 | COL 00 | RNL FF |  | 6 |  |
| 5 | F-7 | 24 | 02 | COL 00 | RNL FF | CHA 8F | 6 |  |
| 7 | G-6 | 20 | 03 | CHA AF |  |  | 6 |  |
| A | A-7 | 30 | 02 | COL 00 | RNL FF | MTT 03 | 6 |  |
| D | F-7 | 28 | 02 | COL 00 | RNL FF | CHA 8F | 6 |  |
| F | C-7 | 1C | 03 | CHA 6F |  |  | 6 |  |

#### Phrase 24 · track 2 · on, with a roll · step 6

Staff: | data 1e?, 2, 4, 4&? · click 3e? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 1 | F-7 | 24 | 02 | COL 00 | RNL FF | CHA AF | 6 |  |
| 4 | G-7 | 30 | 02 | COL 00 | RNL FF | MTT 02 | 6 |  |
| 9 | C-7 | 20 | 03 | CHA 8F |  |  | 6 |  |
| C | A-7 | 34 | 02 | COL 00 | RNL FF | RET 43 | 6 | a roll: every 3 ticks, each a little quieter, until row E |
| E | F-7 | 20 | 02 | COL 00 | RNL FF | CHA 6F | 6 |  |

#### Phrase 25 · track 2 · full a · step 6

Ten slots, five on chance.

Staff: | data 1e?, 1&, 2, 2a?, 3e, 3a?, 4&, 4a? · click 2&, 4? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 1 | F-7 | 30 | 02 | COL 00 | RNL FF | CHA BF | 6 |  |
| 2 | G-7 | 28 | 02 | COL 00 | RNL FF |  | 6 |  |
| 4 | A-7 | 34 | 02 | COL 00 | RNL FF | MTT 03 | 6 |  |
| 6 | C-7 | 24 | 03 |  |  |  | 6 |  |
| 7 | F-7 | 2C | 02 | COL 00 | RNL FF | CHA 8F | 6 |  |
| 9 | G-7 | 38 | 02 | COL 00 | RNL FF |  | 6 |  |
| B | A-7 | 2C | 02 | COL 00 | RNL FF | CHA AF | 6 |  |
| C | G-6 | 20 | 03 | CHA 8F |  |  | 6 |  |
| E | F-7 | 34 | 02 | COL 00 | RNL FF | MTT 02 | 6 |  |
| F | G-7 | 24 | 02 | COL 00 | RNL FF | CHA 6F | 6 |  |

#### Phrase 26 · track 2 · full b · step 6

Staff: | data 1&, 1a?, 2e, 3, 3&?, 4e, 4a? · click 2a?, 4&? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 2 | A-7 | 30 | 02 | COL 00 | RNL FF |  | 6 |  |
| 3 | F-7 | 24 | 02 | COL 00 | RNL FF | CHA 8F | 6 |  |
| 5 | G-7 | 34 | 02 | COL 00 | RNL FF | MTT 03 | 6 |  |
| 7 | C-7 | 28 | 03 | CHA AF |  |  | 6 |  |
| 8 | F-7 | 2C | 02 | COL 00 | RNL FF |  | 6 |  |
| A | A-7 | 38 | 02 | COL 00 | RNL FF | CHA BF | 6 |  |
| D | G-7 | 30 | 02 | COL 00 | RNL FF |  | 6 |  |
| E | G-6 | 24 | 03 | CHA 8F |  |  | 6 |  |
| F | F-7 | 28 | 02 | COL 00 | RNL FF | CHA 6F | 6 |  |

#### Phrase 27 · track 2 · full, with a roll · step 6

Staff: | data 1e?, 1&, 2, 3e, 4, 4& · click 2& |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 1 | F-7 | 30 | 02 | COL 00 | RNL FF | CHA BF | 6 |  |
| 2 | G-7 | 28 | 02 | COL 00 | RNL FF |  | 6 |  |
| 4 | A-7 | 34 | 02 | COL 00 | RNL FF | MTT 03 | 6 |  |
| 6 | C-7 | 24 | 03 |  |  |  | 6 |  |
| 9 | G-7 | 38 | 02 | COL 00 | RNL FF |  | 6 |  |
| C | A-7 | 38 | 02 | COL 00 | RNL FF | RET 43 | 6 | the roll |
| E | F-7 | 24 | 02 | COL 00 | RNL FF |  | 6 |  |

#### Phrase 28 · track 2 · full a, seeded · step 6

Phrase 25 with SED 2A on row 0 (no note): rows 07 and 08 both start with it, so the satellite sends the same packet twice.

Staff: | data 1e?, 1&, 2, 2a?, 3e, 3a?, 4&, 4a? · click 2&, 4? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 |  |  |  | SED 2A |  |  | 6 | the same random results from here, every pass |
| 1 | F-7 | 30 | 02 | COL 00 | RNL FF | CHA BF | 6 |  |
| 2 | G-7 | 28 | 02 | COL 00 | RNL FF |  | 6 |  |
| 4 | A-7 | 34 | 02 | COL 00 | RNL FF | MTT 03 | 6 |  |
| 6 | C-7 | 24 | 03 |  |  |  | 6 |  |
| 7 | F-7 | 2C | 02 | COL 00 | RNL FF | CHA 8F | 6 |  |
| 9 | G-7 | 38 | 02 | COL 00 | RNL FF |  | 6 |  |
| B | A-7 | 2C | 02 | COL 00 | RNL FF | CHA AF | 6 |  |
| C | G-6 | 20 | 03 | CHA 8F |  |  | 6 |  |
| E | F-7 | 34 | 02 | COL 00 | RNL FF | MTT 02 | 6 |  |
| F | G-7 | 24 | 02 | COL 00 | RNL FF | CHA 6F | 6 |  |

#### Phrase 29 · track 2 · thinning a (row 09) · step 9

Staff: | data 1a?, 3e? · click 4e? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 3 | G-7 | 24 | 02 | COL 00 | RNL FF | CHA 6F | 9 |  |
| 9 | F-7 | 20 | 02 | COL 00 | RNL FF | CHA 4F | 9 |  |
| D | C-7 | 1C | 03 | CHA 4F |  |  | 9 |  |

#### Phrase 2A · track 2 · thinning b (row 09) · step 9

Staff: | data 2&?, 4? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 6 | A-7 | 1C | 02 | COL 00 | RNL FF | CHA 4F | 9 |  |
| C | F-7 | 18 | 02 | COL 00 | RNL FF | CHA 3F | 9 |  |

### Track 3: the bass (instrument 04)

#### Phrase 30 · track 3 · F pedal (A, bar 1) · step 3

One note held for two bars. Instrument 04 plays its own octave (F2) inside the patch, so nothing doubles it.

Staff: | F1 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | F-1 | 58 | 04 |  |  |  | 3 |  |

#### Phrase 31 · track 3 · F pedal restruck, soft (A, bars 3 and 7) · step 3

Staff: | F1 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | F-1 | 40 | 04 |  |  |  | 3 | softly: since 6.6 the envelope picks up from where it is |

#### Phrase 32 · track 3 · F pedal restruck (A, bar 5) · step 3

Staff: | F1 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | F-1 | 4C | 04 |  |  |  | 3 |  |

#### Phrase 33 · track 3 · D (B, bars 1–2): Dm11 · step 3

Under the frozen stack the same five notes read as Dm11.

Staff: | D2 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | D-2 | 58 | 04 |  |  |  | 3 |  |

#### Phrase 34 · track 3 · B♭ (B, bars 3–4): B♭maj13♯11 · step 3

Staff: | B♭1 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | A#1 | 54 | 04 |  |  |  | 3 |  |

#### Phrase 35 · track 3 · F (B, bars 5–6): Fmaj9 · step 3

Staff: | F1 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | F-1 | 54 | 04 |  |  |  | 3 |  |

#### Phrase 36 · track 3 · C (B, bars 7–8): C6 add 4 · step 3

Staff: | C2 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-2 | 54 | 04 |  |  |  | 3 |  |

#### Phrase 37 · track 3 · the last F (row 0A) · step 9

Staff: | F1 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | F-1 | 50 | 04 |  |  |  | 9 | held until the OFF in bar 6 |

### Track 4: the pad (instrument 05)

#### Phrase 40 · track 4 · strike F-3, Fmaj9 · step 2

Struck at the top of every song row: playback can start on any row, and Live mode can cue any chain. Since 6.6 the strike picks up from the current level, so it shouldn't be heard (Unverified).

Staff: | F3, bank 00: F3 C4 G4 A4 E5 (Fmaj9), held |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | F-3 | 70 | 05 | CRD 00 |  |  | 2 | one note for the whole row; CRD 00 makes sure the bank is Fmaj9 |

#### Phrase 41 · track 4 · CRD 01: G/F · step 2

Staff: | bank 01: F3 B3 G4 A4 D5 (G/F), held |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 |  |  |  | CRD 01 |  |  | 2 | no note: C4 sinks to B3, E5 to D5; no re-attack |

#### Phrase 42 · track 4 · CRD 00: Fmaj9 · step 2

Staff: | F3, bank 00: F3 C4 G4 A4 E5 (Fmaj9), held |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 |  |  |  | CRD 00 |  |  | 2 | back up: B3 to C4, D5 to E5 |

#### Phrase 43 · track 4 · strike, filter shut, opening (row 00 bar 1) · step 2

The opening. From row 1 the cutoff climbs one step a row: 96 rows, six bars, from 10 to 70.

Staff: | F3, bank 00, filter closed and opening over six bars |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | F-3 | 70 | 05 | CRD 00 | CUT 10 |  | 2 | the cutoff nearly shut |
| 1 |  |  |  | CRD 00 | REP 04 | RTO 70 | 2 | REP 04: most likely 1 a row (REP counts quarters since 3.0); RTO stops it at 70, the instrument's own CUTOFF |

#### Phrase 44 · track 4 · CRD 01, sweep off (row 00 bar 7) · step 2

Staff: | bank 01: F3 B3 G4 A4 D5 (G/F), held |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 |  |  |  | CRD 01 | REP 00 |  | 2 | the filter has reached 70; REP 00 ends the REP so it can't leak into row 01 |

#### Phrase 45 · track 4 · strike, filter closing (row 0A bar 1) · step 9

Staff: | F3, bank 00, filter closing over six bars |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | F-3 | 70 | 05 | CRD 00 | CUT 70 |  | 9 | from where it lives |
| 1 |  |  |  | CRD 00 | REP FC | RTO 10 | 9 | down 1 a row, stopping at 10 |

#### Phrase 46 · track 4 · OFF, sweep off (row 0A bar 7) · step 9

Staff: | (Fmaj9, tied) released: rest whole |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | OFF |  |  | CRD 00 | REP 00 |  | 9 | stays on Fmaj9; the release takes 3.7 s |

### Track 5: the bells (instrument 06; table 06 picks the pitch)

#### Phrase 50 · track 5 · sparse a · step 9

Staff: | bell 2, 3&? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 4 | G-5 | 48 | 06 |  |  |  | 9 |  |
| A | G-5 | 38 | 06 | CHA AF |  |  | 9 |  |

#### Phrase 51 · track 5 · sparse b · step 9

Staff: | bell 1?, 3, 4&? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | G-5 | 40 | 06 | CHA 8F |  |  | 9 |  |
| 8 | G-5 | 48 | 06 |  |  |  | 9 |  |
| E | G-5 | 30 | 06 | CHA 6F |  |  | 9 |  |

#### Phrase 52 · track 5 · the signal found (row 01 bar 1) · step 9

SED 07 on row 0 (no note), and THO 00 on the first bell. Phrase 50 otherwise, without its chance hit.

Staff: | bell 2 |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 |  |  |  | SED 07 |  |  | 9 | seed: row 01's dropouts are the same every time |
| 4 | G-5 | 48 | 06 | THO 00 |  |  | 9 | the table back to its row 0: the tune always starts on A5 |

#### Phrase 53 · track 5 · fuller a · step 5

Every bell is G-5 on instrument 06; its table chooses the note. CHA's X is the note's chance out of F.

Staff: | bell 1, 2?, 3, 4? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | G-5 | 4C | 06 |  |  |  | 5 |  |
| 4 | G-5 | 40 | 06 | CHA BF |  |  | 5 |  |
| 8 | G-5 | 48 | 06 |  |  |  | 5 |  |
| C | G-5 | 38 | 06 | CHA 8F |  |  | 5 |  |

#### Phrase 54 · track 5 · fuller b · step 5

Staff: | bell 1&, 2&?, 3&, 4&? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 2 | G-5 | 44 | 06 |  |  |  | 5 |  |
| 6 | G-5 | 3C | 06 | CHA AF |  |  | 5 |  |
| A | G-5 | 48 | 06 |  |  |  | 5 |  |
| E | G-5 | 34 | 06 | CHA 8F |  |  | 5 |  |

#### Phrase 55 · track 5 · full a · step 5

Six of the eight eighth-note slots, two of them on chance. Never all eight: each bell cuts the last one's tail, and the gaps are where the tail and the echoes live.

Staff: | bell 1, 1&?, 2, 3, 3&?, 4 |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | G-5 | 50 | 06 |  |  |  | 5 |  |
| 2 | G-5 | 3C | 06 | CHA BF |  |  | 5 |  |
| 4 | G-5 | 48 | 06 |  |  |  | 5 |  |
| 8 | G-5 | 50 | 06 |  |  |  | 5 |  |
| A | G-5 | 3C | 06 | CHA AF |  |  | 5 |  |
| C | G-5 | 44 | 06 |  |  |  | 5 |  |

#### Phrase 56 · track 5 · full b · step 5

Staff: | bell 1, 2, 2&?, 3, 4, 4&? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | G-5 | 4C | 06 |  |  |  | 5 |  |
| 4 | G-5 | 44 | 06 |  |  |  | 5 |  |
| 6 | G-5 | 38 | 06 | CHA BF |  |  | 5 |  |
| 8 | G-5 | 4C | 06 |  |  |  | 5 |  |
| C | G-5 | 48 | 06 |  |  |  | 5 |  |
| E | G-5 | 34 | 06 | CHA 8F |  |  | 5 |  |

#### Phrase 57 · track 5 · full c · step 5

Staff: | bell 1&, 2, 2&?, 3&, 4, 4&? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 2 | G-5 | 44 | 06 |  |  |  | 5 |  |
| 4 | G-5 | 4C | 06 |  |  |  | 5 |  |
| 6 | G-5 | 38 | 06 | CHA AF |  |  | 5 |  |
| A | G-5 | 48 | 06 |  |  |  | 5 |  |
| C | G-5 | 40 | 06 |  |  |  | 5 |  |
| E | G-5 | 38 | 06 | CHA BF |  |  | 5 |  |

#### Phrase 58 · track 5 · full a, seeded · step 5

Phrase 55 with SED 07 on its first bell.

Staff: | bell 1, 1&?, 2, 3, 3&?, 4 |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | G-5 | 50 | 06 | SED 07 |  |  | 5 | seed: the same dropouts every time this chain plays |
| 2 | G-5 | 3C | 06 | CHA BF |  |  | 5 |  |
| 4 | G-5 | 48 | 06 |  |  |  | 5 |  |
| 8 | G-5 | 50 | 06 |  |  |  | 5 |  |
| A | G-5 | 3C | 06 | CHA AF |  |  | 5 |  |
| C | G-5 | 44 | 06 |  |  |  | 5 |  |

#### Phrase 59 · track 5 · thinning · step 9

Staff: | bell 1&, 3?, 4? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 2 | G-5 | 40 | 06 |  |  |  | 9 |  |
| 8 | G-5 | 3C | 06 | CHA 8F |  |  | 9 |  |
| C | G-5 | 34 | 06 | CHA 6F |  |  | 9 |  |

#### Phrase 5A · track 5 · the last bells a · step 9

Staff: | bell 2 |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 4 | G-5 | 38 | 06 |  |  |  | 9 |  |

#### Phrase 5B · track 5 · the last bells b · step 9

Staff: | bell 3? |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 8 | G-5 | 30 | 06 | CHA 8F |  |  | 9 |  |

### Track 6: the lead, the A theme (instrument 07)

#### Phrase 60 · track 6 · theme bar 1 (and 5): Fmaj9 · step 8

The falling sigh, A G E. Bar 2 of the theme is FE in the chain: E5 simply holds, and its vibrato arrives.

Staff: | A5 half  G5 quarter  E5 quarter → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | A-5 | 58 | 07 |  |  |  | 8 |  |
| 8 | G-5 | 50 | 07 |  |  |  | 8 |  |
| C | E-5 | 50 | 07 |  |  |  | 8 | tied into the next bar (FE in the chain) |

#### Phrase 62 · track 6 · theme bar 3: G/F · step 8

Staff: | D5 half  B5 half → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | D-5 | 54 | 07 |  |  |  | 8 |  |
| 8 | B-5 | 5C | 07 | PSL 0C |  |  | 8 | slides up a sixth over an eighth note: the Lydian B, the one note only the A section has |

#### Phrase 63 · track 6 · theme bar 4: G/F · step 8

Staff: | B5 (tied) half  A5 half → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 8 | A-5 | 50 | 07 |  |  |  | 8 |  |

#### Phrase 64 · track 6 · theme bar 6: Fmaj9 · step 8

Staff: | C5 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-5 | 50 | 07 |  |  |  | 8 | the low point |

#### Phrase 65 · track 6 · theme bar 7: G/F · step 8

Staff: | D5 half  G5 half → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | D-5 | 54 | 07 |  |  |  | 8 |  |
| 8 | G-5 | 54 | 07 |  |  |  | 8 |  |

#### Phrase 66 · track 6 · theme bar 8: G/F · step 8

Staff: | A5 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | A-5 | 58 | 07 | PSL 06 |  |  | 8 | slides up a step; held over the bar line into the next row |

#### Phrase 67 · track 6 · theme bar 3 varied (row 07): the turn · step 9

Staff: | D5 dotted quarter  B5 16th  A5 16th  B5 half → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | D-5 | 54 | 07 |  |  |  | 9 |  |
| 6 | B-5 | 50 | 07 | PSL 03 |  |  | 9 | a quick scoop up to B |
| 7 | A-5 | 48 | 07 |  |  |  | 9 |  |
| 8 | B-5 | 5C | 07 |  |  |  | 9 | the long B, on time |

#### Phrase 68 · track 6 · theme bar 8 varied (row 07): the climb to C6 · step 9

Staff: | A5 half  C6 half → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | A-5 | 58 | 07 | PSL 06 |  |  | 9 |  |
| 8 | C-6 | 54 | 07 | PSL 06 |  |  | 9 | up a third; held into row 08, where the counter-line starts on F6 |

#### Phrase 69 · track 6 · the long B fading (row 09 bar 4) · step 9

Staff: | B5 (tied) whole, fading |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 |  |  |  | VOL 00 |  |  | 9 | no change: the command the REP repeats |
| 1 |  |  |  | REP F8 |  |  | 9 | volume down a little every row |

#### Phrase 6A · track 6 · OFF (row 09 bar 6) · step 9

Staff: | rest whole (the OFF ends the fade) |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | OFF |  |  | REP 00 |  |  | 9 | the release (0.6 s) and the delay take what's left |

### Track 7: the sky (instrument 08)

#### Phrase 70 · track 7 · sky on F (A) · step 4

Staff: | F4 grains, held |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | F-4 | 60 | 08 |  |  |  | 4 | the pad's root, an octave up |

#### Phrase 71 · track 7 · sky on D (B) · step 4

Staff: | D4 grains, held |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | D-4 | 60 | 08 |  |  |  | 4 | the B section's first bass note; it holds under all four |

### Track 8: the dust (instrument 09)

#### Phrase 80 · track 8 · dust · step 4

Staff: | C8 crackle, held (no pitch) |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-8 | 60 | 09 |  |  |  | 4 | sparse pops; held |

### Track 6: the lead, the B counter-line (instrument 07)

#### Phrase 90 · track 6 · counter-line, bar 1, over D: the third of Dm11, from beat 3 · step 8

One long note a bar, following the bass from above. The first one waits until beat 3, so the theme's last note (A5, the fifth of Dm11) rings over the bar line for two beats. Row 08 plays these same phrases an octave up: chain 63 has 0C in every TSP cell.

Staff: | (the theme's last note, tied) half  F5 half → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 8 | F-5 | 54 | 07 |  |  |  | 8 | enters on beat 3: until then the theme's last note holds over the bar line |

#### Phrase 91 · track 6 · counter-line, bar 2, over D: the ninth · step 8

Staff: | E5 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | E-5 | 50 | 07 |  |  |  | 8 |  |

#### Phrase 92 · track 6 · counter-line, bar 3, over B♭: the third · step 8

Staff: | D5 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | D-5 | 50 | 07 |  |  |  | 8 |  |

#### Phrase 93 · track 6 · counter-line, bar 4, over B♭: the ♯11, the sweetest note in B · step 8

Staff: | E5 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | E-5 | 54 | 07 | PSL 06 |  |  | 8 | a slow slide up from the note before |

#### Phrase 94 · track 6 · counter-line, bar 5, over F: the fifth · step 8

Staff: | C5 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | C-5 | 4C | 07 |  |  |  | 8 |  |

#### Phrase 95 · track 6 · counter-line, bar 6, over F: the sixth (the sky's D) · step 8

Staff: | D5 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | D-5 | 50 | 07 |  |  |  | 8 |  |

#### Phrase 96 · track 6 · counter-line, bars 7–8, over C: held two bars, a step under the A theme's A5 · step 8

Staff: | G5 whole → |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | G-5 | 54 | 07 | PSL 06 |  |  | 8 | a slow slide up from the note before |

### F

#### Phrase FC · track any · the end: HOP FF · step 9

Shared: the last phrase of every track in row 0B. Row F's HOP FF stops the track instead of letting it loop back to row 00.

Staff: | no new note; the track stops after row F |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| F |  |  |  | HOP FF |  |  | 9 | HOP FF stops this track (manual p. 77) |

### Shared phrases (any track)

#### Phrase FD · track any · OFF · step 9

Shared: an OFF on row 0 starts the release of whatever the track holds.

Staff: | rest whole (the OFF on row 0 releases the note) |

| Row | N | V | I | FX1 | FX2 | FX3 | Step | Note |
|-----|---|---|---|-----|-----|-----|------|------|
| 0 | OFF |  |  |  |  |  | 9 |  |

#### Phrase FE · track any · empty · step 2

Shared: empty. Whatever is sounding carries on.

Staff: | no new note (whatever is sounding carries on) |

(empty phrase)


## 8. Table 06 (the bells' own) · step 5

TBL. TIC `00` on instrument 06: one table row per bell that rings. The phrase always plays `G-5`;
N transposes it.

| Row | N | V | FX1 | Sounds | What it does |
|---|---|---|---|---|---|
| 0 | 02 | 7F | | A5 | |
| 1 | 09 | 7F | | E6 | |
| 2 | 07 | 7F | | D6 | |
| 3 | 02 | 7F | | A5 | |
| 4 | 00 | 7F | | G5 | |
| 5 | 07 | 7F | | D6 | |
| 6 | 0A | 7F | HOP 00 | F6 | the seventh note, then back to row 0 (`HOP 00`: row 0, for good) |
| 7–F | | | | | empty |

V `7F` is full: the phrase's velocity and CHA do the dynamics. **Changed from the voices file:**
`HOP 00` shares row 6 instead of sitting on a row 7 of its own (as Overpass's stab table does).
**Unverified** (section 10, check 5): count the rings.

## 9. The check

### Every note against its chord

The model walks every pitched note of the bass, pad, lead and sky in every chain of every song row
against the chord of its bar (`python3 po.py`). Unexpected: none. Expected, from the plan:

- **C6 over G/F** at the end of row 07 (phrase 68, row 8): the variation's climb, D G A C6. The
  eleventh of G and the fifth of the F bass; it is held into row 08's Dm11, where it is the seventh.
- **Bells:** D over Fmaj9 (the thirteenth) and E over G/F (the sixth of G, the major seventh of the
  bass F): the plan's "color tones, never a clash".

### Rubs between parts

- **Counter-line F5 over the pad's E5**, the first bar of row 06 (a half step), and F6 over E5 in
  row 08 (a minor ninth). Both come from fixed material (the counter-line's first note, the stack's
  top). Over Dm11 they are the third and the ninth, a cluster pads use on purpose; since the
  counter-line now enters on beat 3, it lasts half a bar. Flagged above.
- **The bell's F6 against the pad's E5** is a minor ninth whenever the tune reaches its seventh
  note: the Fmaj7 color with the root on top, in both fixed parts. It is a ping that dies in a bar.
- **Row 08's E6 (counter-line) against the bell's F6**, a half step in the same octave, if the
  bell's F6 lands during bars 2 or 4. Random by design; it lasts as long as the bell.
- Elsewhere the lead meets the pad in unisons (E5, D5) or whole steps, and the bells sit above the
  pad (G5–F6 against a top of E5).

### Envelopes against rhythms

- **Kick:** 0.35 s decay, struck 1.15 s apart, then the rim two rows (0.38 s) after the second:
  the kick has died when the rim takes the track. The ghost rim on the "and" of 4 is cut by the
  next downbeat's kick after 0.38 s; the rim's own tail is 0.22 s.
- **Ticks:** 64 ms chirps on 192 ms rows: always separate. The RET roll's 96 ms spacing keeps each
  retrigger a chirp of its own.
- **Bells:** a one-bar fade, cut by the next bell: 0.38–0.77 s of tail in the full rows, a bar or
  more in the sparse ones. The delay (dotted eighth, feedback 70) carries the rest, which is the
  plan's "delay as part of the instrument". The last bell (row 0A, bar 5) dies before row 0B's OFF.
- **ADSR voices hold until an OFF** (his notes). Every one has its OFF: bass in row 0A bar 6, pad in
  row 0A bar 7, lead in row 09 bar 6, sky at row 0B, dust in row 0B bar 4, hiss in row 03 bar 7 and
  row 0B bar 7. The kick, rim, ticks and bells die by themselves.
- **Hiss timing:** its OFF in row 03 is at bar 7, row 8; a 3.7 s release ends it at about bar 8,
  row B, a bar before the kick. In row 09 the 2.9 s attack and the three-bar `VOL` rise overlap: it
  arrives over the first three bars.
- **Pad:** a 2.9 s attack under a shut filter at row 00 (the opening is both a fade and a sweep);
  its OFF in row 0A bar 7, after six bars of closing, releases over 3.7 s, gone by bar 8.
- **Lead:** the late vibrato (two beats) suits the theme: the quarter notes are plain, the half and
  whole notes bloom. Its longest note (the B5 of row 09, 2.5 bars) is inside the vibrato envelope's
  8.2 s hold. The ADSR's 80 ms breath-in re-attacks from the current level on tied notes.
- **Sky:** OFF at the start of row 0B; about 6 s, two bars.

### Registers

| Part | Range | Against |
|---|---|---|
| Bass | F1–D2 | alone |
| Kick | C2 (the drop from about an octave and a half above) | with the bass: the optional duck (voices file, 04 MOD4) is there if they pile up |
| Pad | F3–E5 | |
| Sky | D4–F4 | inside the pad, between C4 and G4: a texture, no new pitch |
| Lead | C5–C6 (C6–G6 in row 08) | overlaps the pad's top (D5/E5) in unisons and seconds; above the pad otherwise |
| Bells | G5–F6 | above the pad; shares G5–B5 with the lead (seconds and unisons) and, in row 08, D6–F6 |
| Ticks | F7–A7 | above everything |
| Dust, hiss | noise | |

Row 08 is the one crowded register (lead and bells both around E6–G6), which is the plan's
"thinner and further away" with the bells; the lead is louder (DRY A8 against 90).

### Levels and sends

The voices file's balance holds with these velocities: kick 48–68, rim 20–50, ticks 18–38, bass
40–58, pad 70, bells 30–50, lead 48–5C, sky, dust and hiss 60. Bells (DEL 58) and lead (DEL 40)
are the parts in the delay; pad and sky carry the reverb. Nothing in the parts adds level.

### Each step has work

Every step from 2 to 9 adds an instrument and at least one chain the song uses; step 9 also writes
the arrangement-only phrases (the fades, the soft kick, the sparse and thinning bells and ticks,
the theme's variation and the octave-up chain, the last F, the pad's closing). Step 1 is the
project setup only, as in the earlier songs; step 10 is Live mode and the mix.

## 10. Unverified: the device checks

Each becomes an Unverified box on the pages.

1. **A strike at the top of every song row is inaudible** (pad, sky, dust, hiss, bass). Listen at
   the boundary from row 01 to 02. If a part bumps, take its strike out where its note doesn't
   change: for the pad, phrase 40 loses its note and keeps its `CRD 00`; for the dust and hiss,
   chains of FE replace 80 and 13 after their first row; the sky keeps its strikes in rows 06–09,
   where it moves between F and D, and gets an FE chain in the other rows. Playback started from
   a middle row then begins without those parts, and Live mode can only cue them from their first
   row.
2. **A note with an instrument number resets the pad's bank to `00`.** Written with `CRD 00` on the
   strike anyway, so it doesn't matter.
3. **REP's unit and step.** Set `REP 04` and read the help line: a quarter-step REP shows `1.00`
   (or "1"). If it shows `4`, use `REP 01`/`FF` for the sweeps and `02`/`FE` for the fades. Listen:
   does the pad's filter finish opening at about bar 7 of row 00? If it is done in a bar, REP is
   counting ticks, not rows: lower the value until it takes six bars.
4. **The cutoff command, absolute or relative.** Highlight CUTOFF in instrument 05 and go to the
   phrase: the default command is the cutoff's, and its help line says which (manual p. 82). If
   relative: `CUT A0` on the strike (70 minus 60), `REP 04`, `RTO 70` (RTO is absolute, Tim, 4.0
   meetup); closing: `CUT 00`, `REP FC`, `RTO 10`.
5. **The bells' HOP and TIC 00.** Count the rings of one cycle in a sparse row: A5 E6 D6 A5 G5 D6
   F6, then A5. Seven is right. **Six** (F6 never rings): the HOP acts before its row's note; move
   `HOP 00` to row 7 alone. **Eight** (an extra G5 before A5), only possible with the HOP on its own
   row: a HOP row takes a trigger; put it back on row 6.
6. **THO 00 on the first bell of row 01.** Start the song from row 05, let it run into row 00, and
   listen to row 01's first bell: is it A5, followed by E6? If the first bell is something else and
   A5 comes second, THO acted after the trigger: move `THO 00` to row 0 of phrase 52, beside the
   `SED 07`, where no note sounds.
7. **A CHA-skipped bell leaves the table where it was.** In row 01 the tune should keep its order
   however many bells drop out.
8. **SED resets CHA as well as RNL.** Play rows 04–05: the bell rhythm in both rows should be
   identical. Rows 07 and 08: the ticks should be identical hit for hit (the bytes too).
9. **`VOL` is relative, and REP fades it.** Row 03's hiss should fade over bars 5–7; row 09's
   lead B5 over bars 4–5. If nothing fades, delete the `VOL`/`REP` rows and let the OFFs and their
   releases do it (the hiss then ends more abruptly: move its OFF to bar 6).
10. **`COL 00` with `RNL FF` gives a different byte each hit** (voices file). **RNL in FX2 randomizes
    FX1** (manual p. 77: "the FX command to the left").
11. **CHA in FX3 covers the whole row to its left** (manual p. 76: X is "the left side"). If a
    skipped tick still sounds, the X digit covers only the note columns: no change needed.
12. **MTT's sign and size.** `MTT 06` should be a hair late (24 ms), not early; the help line says
    which (manual p. 79; changelog: negative values exist). Positive values are used everywhere.
13. **RET's span.** Written as retriggering until the next note (two rows: four chirps). If it only
    fills its own row, nothing breaks: two chirps.
14. **Chain TSP on a Wavsynth lead.** Row 08 should sound an octave above row 06 (instrument 07 has
    TRANSP. ON).
15. **Live mode** (step 10): whether a cued track moves on down the song or loops its chain.
16. **`HOP FF` ends the song.** Play rows 0A and 0B: after row 0B's last bar nothing should start
    again. Does the transport stop by itself once all eight tracks have stopped, or does the play
    position run on in silence? Does the hiss's release (from its OFF in bar 7) finish before
    track 1 stops? If a stopped track cuts the release short, move the hiss's OFF in chain 16 to
    bar 6 (phrase 17 into the sixth cell).
17. **Whether rows after a SED stay seeded.** The manual: SED "will reset all random values to a
    specific state" for the track. Read literally, everything random after a SED on that track
    repeats too, so rows 02–03 (after row 01's `SED 07`) and 09–0A (after rows 04–08's) would also
    be the same every time the song is played from row 00, though they carry no SED of their own.
    Listen to rows 02–03 on two playbacks from row 00. If they are identical, the "new every pass"
    rows need playback to start below the seeded row, or the SEDs taken out.

## 11. For the builder

- `tools/m8_polar_orbit.py`, in the shape of `tools/m8_overpass.py`: `po.P`, `po.C`, `po.CORDER`,
  `po.CTRACK`, `po.CSTEP`, `po.CDESC`, `po.SONG` as in `op.py`. New here:
  - `po.CTSP`: chain transpose; pass it as `spec.chains(po.C, po.CSTEP, extra, tsp=po.CTSP)`. The kit
    already reads `tsp` (Low Tide).
  - `po.W` (the working rows, steps 2–8) and `po.FINAL_STEP = 9`: `song_rows(po.W, po.SONG,
    range(2, 9), po.FINAL_STEP)`. The finished song arrives at step 9 and stays for step 10.
  - `po.C["FE"]` is the silence chain (FD, then seven FE), the same one the generators add as
    `FE_CHAIN`. `po.C["FD"]` is the end chain (FD, six FE, then FC with `HOP FF`); row 0B names
    it on tracks 2 to 7.
  - `po.TRACKS`, `po.HARMONY` (the harmony list, in the shape `harm()` builds), `po.BANKS` (the
    pad's two banks, for the roll and the demo, as Overpass's `VOICING`), `po.BELL_TABLE`.
- Track 1 holds two parts: the hiss (0A) in rows 00–03 and 09–0B, the kick and rim (00, 01) in
  04–08.
- The kit doesn't model TIC 00 tables (`expandTables` skips TIC 00): the bells will draw and play
  as G5 unless the demo expands table 06 per trigger. It also doesn't play CHA, SED, RNL, MTT,
  RET, REP or THO; the roll draws every chance hit. (Since done by the builder: the kit steps a
  TIC 00 table once per trigger that plays, follows THO, and seeds CHA with SED; see
  `docs/m8-guide-plan.md`, revision 6.)
- The instruments, table 06 and the mix are not yet in `tools/songs/instruments.py` (voices file,
  last note).
