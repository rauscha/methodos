# Polar Orbit: the instrument settings

**Changed by the central agent, 2026-12-11** (reasons in `docs/songs/polar-orbit-parts.md`,
"Changes to the voices file"):

1. **REP values are `REP 04` / `REP FC`** (one step a row up or down), not `01` / `FF`: since the
   3.0 firmware REP counts quarters (Tim, 3.0 meetup [0:40:49], "four times slower… the fraction
   here 0.25, .5"). Section 2 (05), section 4 and section 5 updated.
2. **RTO is absolute** (Tim, 4.0 meetup [0:17:56]), so the relative-cutoff fallback is `CUT A0`,
   `REP 04`, `RTO 70` (not `RTO 00`), and the closing `CUT 00`, `REP FC`, `RTO 10`.
3. **Table 06: `HOP 00` moved to row 6's FX1** (sharing the F6), as Overpass's stab table; row 7
   is empty. The HOP-on-its-own-row version is now the fallback.
4. **08 AIR: notes `F-4` / `D-4`** (an octave up, the orchestrator's decision on note 5) and **EQ
   `--`**: EQ slot 05's side low cut at 500 Hz would make the sky, now at 294–349 Hz, mono.
5. **0A HISS plays on track 1**, rows 00–03 and 09–0B (the orchestrator's decision on note 4).
6. **02 TELEMETRY notes `F-7`, `G-7`, `A-7`**: the three pitches common to every chord.

**DRAFT, 2026-12-11. Written by the voices agent; not reviewed by Andrew.** The second sheet in
the Song 4 relay (plan, voices, central pass with the parts, pages), written from
`docs/m8-song4-plan.md` (itself a DRAFT). This sheet has every instrument's screen, its mod slots,
the bells' table, the effects and the mix. It writes no phrases. Nothing here has been tried on
the device: every value is a starting point, and every guess carries an **Unverified** line with
the screen check or listening test that settles it.

**Sources, in order of authority:** his device findings (`~/repos/music/rig/m8-notes.md`, marked
**(notes)**), the manual v6.5.2 (**(manual p. N)**: the PDF page numbers, the `<!-- page N -->`
markers in `~/music-library/manuals/md/dirtywave-m8-operation-manual.md`, not the printed folios),
the changelog to 6.6.3 (**(changelog)**), the meetup transcripts (**(meetup)**, via
`docs/sources/m8-meetups/DIGEST.md`), the JBL 305P MkII spec sheet in the same manuals folder, and
the earlier song sheets (Overpass, Faded Polaroid, Low Tide's `tools/m8_low_tide.py`). Anything
unmarked is new here.

## Summary

| Inst | Name | Type | Track | Character |
|---|---|---|---|---|
| 00 | WALL KICK | WAVSYNTH (SINE) | 1 | a soft round thump with a slow pitch drop; no click |
| 01 | DUST RIM | MACROSYN 29 FILTERED NOISE | 1 | a dry, short, dusty brush-rim with a little room |
| 02 | TELEMETRY | MACROSYN 2E DIGITAL MOD | 2 | tiny high data chirps, a different byte every hit |
| 03 | GEIGER | MACROSYN 2B CLOCKED NOISE | 2 | a short grainy click, the variety tick |
| 04 | GROUND | FMSYNTH (2-op + octave) | 3 | a near-sine bass with a soft felt onset and its own octave |
| 05 | SKY PAD | HYPERSYNTH (SINE ORGAN) | 4 | the five-note stack, wide, slow wow, filter breathing over 7 bars |
| 06 | SIGNAL | FMSYNTH (bell) | 5 | a glassy, slightly inharmonic bell; its table plays the 7-note cycle |
| 07 | WHISTLE | WAVSYNTH (TRIANGLE) | 6 | the wonky flute-whistle: strong wow, vibrato that arrives late, a little drive |
| 08 | AIR | MACROSYN 2C GRANULAR CLOUD | 7 | a cloud of sine grains whose density rises and falls over 16 bars |
| 09 | DUST | MACROSYN 2D PARTICLE NOISE | 8 | sparse high pops and crackle, wandering density |
| 0A | HISS | MACROSYN 29 FILTERED NOISE | 1, rows 00–03 and 09–0B | a faint bed of radio hiss |

Free slots used: instruments 00–0A; table 06 (the bells' own); EQ slots 05 and 06. No groove (the
plan wants straight time; MTT does the nudging). No samples anywhere.

## How to read the numbers

At **78 BPM**: one tick is 32 ms; a sixteenth (one phrase row, a "step") is 6 ticks, 0.192 s; a
beat is 24 ticks, 0.769 s; a bar is 96 ticks, 3.08 s; an eight-bar song row is 24.6 s.

- **AHD** times are hex ticks and follow the tempo: `06` a sixteenth, `0C` an eighth, `18` a beat,
  `60` a bar. (notes; manual p. 27)
- **ADSR** times are seconds and don't follow the tempo. Known points from his screen: `60` =
  0.200 s, `C2` = 2.869 s, `CB` = 3.663 s (notes). Every other ADSR time here is a target written
  "→0.35 s": **set it by the help line** at the bottom of the screen, which reads seconds. ADSR
  small values start at about 2 ms (meetup 4.0). An ADSR only releases on an OFF (notes; manual
  p. 27); since 6.6 a same-instrument retrigger resumes the attack from the current level
  (changelog), so re-struck held notes don't dip.
- **LFO FREQ is a period in steps, higher is slower** (notes): `01` one step (about 5.2 wobbles a
  second at this tempo), `0A` ten steps (1.9 s), `10` one bar (3.08 s), `18` a bar and a half,
  `20` two bars, `70` seven bars (21.5 s), `80` eight bars (one song row), `FF` 255 steps (about
  16 bars, 49 s).
- **Pitch mod amounts:** a full amount on PITCH is "about four octaves" and low values were
  remapped in 4.0 to be finer (meetup 4.0, Tim, not sure of the exact figure). So `01` on a pitch
  LFO is a fraction of a semitone: the tape wow on his own cards.
- **Mod types** show a number on 6.6.3: `00` AHD ENV, `01` ADSR ENV, `03` LFO (notes). TRIG ENV is
  `04` by the manual's order (AHD, ADSR, DRUM, LFO, TRIG, TRACKING; manual p. 25); his photos
  don't show it. DEST `01` VOLUME, `07` CUTOFF (notes).
- **PAN `80` is center.** The sends read DRY, MFX, DEL, REV (notes).
- **Macrosynth SHAPE numbers** follow the Braids model order, which his own screens confirm up to
  `28 WAV PARAPHONIC` (his photo of instrument 10) and `1F FLUTED`, `20 STRUCK BELL`, `22 KICK`,
  `23 CYMBAL`, `24 SNARE` (his cards). The noise models follow in the manual's order (manual
  pp. 83–87): `29 FILTERED NOISE`, `2A TWIN PEAKS NOISE`, `2B CLOCKED NOISE`, `2C GRANULAR CLOUD`,
  `2D PARTICLE NOISE`, `2E DIGITAL MOD`. **Unverified:** read the name on the screen; if a number
  is off, pick by name.
- Screen order is as on his photo of instrument 10: TRANSP., TBL. TIC and EQ under the name, then
  the sound, filter, amp and mixer rows. The FM synth puts ALGO and MOD1–MOD4 before the filter
  and its four operator rows (A–D) between them (manual p. 65).

## 1. Before you start

- [ ] A new project at **78 BPM** (`T▸078` top right).
- [ ] **Free slots:** instruments 00–0A, table 06, EQ slots 05 and 06. Nothing else.
- [ ] **Headphones** for the mix pass. The plan calls it a headphones record, and the JBLs barely
      reach the bass's F1 (section 2, 04).

## 2. Instruments

In track order. Each value's "Why" ties it to the plan's sound description for the part.

### 00 WALL KICK · WAVSYNTH · track 1 · step 7

The target: a soft, round thump, felt more than heard, no click, like a kick heard through a wall.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | OFF | percussion: nothing should move it (manual p. 23) |
| TBL. TIC | 01 | default; no table |
| EQ | -- | none |
| SHAPE | SINE | the round body (manual p. 57) |
| SIZE | 20 | the value his cards use; see Unverified |
| MULT | 00 | one cycle: no "hard sync" edge |
| WARP | 00 | symmetric: pure |
| SCAN | 00 | the row after WARP is SCAN on 6.6.3 (changelog) |
| FILTER | LOWPASS | |
| CUTOFF | 60 | the wall: takes off the top of the drop and anything the drive adds high up |
| RES | 00 | no ring |
| AMP | 20 | a little gain into the sine limiter |
| LIM | SIN | the overflow is fed through a sine function (manual p. 58): a soft rounding that adds a little third harmonic, so the thump reads on small speakers without a click |
| PAN | 80 | center, mono |
| DRY | D0 | the floor with the bass |
| MFX | 00 | no chorus on the low end |
| DEL | 00 | |
| REV | 00 | dry: the reverb's input cut would remove it anyway |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 01 ADSR ENV | VOLUME | AMT FF, ATK →0.004 s, DEC →0.35 s, SUS 00, REL →0.05 s | an ADSR, not an AHD, because its attack can be a few milliseconds (meetup 4.0) where an AHD's smallest step is a tick, 32 ms. 4 ms is too short to hear as a fade but long enough to kill the click. SUS 00 means it dies away by itself; no OFF needed |
| MOD2 | 00 AHD ENV | PITCH | AMT 60, ATK 00, HOLD 00, DEC 05 | the drop: starts high (target about an octave and a half above the note) and falls in 5 ticks, 0.16 s. A slower drop than a club kick: a "thoom", not a "tick" |
| MOD3–4 | -- | | | |

**Note to play:** `C-2` (65 Hz, the fifth of F, inside the plan's F1–C2 range). The drop ends on it.

**How it gets there:** a sine with a 4 ms fade-in and a 0.16 s pitch fall makes a thump with no
transient; the lowpass and the sine limiter round off what's left, so it's felt as a push rather
than heard as a hit.

**Unverified:** (1) **Pitch AMT scale and sign**: listen: does the pitch *fall* about an octave and a
half? If it rises, the amount is signed (try a value above `80`); if it chirps, lower AMT; if it's
a dull boom with no "thoom", raise it. (2) **SIZE on a sine**: listen to SIZE `20` against `FF`;
keep whichever is rounder (the manual only says "horizontal size of the waveform", p. 57).
(3) **ADSR targets**: which hex gives 0.004 s and 0.35 s (help line). (4) Listen: does any hit
click? If hits vary in weight, the oscillator isn't restarting its phase: try `SNC 00` on the kick
rows (SNC, oscillator phase, added for Wavsynth: changelog).

### 01 DUST RIM · MACROSYN · track 1 · step 7

The target: a dry, dusty rim or brush, short, a little room.

**Why FILTERED NOISE and not Wavsynth NOISE:** the Wavsynth's noise is "classic LFSR noise"
(manual p. 57), an 8-bit digital hiss that needs its own filter shaping to stop sounding like a
video game. FILTERED NOISE is white noise through a state-variable filter whose cutoff follows the
note, whose resonance is TIMBRE and whose low-pass/high-pass mix is COLOR (manual p. 87): the note
tunes the rim's "tok", TIMBRE sets how much "tok" against "shh", COLOR sets brush against body. That
is the snare in three controls.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | OFF | percussion |
| TBL. TIC | 01 | default |
| EQ | -- | |
| SHAPE | 29 FILTERED NOISE | see above |
| TIMBRE | 40 | some resonance: a faint wooden pitch at the note, the rim |
| COLOR | C0 | toward the high-pass output: brush and air, little body |
| DEGRADE | 10 | dust: a little sample-rate grit |
| REDUX | 00 | |
| FILTER | LOWPASS | |
| CUTOFF | B0 | the fizz above the brush taken off: dusty, not crisp |
| RES | 00 | |
| AMP | 00 | |
| LIM | CLIP | |
| PAN | 88 | a hair right of the kick, so the two don't sit on one point |
| DRY | 98 | quieter than the kick |
| MFX | 00 | |
| DEL | 00 | |
| REV | 38 | "a little room": a short trip into the long reverb |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 00 AHD ENV | VOLUME | AMT FF, ATK 00, HOLD 01, DEC 06 | 7 ticks, 0.22 s: short, a bit over a sixteenth |
| MOD2–4 | -- | | | |

**Note to play:** `D-6` (the filter sits near 1.2 kHz). Higher notes make a smaller, tighter rim.

**How it gets there:** high-passed white noise with a little resonance at 1.2 kHz, dulled on top
and cut short, is a brush hitting a rim; the reverb send gives it the room.

**Unverified:** listen: does `D-6` sound like a rim or a hiss? Move the note first (B-5 to G-6), then
TIMBRE. Whether the noise model's frequency really tracks the note (manual p. 87 says the main
frequency is the cutoff).

### 02 TELEMETRY · MACROSYN · track 2 · step 6

The target: tiny digital chirps, a modem down a long hallway; short, bright, very quiet, slightly
different every hit.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | OFF | texture |
| TBL. TIC | 01 | default |
| EQ | -- | |
| SHAPE | 2E DIGITAL MOD | QPSK-modulated telecom signal: the note is the carrier, TIMBRE the bit rate, COLOR the 8-bit value sent (manual p. 87) |
| TIMBRE | 60 | a bit rate fast enough that a 64 ms chirp holds several symbols: it sounds like data, not a beep |
| COLOR | 80 | **the base for a relative COL** (below): `COL 00` sends byte 80; a randomized COL spans the whole 00–FF |
| DEGRADE | 00 | |
| REDUX | 00 | |
| FILTER | HIGHPASS | |
| CUTOFF | 50 | thin: no body, the "2–8 kHz feel" |
| RES | 00 | |
| AMP | 00 | |
| LIM | CLIP | |
| PAN | 68 | left of center; the Geiger ticks (03) sit right |
| DRY | 68 | very quiet |
| MFX | 00 | |
| DEL | 18 | a few echoes: the data trailing off |
| REV | 40 | the long hallway |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 00 AHD ENV | VOLUME | AMT FF, ATK 00, HOLD 00, DEC 02 | 2 ticks, 64 ms: a chirp, gone before the next sixteenth |
| MOD2–4 | -- | | | |

**Notes to play:** high: `F-7`, `G-7`, `A-7` (carrier about 2.8–3.5 kHz; the central agent kept
to the three pitches every chord in the song contains). Varying the note between hits
changes the carrier. Vary them by hand: RNL in the first FX column randomizes the note *and* the
instrument number together (manual p. 77), which would call up empty instruments.

**The phrase command for COLOR is `COL`**, and it is **relative** (notes: tested on WAV
PARAPHONIC, COLOR `80` + `COL B4` = `34`). A note carrying instrument 02 resets COLOR to 80
(notes; manual p. 76, Relative and Absolute FX Commands). So the parts writer writes `COL 00` and
`RNL FF` to its right: RNL randomizes the command to its left, `FF` being full range on both digits
(manual p. 77), so each hit sends a different byte around 80. `SED` at the start of a chain makes
the sequence of bytes repeat (manual p. 78).

**How it gets there:** a high carrier keyed by a random byte at a fast bit rate, 64 ms long, thin
and wet, is the plan's "data ticking in": no two hits alike.

**Unverified:** (1) the SHAPE number `2E` (read the name). (2) `COL` on DIGITAL MOD: highlight COLOR
in the instrument, go to the phrase: the default FX command becomes that parameter's (manual p. 82);
check it reads `COL` and that the help line calls it relative. (3) RNL's range: listen: do
`COL 00 RNL FF` hits differ audibly? If they only differ slightly, try a COLOR base nearer `00`
with the same RNL. (4) Whether a 2-tick chirp holds enough symbols to sound like data: if it's
just a blip, raise TIMBRE or HOLD to `01`.

### 03 GEIGER · MACROSYN · track 2 · step 6 (optional variety)

The target: the plan's "maybe CLOCKED NOISE for variety": a Geiger counter in the next room.
Track 2 plays one instrument at a time, so the parts writer swaps between 02 and 03 by the
instrument column (or `INS`, manual p. 77).

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | OFF | |
| TBL. TIC | 01 | |
| EQ | -- | |
| SHAPE | 2B CLOCKED NOISE | random samples at a rate set by the note; TIMBRE the periodicity, COLOR the quantization, 2 to 32 levels (manual p. 87) |
| TIMBRE | 00 | no periodicity: a pure random click, no pitch |
| COLOR | 30 | few levels: coarse, 8-bit grain |
| DEGRADE | 00 | |
| REDUX | 00 | |
| FILTER | LOWPASS | |
| CUTOFF | 90 | "in the next room": the top dulled |
| RES | 00 | |
| AMP | 00 | |
| LIM | CLIP | |
| PAN | 98 | right of center, opposite 02 |
| DRY | 60 | quieter than 02 |
| MFX | 00 | |
| DEL | 00 | dry, so it reads as a different object from 02 |
| REV | 40 | |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 00 AHD ENV | VOLUME | AMT FF, ATK 00, HOLD 00, DEC 01 | one tick, 32 ms: a click |
| MOD2–4 | -- | | | |

**Notes to play:** `C-6` to `C-7`; the note sets the clock, so higher notes are finer grit.

**How it gets there:** a 32 ms burst of coarse random steps, dulled, is a click with grain in it, the
Geiger counter's tick.

**Unverified:** the SHAPE number `2B`. Listen: if it sounds like a buzz rather than a click, lower the
note.

### 04 GROUND · FMSYNTH · track 3 · step 3

The target: round, warm, almost a sine; a soft felt attack, no buzz; a slight slow wow.

**Why FM 2-op and not Wavsynth:** the bass has to be heard on his JBL 305P MkII, which are
±3 dB from 49 Hz and −10 dB at 43 Hz (JBL spec sheet, p. 2). F1 is 43.7 Hz: a pure sine F1 sits at
the speakers' −10 dB point and mostly vanishes. FM at a 1:1 ratio and a low index adds the 2nd and
3rd harmonics smoothly, the warm "rounded sine" (a triangle's harmonics are odd only, the hollow,
woody sound of the Polaroid arp), and the second operator pair can add a quiet octave as part of
the patch. The ear hears F1 from its harmonics even where the speaker can't play it.

**Does F1 alone read on the JBLs?** As a pure sine, no. With this patch, yes: operator D plays the
octave (F2, 87 Hz, inside the speakers' flat range) at a low level on every note, so **the parts
writer does not need to double F2** on another track. In headphones the F1 itself is there. The
plan's "soft F2 octave allowed late in the row" stays an option, not a fix.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | ON | default |
| TBL. TIC | 01 | default; no table |
| EQ | -- | none |
| ALGO | 07 [A>B]+[C>D] | two pairs side by side, as Glass keys and FM SUB: one FM pair (the body) and one plain sine (the octave) |
| MOD1 | 00 | unused |
| MOD2 | 00 | unused |
| MOD3 | 00 | unused |
| MOD4 | 00 | unused |
| FILTER | LOWPASS | |
| CUTOFF | 40 | closed down to the low harmonics: "no buzz"; the envelope below opens it a little on each note |
| RES | 00 | |
| AMP | 00 | |
| LIM | CLIP | |
| PAN | 80 | dead center, mono |
| DRY | C8 | the floor, a step under the kick |
| MFX | 00 | mono: no chorus on the bass |
| DEL | 00 | |
| REV | 08 | almost none: a trace so it sits in the same space |

| Op | Shape | RATIO | LEV | FB | MOD | Why |
|---|---|---|---|---|---|---|
| A | SIN | 1.00 | 28 | 00 | -- -- | the modulator: a 1:1 ratio keeps the harmonics in tune; a low level is a low index, a sine with a little warmth |
| B | SIN | 1.00 | C0 | 00 | -- -- | the body you hear |
| C | SIN | 1.00 | 00 | 00 | -- -- | off, so D is a plain sine |
| D | SIN | 2.00 | 38 | 00 | -- -- | the octave, quiet: what makes F1 audible on small speakers |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 01 ADSR ENV | VOLUME | AMT FF, ATK →0.04 s, DEC →1.5 s, SUS C0, REL →0.8 s | 40 ms in: soft, no click. Sags a little over the first bar and holds through two-bar notes; releases over about a beat on an OFF |
| MOD2 | 00 AHD ENV | CUTOFF | AMT 28, ATK 01, HOLD 00, DEC 10 | the felt attack: the filter opens a little for 16 ticks (0.5 s) and closes, a soft "pff" of harmonics at the start of each note. It retriggers on the re-struck pedal, so each restrike is felt but the volume doesn't dip (6.6 retrigger, changelog) |
| MOD3 | 03 LFO | PITCH | OSC SIN, TRIG FREE, AMT 01, FREQ 20 | the slow wow: the smallest depth, one wobble every two bars |
| MOD4 | 04 TRIG ENV | VOLUME | AMT negative, about 25%; ATK 00, HOLD 02, DEC 0C; SRC 80 | **optional, from step 7:** a gentle duck under the kick (SRC 80 = track 1, manual p. 28), so the kick's C2 and the bass's F1 don't pile up on beat 1. Leave empty until the kick arrives |

**Notes to play:** F-1 (A pedal), D-2, A#1, F-1, C-2 (B line), as the plan.

**How it gets there:** a sine with a touch of 1:1 FM and a quiet octave, filtered low, with a filter
puff on each note and a tiny two-bar wow, is a warm near-sine whose fundamental you feel and whose
octave you hear.

**Unverified:** (1) listen: is there a buzz? Lower A's LEV first, then CUTOFF. Is the octave too
present (it should sound like one note, not two)? Lower D's LEV. (2) Whether CUTOFF `40` passes the
F2 octave: listen on the JBLs: if F1 vanishes, raise CUTOFF. (3) The ADSR targets by the help
line. (4) TRIG ENV's negative amount on screen (carried from Low Tide and Overpass).

### 05 SKY PAD · HYPERSYNTH · track 4 · step 2

The target: warm, soft, wide, slightly seasick: a sine-organ chord with a slow tape wow and a filter
that breathes on a very long LFO.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | ON | default |
| TBL. TIC | 01 | default; no table |
| EQ | 05 | the side-mode low cut (section 3): the pad's low end goes mono, its top stays wide |
| SHAPE | SINE ORGAN | 6.6's sine-based shapes (changelog; meetup 6.6): gentler than saws, so the one major second (G4–A4) shimmers instead of beating hard. Of the sine shapes, ORGAN is the one most likely to have upper partials for the filter to work on. Fallback: SOFT SAW (Low Tide's) |
| SCALE | 00 | the song scale (manual p. 67); leave the song chromatic |
| CHORD | 00 | bank 00 (below) |
| SHIFT | 80 | both halves of the chord at full (notes) |
| SWARM | 06 | small: a slow shimmer, not a buzz. Lush detune lives around 04–10; 80 is a fifth each way (notes; meetup 3.0) |
| WIDTH | E0 | wide: "wide pad" |
| SUBOSC | 80 | off (notes): the bass has the low end |
| FILTER | LOWPASS | |
| CUTOFF | 70 | **where the opening REP ends** (below) and where the pad lives the rest of the song: warm, the top softened |
| RES | 10 | a little body at the cutoff, so the breathing is heard |
| AMP | 00 | |
| LIM | CLIP | |
| PAN | 80 | center; the width is WIDTH's |
| DRY | C0 | the sine shapes are "a little quieter" on purpose (meetup 6.6); this is mid-level for them |
| MFX | 28 | some chorus: more width, more tape |
| DEL | 08 | a trace |
| REV | 70 | the sky: much of it lives in the long reverb |

**The two banks** (notes: the CHORD row reads bank, then six interval slots in hex). Over a held
`F-3`:

| Bank | Slots | Sounds | Used for |
|---|---|---|---|
| 00 | `00 07 0E 10 17 --` | F3 C4 G4 A4 E5 | Fmaj9 (A bars 1–2, 5–6) and the frozen B stack |
| 01 | `00 06 0E 10 15 --` | F3 B3 G4 A4 D5 | G/F, the Lydian bank (A bars 3–4, 7–8) |

Enter the five intervals and **delete the sixth slot with OPTION + EDIT** (notes: a default `00`
slot stacks a copy of the played note). `CRD 00` / `CRD 01` on note-less rows changes bank with no
re-attack (notes). Check: `17` is 23 semitones and `15` is 21; Low Tide's banks reached `18` (24),
so the range is there.

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 01 ADSR ENV | VOLUME | AMT FF, ATK C2, DEC 00, SUS FF, REL CB | both known from his screen: 2.869 s in, 3.663 s out after the OFF (notes). Holds for as long as the note does |
| MOD2 | 03 LFO | CUTOFF | OSC SIN, TRIG FREE, AMT 28, FREQ 70 | the breathing: one cycle every **seven** bars (21.5 s), so it lands differently in every eight-bar row, the Music for Airports trick applied to the filter |
| MOD3 | 03 LFO | PITCH | OSC SIN, TRIG FREE, AMT 01, FREQ 18 | the tape wow, the smallest depth, a bar and a half a cycle (4.6 s): perceptible, "slightly seasick" |
| MOD4 | -- | | | free (a kick duck can go here if the pad crowds the kick: TRIG ENV, SRC 80) |

**The opening sweep (plan step 2, song row 00).** The command is the Hypersynth's **cutoff FX
command**, written `CUT` here as in Overpass. The instrument's CUTOFF `70` is where it must end.

- **If `CUT` is absolute** (the help line shows a plain value): on the pad's first note row,
  `CUT 10` (nearly shut); then `REP 04` (add 1 every row: REP counts quarters since 3.0, so `04` is
  one whole step; changed by the central agent); then `RTO 70` (stop at 70). From 10 to
  70 is 96 rows: **the filter is fully open after six bars** and holds for the row's last two.
- **If `CUT` is relative** (the help line shows an offset): `CUT A0` (70 minus 60 = 10), `REP 04`,
  `RTO 70` (RTO sets an absolute stop, Tim, 4.0 meetup): the same 96 rows. Only valid if each
  relative command is measured from the instrument's CUTOFF rather than added to the current value;
  report back which.
- **Closing (row 0A):** the same in reverse: `CUT 70` (or `00` relative), `REP FC`, `RTO 10`,
  then the OFF. REP with `FC` as minus one whole step follows the manual's relative convention
  (p. 76, `FF` = minus one unit) and the quarter steps, assumed for REP.
- The cutoff LFO keeps breathing on top of the sweep; that is fine, it's what the plan's "filter
  closed, opening" plus "a filter that breathes" adds up to.

REP is manual p. 77 (continues across phrases, shown `^^`); RTO p. 78; RTO explained by Tim in the
4.0 meetup: "put the RTO right after the REP".

**How it gets there:** five sine-organ voices in stacked fifths, barely detuned and spread wide, fade
in over three seconds; a tiny pitch wow and a seven-bar filter swell make the sky move without
anything changing.

**Unverified:** (1) **SINE ORGAN** exists under that name on the SHAPE list (changelog and meetup say
so) and has enough upper partials for CUTOFF to be heard: listen while moving CUTOFF from 10 to 70;
if nothing changes, use SOFT SAW. (2) **The cutoff command's name, and absolute or relative**:
highlight CUTOFF, go to the phrase; read the default command and its help line (manual p. 82).
(3) REP's step is one phrase row (the manual says "per step"). (4) Level: the sine shapes are
quiet; if the pad disappears under the bells, raise DRY before anything else.

### 06 SIGNAL · FMSYNTH · track 5 · step 5

The target: glassy, pure, a little inharmonic, a toy glockenspiel heard over a shortwave radio:
quick strike, long soft tail, slightly detuned partials. A new bell, not the Struck bell card.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | ON | default |
| TBL. TIC | 00 | **one table row per trigger** (manual p. 31): the table picks each note |
| EQ | 06 | the radio band (section 3): thin at the bottom, softened at the top |
| ALGO | 07 [A>B]+[C>D] | two pairs: A strikes B (the bell's body and clang), D is the inharmonic second partial |
| MOD1 | 00 | the base the strike envelope sweeps up from |
| MOD2 | 00 | the base the partial's envelope sweeps up from |
| MOD3 | 00 | unused |
| MOD4 | 00 | unused |
| FILTER | LOWPASS | |
| CUTOFF | C8 | glassy but not piercing at G5–F6 |
| RES | 00 | |
| AMP | 00 | |
| LIM | CLIP | |
| PAN | 70 | a little left; the lead sits a little right, and their echoes cross |
| DRY | 90 | the bell is a point of light, not a lead |
| MFX | 10 | a trace of chorus: the radio's drift |
| DEL | 58 | "the delay as part of the instrument": the dotted-eighth echoes fill the eighth-note slots CHA leaves empty |
| REV | 50 | far away |

| Op | Shape | RATIO | LEV | FB | MOD | Why |
|---|---|---|---|---|---|---|
| A | SIN | 3.50 | 70 | 00 | 1 LEV, -- | the strike: a non-integer ratio puts the sidebands between the harmonics, the clang of struck metal; its level follows MOD1 and dies in a sixteenth |
| B | SIN | 1.00 | C0 | 00 | -- -- | the tone: once A has faded, a pure sine tail |
| C | SIN | 1.00 | 00 | 00 | -- -- | off, so D is a plain sine |
| D | SIN | 2.76 | 48 | 00 | 2 LEV, -- | the second partial of a real glockenspiel bar sits near 2.76 times the first, not 3: the "slightly inharmonic" ring. Its level follows MOD2 and fades in half a bar, faster than B |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 00 AHD ENV | VOLUME | AMT FF, ATK 00, HOLD 00, DEC 60 | a one-bar fade (3.08 s): the long soft tail, heard wherever CHA leaves room |
| MOD2 | 00 AHD ENV | MOD1 | AMT FF, ATK 00, HOLD 00, DEC 06 | the strike: A from full to nothing in a sixteenth (0.19 s) |
| MOD3 | 00 AHD ENV | MOD2 | AMT C0, ATK 00, HOLD 00, DEC 30 | the inharmonic partial: from three-quarters to nothing in half a bar (1.54 s) |
| MOD4 | 03 LFO | PITCH | OSC SIN, TRIG FREE, AMT 01, FREQ 20 | the shortwave drift, the smallest depth, two bars a cycle |

#### Table 06 (the bell's own) · step 5

**The phrase always plays `G-5`** (instrument 06). The table transposes it. G5 is the lowest note
of the set, so every transpose is zero or up and no negative N is needed. Every pitch is in
D E F G A.

| Row | N | V | FX1 | FX2 | FX3 | Sounds |
|---|---|---|---|---|---|---|
| 0 | 02 | 7F | | | | A5 |
| 1 | 09 | 7F | | | | E6 |
| 2 | 07 | 7F | | | | D6 |
| 3 | 02 | 7F | | | | A5 |
| 4 | 00 | 7F | | | | G5 |
| 5 | 07 | 7F | | | | D6 |
| 6 | 0A | 7F | HOP 00 | | | F6, then back to row 0 |
| 7–F | | | | | | empty |

- `HOP 00` in a table jumps to row 0 (`0` times = for good; manual p. 77, Faded Polaroid sheet).
- V `7F` is full: the phrase velocity and CHA do all the dynamics (V multiplies the phrase V,
  manual p. 31).
- N is in semitones above the played note: `02` A5, `09` E6, `07` D6, `00` G5, `0A` F6.

**How it gets there:** a 3.5:1 clang that's gone in a sixteenth over a pure sine body, plus a
quieter partial at 2.76 that fades in half a bar, is a small glockenspiel bar; the drift, the band-
limited EQ and the long dotted-eighth echoes put it on the radio.

**Unverified:** (1) **The HOP row and TIC 00** (the plan's polymeter depends on it): count the notes
of one cycle. Seven (A5 E6 D6 A5 G5 D6 F6) is right. The HOP shares row 6 (changed by the central
agent, as Overpass's table). If you hear six, F6 never ringing, the HOP acts before its row's note:
move `HOP 00` to a row 7 of its own (and if that then gives eight, an extra G5 before A5, a HOP row
takes a trigger: put it back). (2) **How an FM mod reaches an operator** (carried from
Overpass): MOD2's DEST `MOD1` with A's MOD slot `1 LEV`. Listen: does the clang die within a
sixteenth? If the bell is plain sine from the start, raise MOD1 a little; if it never stops
clanging, check the DEST list on an FM instrument. (3) **Ratio resolution**: can RATIO be set to
`3.50` and `2.76`? If only whole or half steps exist, use `3.50` and `2.50` or `3.00`; the help line
shows the steps. (4) Whether a CHA-skipped trigger leaves the table where it was (plan's open
item). (5) Whether a bell note with the instrument number restarts the table (expected not, with
TIC 00; Overpass relied on the same).

### 07 WHISTLE · WAVSYNTH · track 6 · step 8

The target: a soft, slightly wonky synth flute-whistle, the classic Boards of Canada lead: a
triangle with a strong slow wow, a touch of drive, vibrato that arrives late, a delay.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | ON | default |
| TBL. TIC | 01 | default; no table (see the vibrato) |
| EQ | 06 | shared with the bells: the low cut keeps the drive's mush out of the delay |
| SHAPE | TRIANGLE | the hollow, flute-like fundamental |
| SIZE | 20 | (card value, Polaroid arp) |
| MULT | 00 | |
| WARP | 10 | a little pushed to one side (manual p. 58): a hint of even harmonics, the breathy edge of a whistle |
| SCAN | 00 | |
| FILTER | LOWPASS | |
| CUTOFF | 98 | soft: never shrill in C5–C6, and still soft at G6 in row 08 |
| RES | 10 | a small nasal edge |
| AMP | 18 | a little gain |
| LIM | POST:AD | the gain clipped softly *after* the filter (manual p. 58): a touch of drive that warms without brightening |
| PAN | 90 | a little right |
| DRY | A8 | above the pad, under the kick's weight |
| MFX | 18 | a little chorus: tape |
| DEL | 40 | "a delay": the echoes fill the long notes' gaps |
| REV | 50 | |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 01 ADSR ENV | VOLUME | AMT FF, ATK →0.08 s, DEC 00, SUS FF, REL →0.6 s | a soft breath in (80 ms), holds while the note lasts, releases over three sixteenths on an OFF; since 6.6 tied and slid notes don't re-dip (changelog) |
| MOD2 | 03 LFO | PITCH | OSC SIN, TRIG FREE, AMT 03, FREQ 0A | the **strong** slow wow: three times the pad's depth, a cycle every 1.9 s, out of step with every other wow in the song: the "wonky" |
| MOD3 | 00 AHD ENV | MOD AMT | AMT FF, ATK 30, HOLD FF, DEC 30 | **the late vibrato's fade-in.** MOD AMT scales the next slot's amount from 0 to 100% (manual p. 25: "Mod 3 affects 4"). ATK 30 is 48 ticks, two beats (1.54 s): the vibrato is absent for a quarter note and full after a half note. HOLD FF (8.2 s) outlasts the longest note |
| MOD4 | 03 LFO | PITCH | OSC SIN, TRIG RETRIG, AMT 04, FREQ 01 | the vibrato itself: one cycle a step, about 5.2 a second. RETRIG so each note's vibrato starts from the same place |

**How it gets there:** a slightly skewed triangle, softly driven and filtered, wobbling slowly and
deeply in pitch, with a vibrato that only appears once a note has been held for two beats, is the
detuned-cassette whistle the plan names.

**Unverified:** (1) **MOD AMT** as a DEST name on 6.6.3 and whether a zero envelope means zero
vibrato (manual p. 25 says a 0–100% scale). Listen: is a quarter note plain and a whole note
vibrating by its end? **Fallback**: MOD3 and MOD4 empty, TBL. TIC `0C` (12 ticks, an eighth, a
row), and in table 07: rows 0–3 empty (two beats), row 4 `PVB 52`, row 5 `HOP 04` (loops rows 4–5
so the vibrato holds), the shape of Faded Polaroid's lead table. (2) The pitch AMT values `03` and `04`: wow
should be clearly wonky but not out of tune; vibrato never wider than a quarter tone. (3) The ADSR
targets by the help line. (4) "A touch of noise": the Wavsynth can't mix noise into a triangle;
the drive and the dust track (09) supply it. If he wants breath in the lead itself, that is a
Macrosynth FLUTED job (Faded Polaroid's), not this one.

### 08 AIR · MACROSYN · track 7 · step 4

The target: a shimmering, breathing cloud of tiny sine grains, the sound of the sky itself; density
rising and falling on a very long LFO.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | ON | it plays F3 and D3 and should follow the song |
| TBL. TIC | 01 | |
| EQ | -- | none (changed by the central agent: at F4/D4 the pad's side low cut at 500 Hz would make the sky mono) |
| SHAPE | 2C GRANULAR CLOUD | short windowed sine grains; the note sets their pitch, COLOR randomizes it, TIMBRE sets density and overlap (manual p. 87) |
| TIMBRE | 50 | middle density; the LFO moves it from sparse to dense |
| COLOR | 30 | a little pitch scatter: a shimmer around the note, not a cluster |
| DEGRADE | 00 | |
| REDUX | 00 | |
| FILTER | LOWPASS | |
| CUTOFF | A0 | soft |
| RES | 00 | |
| AMP | 00 | |
| LIM | CLIP | |
| PAN | 80 | |
| DRY | 88 | behind the pad |
| MFX | 40 | the chorus gives it its width: "wide sky" |
| DEL | 10 | |
| REV | 80 | the largest reverb send in the song: air |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 01 ADSR ENV | VOLUME | AMT FF, ATK CB, DEC 00, SUS FF, REL →6 s | 3.663 s in (notes); on the OFF in row 0B a long fade: set REL by the help line to about 6 s (CB, 3.663 s, is the floor if it won't go higher) |
| MOD2 | 03 LFO | TIMBRE | OSC SIN, TRIG FREE, AMT 30, FREQ FF | density rising and falling once every 255 steps, about 16 bars (49 s): it lands differently in every row |
| MOD3–4 | -- | | | |

**Notes to play:** `F-4` (A rows), `D-4` (B rows): an octave above the plan's F3/D3, the
orchestrator's decision on note 5 below. The move to D re-attacks from the current level (6.6,
changelog), so it shifts without a gap.

**How it gets there:** overlapping sine grains scattered a little around one note, washed in chorus
and reverb, with their density swelling over 16 bars, is a sky that breathes slower than the music.

**Unverified:** (1) the SHAPE number `2C`. (2) Listen: at F4 do the grains shimmer? (3) The REL target.

### 09 DUST · MACROSYN · track 8 · step 4

The target: the crackle of an old set: sparse pops, very quiet, never louder than a whisper.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | OFF | texture: one held note the whole song |
| TBL. TIC | 01 | |
| EQ | -- | |
| SHAPE | 2D PARTICLE NOISE | short decaying "pings" at random; TIMBRE density, COLOR pitch randomness (manual p. 87) |
| TIMBRE | 14 | sparse: a pop every so often, not rain |
| COLOR | C0 | wide pitch scatter: each pop a different click, never a tone |
| DEGRADE | 18 | grit: pings become crackles |
| REDUX | 00 | |
| FILTER | LOWPASS | |
| CUTOFF | D0 | the very top softened: an old speaker |
| RES | 00 | |
| AMP | 00 | |
| LIM | CLIP | |
| PAN | 80 | |
| DRY | 50 | a whisper |
| MFX | 00 | |
| DEL | 00 | |
| REV | 18 | a little: it's in the room, not on the record |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 01 ADSR ENV | VOLUME | AMT FF, ATK C2, DEC 00, SUS FF, REL CB | 2.869 s in, 3.663 s out after the last OFF (notes) |
| MOD2 | 03 LFO | TIMBRE | OSC DRUNK, TRIG FREE, AMT 10, FREQ 40 | density wanders at random (the DRUNK shape, manual p. 28): some stretches almost silent, some busier, like a real set |
| MOD3–4 | -- | | | |

**Note to play:** `C-8`, held from row 00 to row 0B (the plan's "very high").

**Can one track do pops and hiss?** No. A track plays one instrument at a time (manual p. 12), and
PARTICLE NOISE gives pops with silence between them, not a bed. So the hiss is its own instrument,
0A, and needs its own track: see the central-agent notes.

**How it gets there:** sparse, gritty pings at random high pitches, quieter than anything else and
wandering in density, are the crackle of an old radio.

**Unverified:** the SHAPE number `2D`; whether `C-8` is in range (if not, the highest note offered);
listen: is TIMBRE `14` sparse pops or a fizz? Lower it until single pops are heard.

### 0A HISS · MACROSYN · track 1, rows 00–03 and 09–0B · step 4

The target: "a faint bed of noise", the set's hiss.

| Parameter | Value | Why |
|---|---|---|
| TRANSP. | OFF | texture |
| TBL. TIC | 01 | |
| EQ | -- | |
| SHAPE | 29 FILTERED NOISE | white noise through a filter that follows the note (manual p. 87) |
| TIMBRE | 00 | no resonance: hiss, not a whistle |
| COLOR | C0 | mostly the high-pass output: the top of the noise |
| DEGRADE | 00 | |
| REDUX | 00 | |
| FILTER | LOWPASS | |
| CUTOFF | B8 | not bright: an old set's hiss, not tape fizz |
| RES | 00 | |
| AMP | 00 | |
| LIM | CLIP | |
| PAN | 80 | |
| DRY | 30 | barely there |
| MFX | 20 | a little width |
| DEL | 00 | |
| REV | 00 | |

| Slot | Type | DEST | Values | Why |
|---|---|---|---|---|
| MOD1 | 01 ADSR ENV | VOLUME | AMT FF, ATK C2, DEC 00, SUS FF, REL CB | slow in, slow out (notes) |
| MOD2 | 03 LFO | CUTOFF | OSC DRUNK, TRIG FREE, AMT 10, FREQ 40 | the hiss drifts like a radio off the station |
| MOD3–4 | -- | | | |

**Note to play:** `C-7`; higher is thinner.

**How it gets there:** soft, high-passed, slightly dulled white noise at a whisper, drifting, is the
bed under the crackle.

**Unverified:** listen: is DRY `30` audible alone in row 0B, and inaudible under the full mix? That is
the target.

## 3. Effects and the mix (step 10, and the EQs as they arrive)

The send effects are one per song; each instrument's MFX, DEL and REV decide how much of it they
get. From the Mixer view, SHIFT + DOWN opens the effect settings (manual p. 43). The manual names
the parameters but gives no scales, so these are starting points by ear.

**Mix intent (plan):** wide pad and sky; bass and kick mono and centered; bells and lead live in the
delay; one long, dark reverb everything sends a little to; the limiter barely touching; a
headphones record.

**Reverb** (manual p. 44)

| Parameter | Value | Why |
|---|---|---|
| SIZE | F0 | very large: a clear night sky |
| DECAY | D8 | long: held notes and the sky linger several seconds |
| SHIMMER | 00 | none: the glint here is the B natural, not the tail |
| MOD DEPTH | 40 | the tail drifts like everything else |
| MOD FREQ | 20 | slow |
| WIDTH | FF | full stereo |
| INPUT EQ | LOW: LOWCUT about 250 Hz; HIGH: HI.CUT about 3 kHz | dark (the plan's word), and the kick and bass never reach the tail |

**Delay** (manual p. 43)

| Parameter | Value | Why |
|---|---|---|
| TIME L:R | 0C, 0C | a **dotted eighth**, 0.577 s at 78 BPM. The manual: "First digit is in beats, second digit is in fractions of a beat. Ex: 40 is 4 beats long" (p. 43). So TIME is set **in beats, tempo-relative**, not in ticks or steps; if the second digit counts sixteenths of a beat, `0C` is 12/16 = three-quarters of a beat |
| FEEDBACK | 70 | four or five audible repeats: the bells' echoes carry into the empty eighth-note slots, the lead's into its long notes |
| WIDTH | FF | ping-pong across the field |
| REVERB SEND | 50 | the echoes melt into the reverb: far away |
| INPUT EQ | LOW: LOWCUT about 400 Hz; HIGH: HI.CUT about 3.5 kHz | thin, dark repeats: shortwave |

**ModFX** (manual p. 43)

| Parameter | Value | Why |
|---|---|---|
| Type | CHORUS | the tape's flutter and the pad's and sky's width |
| MOD DEPTH | 40 | |
| MOD FREQ | 10 | slow |
| WIDTH | FF | wide: that is its job here |
| REVERB SEND | 20 | |

**Instrument EQs.** In each instrument set EQ to the slot, then EDIT on it (or SHIFT + RIGHT) opens
the EQ editor (manual pp. 23, 39). FREQ in Hz by the help line.

| Slot | Used by | Band | TYPE | FREQ | MODE | Why |
|---|---|---|---|---|---|---|
| 05 | pad 05 | LOW | LOWCUT | about 500 Hz | **SIDE** | the meetups' trick (#32, "particularly for Hypersynth"; notes): below 500 Hz only the stereo difference is cut, so the pad's F3–C4 stays full but mono, and the bass and kick have the center to themselves; above it, WIDTH and chorus stay wide |
| 06 | bells 06, lead 07 | LOW | LOWCUT | about 400 Hz | STEREO | the lead's lowest note is C5 (523 Hz), the bells' G5 (784 Hz): nothing below is theirs |
| 06 | | HIGH | HI.CUT | about 7 kHz | STEREO | the radio's band edge: the bells' highest partials and the lead's drive softened |

**Mixer view** (manual p. 37)

- **Track volumes** and the **MX, DE, RE returns**: leave where the project has them; balance with
  each instrument's DRY. (Track volumes are pre-send since 6.x, changelog, so moving one also moves
  its sends.)
- **Main mix EQ:** flat. Every low-end problem is handled at the source (the kick and bass dry and
  center, the pad's side cut, the reverb's input cut).
- **OTT** `00`. **DJF** `80` (off).
- **LIM** about `10`, raised only until the white line on the MIX meter moves on the loudest rows
  (07 and 08) and nowhere else. **Limiter ATK** as the project has it (near zero, meetup 5.0);
  **REL `00`, AUTO** (100–900 ms, manual p. 41). **SOFT CLIP** off.

**DRY levels, all in one place** (the balance; they assume the velocities in the notes below)

| Inst | DRY | MFX | DEL | REV | PAN |
|---|---|---|---|---|---|
| 00 kick | D0 | 00 | 00 | 00 | 80 |
| 01 rim | 98 | 00 | 00 | 38 | 88 |
| 02 telemetry | 68 | 00 | 18 | 40 | 68 |
| 03 Geiger | 60 | 00 | 00 | 40 | 98 |
| 04 bass | C8 | 00 | 00 | 08 | 80 |
| 05 pad | C0 | 28 | 08 | 70 | 80 (WIDTH E0) |
| 06 bells | 90 | 10 | 58 | 50 | 70 |
| 07 lead | A8 | 18 | 40 | 50 | 90 |
| 08 sky | 88 | 40 | 10 | 80 | 80 |
| 09 dust | 50 | 00 | 00 | 18 | 80 |
| 0A hiss | 30 | 20 | 00 | 00 | 80 |

**Unverified:** (1) **delay `0C` = a dotted eighth** (carried from Low Tide; still unasked): read the
help line on `0C`; if it says something else, find the value that reads 0.75 beats or "3 steps".
(2) Whether the EQ editor shows FREQ in Hz or hex (Low Tide's open question). (3) The reverb's SIZE
and DECAY scales: listen for "long, dark, not a wash": the bells' and rim's tails should be
separable.

## 4. FX commands the parts writer needs

| Command | On | What | Source |
|---|---|---|---|
| `CRD 00` / `CRD 01` | 05 pad | bank change on a note-less row, no re-attack | notes |
| `CUT xx` + `REP 04`/`FC` + `RTO` | 05 pad | the opening and closing sweeps (section 2, 05); REP counts quarters | manual pp. 77–78, 82; 3.0 meetup |
| `OFF` | 04, 05, 07, 08, 09, 0A | starts their ADSR release; each holds until an OFF or the next note | notes; manual p. 79 |
| `COL 00` + `RNL FF` | 02 telemetry | a random byte each hit, around COLOR 80 | notes (COL relative); manual p. 77 |
| `SED xx` | track 2, track 5 | the same random results every pass | manual p. 78 |
| `CHA` | 05 bells, 02/03 ticks | dropouts | manual p. 76 |
| `MTT` | 01 rim, 02/03 ticks | off-grid nudges in eighths of a tick (4 ms at this tempo); negative doesn't work on row 0 | manual p. 79; changelog |
| `RET` | 02 ticks | small rolls; a 2-tick envelope keeps each retrig a separate chirp | manual p. 77 |
| `PSL` | 07 lead | slides into the long notes; ticks | manual p. 78 |
| `THO 00` | 06 bells | jumps the bell table to row 0 (see notes) | manual p. 79 |
| `INS` | track 2 | swap 02 and 03 without a note | manual p. 77 |
| `SNC 00` | 00 kick | only if hits vary (phase reset) | changelog |

## 5. Unverified, all in one place

| What | Written as | Fallback | Report back |
|---|---|---|---|
| Bell HOP row vs TIC 00 | `HOP 00` in row 6's FX1 | `HOP 00` alone on row 7 | How many notes in one cycle: 6, 7 or 8? |
| FM mod routing (bell strike, partial) | MOD2 DEST `MOD1`, op A `1 LEV`; MOD3 DEST `MOD2`, op D `2 LEV` | raise MOD1/MOD2 base a little | Does the clang die in a sixteenth? |
| FM RATIO resolution | `3.50`, `2.76` | `3.50`, `2.50` or `3.00` | What steps does RATIO take? |
| Hypersynth cutoff command, absolute or relative | `CUT 10`, `REP 04`, `RTO 70` | `CUT A0`, `REP 04`, `RTO 70` | What does the default command's help line say? |
| REP's unit and step | `04` = one whole unit a phrase row | `01` if the help line shows whole units | Does row 00's filter finish opening after six bars? |
| SINE ORGAN name and partials | SHAPE SINE ORGAN | SOFT SAW | Does moving CUTOFF change the sound? |
| Kick pitch AMT scale and sign | AMT `60`, falling ~1.5 octaves | above `80` if it rises | Does it fall, and by how much? |
| Wavsynth SIZE on a sine | `20` | `FF` | Which is rounder? |
| MOD AMT as a late-vibrato fade | MOD3 AHD → MOD AMT | a PVB table | Is a quarter note plain and a whole note vibrating? |
| Macrosynth SHAPE numbers `29`–`2E` | Braids order | pick by name | What does SHAPE read at 2B, 2C, 2D, 2E, 29? |
| `COL` on DIGITAL MOD, relative | `COL 00 RNL FF`, COLOR 80 | | Do hits differ? Help line says relative? |
| Delay `0C` = dotted eighth | `0C 0C` | by ear | What does the help line say for `0C`? |
| ADSR targets | 0.004, 0.04, 0.05, 0.08, 0.35, 0.6, 0.8, 1.5, ~6 s | | Which hex gives each? |
| TRIG ENV negative AMT (bass duck, optional) | about 25% negative | by ear | How does a negative AMT read? |
| CHA-skipped trigger and the TIC 00 table | the table stays put | | Does the tune keep its order when thinned? |
| F1 on the JBLs | heard through D's octave | an F2 note on the bass track late in the row | Is the A pedal heard on the speakers? |
| Highest note | `C-8` for the dust | the top note offered | Does C-8 exist? |

## 6. Notes for the central agent

**Things in the plan that fight the sound (flag, decide, don't silently change):**

1. **The bells' "long soft tail" can only ring where CHA leaves a gap.** Track 5 is one voice:
   every new bell cuts the last. In the "full" rows (04–08), with every eighth-note slot played,
   each bell rings 0.38 s; the tail is then the delay's (DEL 58, feedback 70). That is fine, and
   it's the plan's "delay as part of the instrument", but the bells sound most like bells in the
   sparse rows. If the full rows sound like a busy music box, keep CHA thinning even at "full"
   (say 60–75% of slots).
2. **The bell HOP placement decides the polymeter.** If the HOP row consumes a trigger, the cycle
   becomes eight notes, which lines up with 8 and 16 and kills the Music for Airports effect. It
   needs the count check in section 5 on the device before the step-5 page is final.
3. **The cycle's starting point drifts with playback.** A TIC 00 table keeps its position across
   song rows; starting playback from a middle row, or Live mode, starts the tune mid-cycle. Put
   `THO 00` on the first bell of row 01 (and on the first bell after any SED) so the signal always
   arrives as A5 E6 D6. (THO's effect on a TIC 00 instrument table: unverified.)
4. **Hiss needs a track.** One track can't play the pops (09) and the hiss (0A) at once. Track 1 is
   empty in rows 00–03 and 09–0B, which are exactly the rows where a hiss would be heard (in 04–08
   the full mix covers it). Suggestion: hiss on track 1 in those rows, with an OFF at the end of row
   03 (it fades over 3.7 s before the kick in row 04) and a new note in row 09. That changes the
   plan's track layout (track 1 carries a texture), so it's Andrew's call. Without it, the dust is
   pops only, and the reverb tail is the only "bed".
5. **The sky at F3 may murmur rather than shimmer.** Grains of a sine at 175 Hz are soft and low;
   "tiny" grains usually sit higher. If the listen test says murmur, `F-4` / `D-4` (an octave up) is
   the fix; it adds no new pitch (F is the pad's root, D the B section's bass), though F4 sits a
   whole step under the pad's G4. A register change, so a flag.
6. **The lead's last B5 in row 09 "fades".** The ADSR release is 0.6 s; an OFF gives a short tail, not
   a fade. Options: a slow volume REP on the lead (`VOL` and `REP FF` across the held note: VOL is
   "offset the instrument volume", manual p. 82), or let the delay and reverb carry it after a
   normal OFF. Either is a parts choice.

**What the parts writer must know:**

- **Notes:** kick `C-2`; rim `D-6`; telemetry `F-7`, `G-7`, `A-7` (vary); Geiger `C-6`–`C-7`; bass as the plan
  (F-1, D-2, A#1, C-2); pad one `F-3`, banks by `CRD`; **bells always `G-5`** (the table picks the
  pitch); lead as written; sky `F-4` / `D-4`; dust `C-8` held all song; hiss `C-7`.
- **OFFs:** the bass, pad, lead, sky, dust and hiss all hold until an OFF or a new note. The pad's
  OFF in row 0A releases over 3.7 s; the sky's in row 0B over about 6 s; the dust's at the very end.
  Put the bass's last OFF after its "last F, held" (0.8 s release).
- **The kick and rim die by themselves** (no OFF). The kick's tail is 0.35 s, the rim's 0.22 s: the
  kick on the "and" of 2 and the rim on 3 are two rows apart (0.38 s), so the kick has finished
  when the rim cuts it.
- **Velocities the DRY levels assume:** kick 60–70; rim 40–58; ticks 20–50 (random is fine);
  bass 50–60 (the restrikes 40); pad 70; bells 30–60; lead 50–60; sky 60; dust and hiss 60. Louder
  than that and the headphones balance goes.
- **Wow periods differ on purpose:** bass 2 bars, pad 1.5 bars, bells 2 bars, lead 10 steps, pad
  filter 7 bars, sky density about 16 bars. Nothing lines up with the 8-bar row.
- **The bass duck (04 MOD4) is optional** and arrives with the kick at step 7. The pad has a free
  slot for the same if the mix wants it.
- **This sheet is not yet in `tools/songs/instruments.py`**; whoever builds the pages adds it there in
  the shape Overpass uses (`ops` for 04 and 06, `banks` for 05, the table for 06, `mix`).
