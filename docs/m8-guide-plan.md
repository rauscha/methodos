# M8 guide: plan

## Revision 6, 2026-12-11: song 4, Polar Orbit

DRAFT until he reviews it. At his request ("a chill ambient track, gradually building, purely on
M8, no sampling") a relay planned the song (`docs/m8-song4-plan.md`), designed the voices and wrote
the parts (`docs/songs/polar-orbit-*.md`, generated from `tools/songs/po.py` and
`tools/songs/instruments.py`), and built **Polar Orbit**: steps 1-10 (`polar-orbit-1` to `-10`),
78 BPM in F, no Sampler. A stacked-fifths Hypersynth pad renamed by an FM bass, GRANULAR CLOUD
and PARTICLE NOISE textures, an FM bell whose TIC 00 table plays a seven-note tune against six
rings a bar, DIGITAL MOD ticks with RNL, a sine-and-noise kick and rim, a Wavsynth whistle lead,
an additive build that ends with `HOP FF`, and Live mode. Spec by `tools/m8_polar_orbit.py`.
Seven new patch cards: Sky pad, Ground bass, Air and dust, Signal bell, Telemetry ticks, Drums
from scratch, Whistle lead. Two decisions the orchestrating session made: the counter-line enters
on beat 3 so the theme's last note holds over the bar line, and the song stops after row 0B
instead of looping. Open choices (the hiss on track 1, the B section's F-over-E rub, row 08's G6
ending) are in `.choice` boxes.

**The kit** (`site/guides/m8/kit/m8kit.js`) now steps a TIC 00 table one row per note that
plays: a note CHA skips doesn't move it, `THO 0X` jumps it, a row holding only a HOP is passed
through, and a HOP that shares a row with a note acts after that note. The table mirror follows
the rows really played. `SED` seeds a track's chances, so they repeat after it. An FX-only row
keeps the note really sounding. Overpass's stab table (TIC 00, step 7 on) now cycles its
velocities in the demo, as its page describes; the other songs' specs and models are unchanged.

**Unverified on the device**, flagged on the pages: TIC 00 with a shared HOP (seven rings a
cycle), THO and CHA on a TIC 00 table, REP's quarter steps and the cutoff command, VOL fades,
`HOP FF` ending the song, Live mode's behavior after a cued chain, and whether rows after a SED
stay seeded (the manual's wording says they do, which would make the parts sheet's "not seeded"
rows repeat too).

## Revision 5, 2026-10-29: songs 2 and 3, and the book edition

DRAFT until he reviews it. At his request a relay of agents planned (`docs/m8-songs-plan.md`),
wrote the parts and the instrument settings (`docs/songs/`, generated from `tools/songs/`), and
built **Faded Polaroid** (steps 1-10, his session's chords, arp and bass kept, a flute lead, a
B section with a borrowed Gm9, a resampled "memory") and **Overpass** (steps 1-10, 124 BPM 2-step:
FM chord rendered to stabs and replayed as chord memory, sliced drums, a TIC 00 table, FM sub,
his hummed voice). Five new patch cards; Glass keys (MOD1 00, operator rows) and Field loop
updated. Open choices pending his answers are in `.choice` boxes. The guide also reads as an
EPUB (`epub.json`; `app-only`/`book-only`).

## Revision 4, 2026-10-25: his device findings, the whole song built

DRAFT until he reviews it. Andrew tried steps 1 to 3 on his M8 (6.6.3) on a plane and asked for
the whole guide.

**His findings, now in the pages and the kit:** ADSR times are seconds (ATK 60 = "0.200
SECONDS"), AHD times are ticks (ATK 10 = "2 STEPS 4 TICKS"), LFO FREQ is a length (80 = "8
PHRASES"; higher is slower, 10 = one phrase). The CHORD row is `bank ▸ six slots` with a keyboard
under it; `OPTION+EDIT` removes a slot. The chord-bank command is `CRD`, and on a row with no note
it changes the chord with no re-attack. SUBOSC 80 and SHIFT 80 are the defaults (80 = no sub).
Close voicings buzzed. Dirtywave's meetups (`docs/sources/m8-meetups/`, not in git) add: SWARM 80
is about a fifth up and down, FF an octave (so the old SWARM 30 was most of the buzz; now 08);
ADSR time / AHD ticks confirmed; trig envelope SRC above 7F = tracks; the side-mode low cut for
wide Hypersynth pads.

**The voicing change.** The pad holds one D-3 for the whole loop; phrases 31 to 35 carry only
`CRD 01`–`05`. Six open banks, intervals above D-3, five voices each, no adjacent seconds, F3 to
E5: 00 Dm9 `03 0A 0E 13 18`, 01 Dm9 top E `… 1A`, 02 B♭maj9 `03 0A 0F 13 18`, 03 Gm9
`03 08 0F 13 18`, 04 A7sus4♭9 `02 08 0E 11 18`, 05 A7♭9 `02 08 0E 11 17`. Banks 04/05 keep five
voices (E3 B♭3 E4 G4 + top) rather than the four first proposed, so the dominant doesn't thin and
bar 8 → 1 is four voices up a step with E4 held. Top voice D, E, D, D, D, C♯ → D kept.
Roots (inst 02) made quieter and darker (TIMBRE 00, COLOR 10, CUTOFF 50, DRY 80, REV 00) with an
ADSR (0.5 s / 1.0 s) and the pad's eight-bar LFO at AMT 20, at his request.

**Built.** Steps 4 to 10 (bass by TSP + PSL; drums on T1 kick+snare and T6 hats with groove 01
07/05; the duck as a trig envelope SRC 06; the hand-written bell arp with CHA; field-recording
texture; a seven-row arrangement with an OFF-led rest chain FE, an outro chain, and track 8 moving
the DJ filter with DJC; the mix with the side-mode low cut and the limiter). Techniques: Tables
(a table arp, TBL for a second chord quality) and Sampling. Cards updated to match (Tide pad,
Roots, drum kit, struck bell, field loop). The song spec is generated by `tools/m8_low_tide.py`.

**Kit.** Note-less FX rows hold the note and change it in place (CRD); OFF; chain TSP; grooves
(GRV) with fractional timing; tables (N, V, HOP 0Y, TBL) expanded into events; ADSR `sec`
targets; trig envelopes (the duck) fired by silent instruments too; DJC on a master filter; CHA;
PSL glides; SWARM ≈ ±700 cents at 80; SUBOSC off at 80; `"demo": false` instruments drawn but
silent; new `<m8-song>` and `<m8-table>` mirrors; song rows with `until` so step 9 can rewrite
row 00. Mute buttons only for tracks the demo can sound.

**Still unverified (each a dashed box with one ask):** the ATK/REL hex for 2.86 s / 5.71 s; the
SWARM he likes; intervals above 0C entering; whether the two FREE tides line up; TSP FC = −4;
whether the kick decays by itself; the negative trig AMT's hex; delay TIME 0C = dotted eighth;
how a recording stops; C-4 = a sample's own pitch; EQ FREQ shown in Hz or hex; whether a table's
HOP row takes time; whether TBL resets on the next trigger; SLICE's values.

**Revision 3, 2026-10-23. Approved by Andrew** ("yes this sounds good"), with these changes
from his answers: pages are text first, with panels only where they help; 84 BPM in D minor
stands; samples are the factory sets plus a couple of Red Means Recording bundles; the trip has
started (no computer, the M8 is with him). **Slice 1 is built:** "How these pages work", Low
Tide steps 1 to 3, the Tide pad card.

### His note, 2026-10-24 (after slice 1)

> "We're supposed to have a list/storage of instruments in 'card' form I can page through."

The **Patch cards** section exists, but it holds one card (the Tide pad). Planned and not yet
built: a card for every instrument in each song (Song 1: pad, bass, drum kit, arp, texture), plus
other good example instruments. "Page through" means moving card to card. The app's next and
previous links already step through the pages of one section, so filling the section may be
enough; check on the Pixel before planning any app change. This comes after fix plan D in
`docs/review-2026-10-23.md`.

**Built 2026-10-24, at his request ("next up - m8 instrument cards").** Ten cards in one
`cards` section, so next/previous pages through all of them: Tide pad and Roots (Low Tide);
Polaroid chords, Polaroid arp, Velvet bass (his Faded Polaroid session; the chords card uses
his photo of instrument 10 and his COL test, the other two the chat's recipes with CHO→MFX and
PAN→80); then Struck bell (candidate for Low Tide's arp), No-sample drum kit (Low Tide's planned
beat), Acid bass, Glass keys (FM; Glass Garden's second chance), Field recording loop (Low
Tide's texture). Each card has its own mini spec in `patches/<id>.json`, so Play plays that
card's phrase; non-Hypersynth instruments sound on the plain stand-in. `<m8-player silent>`
(new in the kit) loads the spec with no Play, for the drums and the recording. Every value not
from his device sits under an Unverified box with one ask. Low Tide's bass, drums, arp and
texture steps are still unwritten; when they are, they should use these cards' values or
update the cards.

### Changes in revision 3

- **The arp is written by hand** (step 7), not made with the ARP command. ARP is a fast
  three-note figure with fixed intervals (manual, Sequencer FX), so it can't follow chords.
  The method is his Faded Polaroid one: eighth notes on even rows, moving through the chord's
  extensions rather than up a triad. CHA (chance) adds the dropouts.
- **Step order:** step 2 is the pad sound on one held chord (swell and LFO included), step 3
  is the chords. Shaping a pad is easier on one chord.
- **Rootless voicings, his way:** the pad plays upper structures over a roots track, as in
  Faded Polaroid. Four Hypersynth banks cover six chords (bank 01 is Dm7 over D and B♭maj9 over
  B♭). Base CHORD 00 with every target above it makes the bank command's relative-or-absolute
  question moot, the same trick as his COLOR 80.
- **Screen labels from his 6.6.3 photos:** the mixer row is DRY, MFX, DEL, REV (not CHO), and
  PAN 80 is center.
- **No SCALE on Low Tide:** the C♯ in bar 8 isn't in D minor and would be quantized away.
- **Song 2 candidate: Faded Polaroid**, the song he started with ChatGPT (kept on tikiserv in `docs/sources/`, not in git).
  It already has a hand-written arp, a Paraphonic chord patch with on-device COL findings, and a
  bass. Its patch values need re-checking (the chat used CHO and PAN 00).

Revision 2 follows unchanged below, apart from the arp row.

---

**Revision 2, 2026-10-23.** Written by a Claude session. Revision 1 was built from
Andrew's brief and two screenshots of oto-style visualizers. This revision folds in his answers:
firmware 6.6.3, which views he wants, audio may live in the repo, no computer on his coming trip,
and Song 1 is slow, lush trip-hop / lo-fi / ambient. Still a draft until he has read it.

**Sources.** The operation manual on disk is v6.5.2
(`~/music-library/manuals/md/dirtywave-m8-operation-manual.md`); Dirtywave has not published a
newer one. His unit runs **6.6.3**, so the firmware changelog
(`github.com/Dirtywave/M8Firmware`, `changelog.txt`) covers the gap. Every instruction that
reaches a page is checked against both, then tried on his unit. He has the M8 on the trip, so
on-device checks can still happen there; only recording and file dumps can't.

## What 6.6 changes for this guide

From the changelog, 6.6.0 to 6.6.3 F. Only the items that touch the guide:

- **Hypersynth: new SHAPE parameter** (6.6.0): saw, soft saw, dark saw, square soft, triangle,
  sine, sine 3x, sine fb, sine fold, sine ring, sine half, sine organ. The 6.5.2 manual
  describes Hypersynth as saws only. This matters most for pads: soft and dark saws and the sine
  family are where the lush sounds are.
- **ADSR:** retriggering the same instrument now resumes the attack from the current level
  (6.6.0), so long-attack pads swell smoothly instead of clicking back to zero.
- **ARP** no longer stops on note OFF when the instrument uses ADSR (6.6.3).
- **ModFX: comb filter type** (6.6.0).
- **EQ view now shows a spectrum** (6.6.0, left and right since 6.6.2), so the mix step can say
  "look at the EQ view" on the device itself.
- Table fixes: decay commands at TICFF (6.6.3), RTO (6.6.3 F).

## What he wants to see

His words: several threads of information at once. He thinks in staff notation, so a piano roll
is closer to how he reads than the tracker's hex columns. That calls for a page that's a live
dashboard: three or four panels stacked as in the reel, all driven by one transport, each
showing one thread.

| Panel | Shows | What it explains on the M8 |
|---|---|---|
| **Roll + chord lane** (the main view) | Piano roll of every track, chord names in a lane above it, the top voice drawn as a connected line, sounding notes as text | What the phrases add up to, read like a score |
| **Progression strip** | The chords as a row of boxes with Roman numerals. The current box is filled dark, the next is outlined, and each move is labeled ("down a third", "V pulls home") | Where the harmony is going, and why it wants to go there |
| **Drum grid** | 16 steps per lane. The mark shape gives the drum (disc kick, square snare, cross hat), size gives velocity, and a sideways nudge shows swing, with the groove's tick values printed | A phrase of drums, and what a groove of 07/05 actually does |
| **Filter over time** | Cutoff as a curve across the bars with a playhead, plus the filter's response curve drawn over a live spectrum | An LFO or envelope on CUTOFF: the "evolving" in an evolving synth |
| **Envelope** | The AHD or ADSR shape (ticks converted to time at the song tempo), a dot riding it on each note, and the note's gate drawn underneath, so you see release start at OFF | Why an ADSR needs an OFF to release (manual, Modulation Types) and what attack does to a pad |
| **Loop ring** | A looping part (bassline, arp, table) as a circle; notes are labeled arcs and a hand sweeps round | That a two-bar bassline or a table *is* a loop |
| **Tracker mirror** | The phrase or table as the M8 draws it: rows 0 to F, columns N, V, I and FX ×3. Rows this step adds carry the word "new" and a bar in the margin | Exactly what to type |

Each page shows only the panels its step needs, at most four, plus the tracker mirror.

**Color.** One ink per panel, with luminance for state (dark sounding now, mid already sounded,
light coming up). Tracks are separated by lane or ring and labeled directly, then by mark shape
and line style. Readouts in words. Okabe–Ito tints may sit on top, never alone. The reel's
kick/snare/hat lines differ by hue only; none of that carries over.

**Staff.** If a melody line ever reads better on a staff, Parallax already has a Bravura staff
renderer to borrow. Not planned for now; the roll comes first.

## Where the sound comes from

He can't record M8 renders on the trip, so the pages play the song **live in the browser from
the same song spec the panels draw**. The picture and the sound then come from one source, the
filter panel shows the cutoff that is actually sounding, and he can mute a track or loop one step.

| M8 instrument | Browser stand-in | How close |
|---|---|---|
| Macrosynth | Parallax's macro-oscillator worklet (`braids.wasm`), the open-source firmware the M8's Macrosynth descends from | Close: same family of algorithms |
| Hypersynth | Six intervals, each a pair of detuned oscillators (swarm), stereo spread (width), and a square sub one or two octaves down, as the manual describes it. Shapes approximated | Fair: same structure, different filter and character |
| Wavsynth, FM | Web Audio oscillators and a 4-op FM voice | Rough |
| Sampler | Small CC0 drum and texture samples, a few hundred KB in the repo | Different samples, same idea |
| Mixer FX | Convolution reverb, a delay, a chorus | Rough |

Transport and voices use **Tone.js**, pinned and vendored into the kit so it works offline.
Parallax's worklets are copied in with their MIT notices intact, and the guide follows the
Parallax trademark rule: factual attribution only, never branding.

Every page with sound says it plainly: "demo sound, made in the browser; your M8 will sound
richer." When he's home, a recording from his unit can go next to each step as an A/B toggle.

Why not Strudel or Sonic Pi: both would mean writing the song a second time in another language,
so the panels and the sound would come from different sources. Sonic Pi also needs a computer
to render, and Strudel is AGPL, which is awkward to vendor into a site that may go public.

Size is a non-issue: there are no per-step audio files, and the samples and engine come to a
few MB.

## The kit (unchanged in shape)

```
site/guides/m8/
  guide.json
  pages/              the artifacts
  kit/                panels + browser engine (one shared script), vendored Tone.js, worklets
  songs/<song>.json   song specs: tempo, groove, scale, instruments, chains, phrases, steps
  samples/            CC0 drums and textures
  AUTHORING.md        the prompt pack
```

A page declares its panels: `<m8-roll spec="../songs/low-tide.json" step="4" tracks="pad,bass">`.
Methodos itself needs one subject-neutral change: "Save for offline" also caches a guide's
non-page files. That matters on a trip.

## Song 1: "Low Tide" (working title; his to rename)

The kind of help he asked for is the kind in `music/songs/for-ismely/notes.md`: say why the
harmony works, count the rhythm in pulses, tie each patch setting to musical time (that song's
filter bloom was set to one bar), and end each step with something to listen for. Song 1 does
the same, aimed at what he hasn't done much of: pads and sounds that evolve.

**Feel.** 84 BPM. D minor. Swing 07/05 on drums and bass (the manual's common swing setting);
pads stay straight, so they float over the groove.

**Harmony.** An 8-bar loop, two bars per chord, so each chord has time to bloom:

| Bars | 1–2 | 3–4 | 5–6 | 7 | 8 |
|---|---|---|---|---|---|
| Chord | Dm9 | B♭maj7 | Gm9 | A7sus4 | A7♭9 |
| Function | i | ♭VI | iv | V (suspended) | V |
| Top voice | D, then E in bar 2 | D | D | D | C♯ |

- **i to ♭VI** is the move behind a lot of trip-hop and ambient. Dm and B♭maj7 share D, F
  and A, so the pad barely moves while the bass drops a major third. The floor shifts and the
  room stays put.
- **iv** darkens it. Gm9 still holds D, F and A.
- **V** is where the tension comes from. A7sus4 keeps the D on top. In bar 8 that D falls to C♯,
  the only C♯ in the loop and its one bright note, which pulls back home to D. The ♭9 (B♭) is
  the color of the ♭VI chord coming back.
- **The top voice orbits one note.** D, E, D, D, D, C♯, then home to D. The chords change
  underneath a held D. The roll draws this line, so he can see a pedal tone at work.

**Parts, in the order the walkthrough builds them:**

| Track | Part | Instrument | What makes it lush or alive |
|---|---|---|---|
| 1 | Drums | Sampler: kick, rim or snare, hats | Kick on 1 and the "and" of 3; snare on 2 and 4; swung 8th hats with velocity accents; one ghost snare at the end of the bar |
| 2 | Bass | Macrosynth, a round model | Two-bar figure per chord: root held, octave ghost on the "and" of 2, fifth on 4; slides into the next root. The loop ring shows it. |
| 3 | Pad | Hypersynth, soft or dark saw (new in 6.6) | Slow attack (about a bar) and long release on ADSR. An LFO on cutoff over 8 bars (FREQ is in steps, so 128 steps), which is the "evolving". A trig envelope from track 1 ducks the pad on each kick, the trip-hop breathing. Generous reverb. |
| 4 | Arp | Macrosynth bell-like model | Written by hand on even rows through each chord's upper notes (revision 3; ARP can't follow chords). CHA (chance) lets notes drop out so it never repeats exactly. Dotted-8th delay. |
| 5 | Texture | Sampler | A sound he records **on the trip** with the M8's own mic (rain, a café, a train), looped low under everything. This is the sampling tutorial's first step, and it needs no computer. |

**Walkthrough steps** (one page each):

1. Set up the song: tempo, the D minor scale, the swing groove.
2. The pad: the eight bars of chords.
3. Make it breathe: the attack and release, then the LFO on cutoff.
4. The bassline.
5. Drums and swing.
6. The duck: a trig envelope from the kick to the pad.
7. The arp: written by hand, then chance and delay.
8. Texture: record a sound where you are.
9. Arrange in the song view: intro (pad and texture), bass enters, drums enter, the arp, a
   breakdown with the filter closing, the full loop, outro.
10. Mix: EQ (with the device's own spectrum), reverb sends, the limiter.

**Open on-device checks** before the pages are final, marked **UNVERIFIED** until he's tried them:

- How Hypersynth's 16 chord banks change from bar to bar. The safe route is one instrument per
  chord, switched in the I column. If there's a command or setting that changes the bank, it
  would be neater.
- Whether Hypersynth's intervals follow the song scale, since its SCALE parameter suggests
  they might.
- Which Macrosynth models give the round bass and the bell, and what their 6.6 names are.
- What drum and texture samples are on his SD card.

**Patch cards from Song 1:** the pad, the bass, the drum kit, the arp, the texture.

## The rest of the guide

Unchanged from revision 1, except that every page plays from the browser engine:

- **Start here:** how to use the guide; the M8 in one page (song, chain, phrase, instrument,
  table).
- **Techniques: Tables:** what a table is (16 rows at its own tic rate, which the loop ring
  shows as a second ring spinning at its own speed inside the phrase ring); the N column as an
  arpeggio; the V column as a volume shape; FX columns; TIC modes and HOP; the 128 shared tables
  and TBL. Song 1's arp gets a table version here, as the contrast to ARP.
- **Techniques: Sampling:** load and the pitch limit; start, loop, slices; recording on the M8;
  resampling a track; his Zoom M4 route for heavy pitch-down.
- **Patch cards:** one per instrument, with type, parameters as the screen shows them, mods,
  table, a playable phrase, and the panels that suit it (filter and envelope for most).
- **Songs 2 and 3:** later, chosen to cover what Song 1 doesn't (FM, table-driven chords,
  sample-built).

## First slice, before the trip

The goal is something he can work through on the trip, with the M8 in his hands, the Pixel
beside it, and the guide saved for offline.

- The kit: tracker mirror, roll with chord lane, progression strip, envelope, filter over time.
- The browser engine with the pad voice only.
- Song 1, steps 1 to 3 (setup, the pad chords, making it breathe), plus the pad's patch card.
- The Methodos change to "Save for offline", so it all works with no signal.

*What it answers:* do the panels help him hear why the progression works and what the LFO is
doing, while he builds the same thing on the device? His reaction decides slice 2 (bass, drums,
the duck, the remaining panels) and whether the layout changes.

The tailnet URL works anywhere the Pixel has internet; saving for offline covers flights.

## Open questions (his)

1. **When does the trip start?** That sets how much of slice 1 can be ready.
2. **The arps he mentioned.** The `music` repo's for-ismely notes have the triplet stabs, the
   chord rotation and the filter bloom, but no arp work. If the arps were in a claude.ai chat
   or on another machine, a pointer would let Song 1 build on them.
3. **Is D minor at 84 BPM the right mood**, or does he want slower and more ambient (70) or
   more head-nod (90)?
4. **Samples on his SD card:** factory packs or his own? It decides how the drum steps name
   their sounds.
