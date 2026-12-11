# M8 guide: Song 4, Polar Orbit, the plan

**DRAFT, 2026-12-11.** Written by a Claude session as the first of a relay (this plan, then the
voices, then a central pass that writes the parts and checks the whole, then the pages). Andrew
asked for it ("a chill ambient track, gradually building, purely on M8, no sampling. Boards of
Canada, chiller Autechre, maybe even modern lo-fi ambient stuff") and has not reviewed it. It sets
the musical ideas and what the song teaches; it gives no parameter values. Where it leans on
something the sources don't settle, it says so.

Sources: `docs/m8-guide-plan.md` (rev 5), `docs/m8-songs-plan.md` (the format this follows), the
three songs' specs and patch cards, `~/repos/music/rig/m8-notes.md` (his device findings, which win),
the manual (6.5.2) and changelog (6.6.3) in `~/music-library/manuals/md/`, the meetup digest.

## Why this song

Low Tide, Faded Polaroid and Overpass taught the Hypersynth pad and CRD, ADSR/LFO, TSP and PSL,
grooves, the trig-envelope duck, CHA, DJC, Macrosynth paraphonic chords and relative COL, Wavsynth
shaping, the BLOWN model, a time-based table, Sampler drums, NTH, resampling, FM keys and FM bass,
a TIC 00 table, slicing, RET, the reverb freeze and shimmer, and the Macrosynth KICK, SNARE,
CYMBAL and STRUCK BELL models.

Song 4 is the first with **no Sampler at all**: every sound, texture included, is synthesized on
the M8. Its identity is **slow and generative**: loops of different lengths drifting against each
other, controlled randomness, and a build that adds one layer at a time and can be performed in
Live mode. New techniques:

| Technique | Where it lives in the song |
|---|---|
| **Polymeter**: a pitch cycle that doesn't match the bar | the signal bells: a 7-row TIC 00 table picks each note |
| **Controlled randomness**: RND/RNL, CHA in a phrase, SED to make it repeatable | the bells' dropouts, the telemetry ticks |
| **Micro-timing**: MTT and DEL, off-grid hits | the ticks and the beat, the "chill Autechre" feel |
| **Drums from scratch**: a kick from a sine and a pitch envelope, a snare from noise | track 1 (Low Tide used the 808 models) |
| **Textures from nothing**: GRANULAR CLOUD and PARTICLE NOISE | the sky (track 7) and the dust (track 8) |
| **The DIGITAL MOD model** (telecom signal synthesis) | the telemetry ticks |
| **One chord re-lit by the bass** | the B section: the pad doesn't move, the bass names the chord |
| **REP / RTO**: a slow sweep written into a phrase, no LFO | the opening filter, the build |
| **Live mode**: cueing tracks one by one | performing the build (step 10) |

## Polar Orbit

- **Tempo:** 78 BPM. Eight bars = about 24.6 s.
- **Key:** F. The A section is **F Lydian** (B natural); the B section is plain F major (B♭).
- **Feel:** straight sixteenths on a grid, nudged off it on purpose (MTT) on the ticks and the
  snare. No groove table needed; if the parts writer wants a lilt, a light one on track 2 only.
- **Length:** twelve song rows of eight bars, about 4:55.

**Mood.** A weather satellite crossing the sky on a clear night. You stand in a field with an old
radio. First only the air and the hiss of the set. Then, faintly, the satellite's beeps as it
clears the horizon; its data ticking in; the signal strengthening until it's directly overhead and
everything is there at once, warm and a little wobbly; then it sinks toward the other horizon and
the sounds drop out one by one, until the hiss is all that's left. Calm, curious, a little
nostalgic. Nothing dramatic; the drama is that it arrives at all.

**References for the feel:** Boards of Canada, *Geogaddi* and *Music Has the Right to Children*
("Olson", "Kaini Industries": warm detuned chords, everything on a slow wow); Autechre, *Amber*
("Nine", "Montreal": soft machine rhythm, unhurried, small clicks that never quite repeat); Brian
Eno, *Music for Airports* (loops of different lengths that line up differently each time); modern
lo-fi ambient (dust, hiss and soft drums as part of the music, not decoration).

The arc is the satellite's **pass**: rising, overhead, setting.

### Form and arrangement

Rows are eight bars. A = the Lydian loop (pad breathing, bass still); B = the pass (pad still, bass
moving).

| Row | Section | Kick+snare (T1) | Ticks (T2) | Bass (T3) | Pad (T4) | Bells (T5) | Lead (T6) | Sky (T7) | Dust (T8) |
|---|---|---|---|---|---|---|---|---|---|
| 00 | Horizon | | | | A, **filter closed, opening (REP)** | | | **on** | **on** |
| 01 | Signal found | | | | A | **sparse** (low CHA) | | on | on |
| 02 | The ground | | | **F pedal** | A | sparse | | on | on |
| 03 | Data | | **sparse** | F pedal | A | fuller | | on | on |
| 04 | Pulse | **kick only**, soft | on | F pedal | A | full | | on | on |
| 05 | The theme | kick | on | F pedal | A | full | **theme** | on | on |
| 06 | Overhead: the pass | kick + **snare** | on | **B line** | **frozen stack** | full | **counter-line** | moves to D | on |
| 07 | Zenith | kick + snare | full | F pedal | A | full | theme, **varied** | on | on |
| 08 | The pass again | kick + snare | full | B line | frozen | full | counter-line, **up an octave** | D | on |
| 09 | Losing signal | | thinning (CHA down) | F pedal | A | thinning | theme, **first half only** | on | on |
| 0A | Setting | | | last F, held | A, **filter closing (REP)**, then OFF | **last few notes** | | on | on |
| 0B | Hiss | | | | | | | fading | **alone**, then OFF |

The build is strictly additive until row 06; after the peak (07–08) parts leave in roughly the
order they came. The parts writer may repeat a row (01–03 especially) to make the arrival slower.

### Harmony: one stack of fifths, two ways to move it

**The idea (what I found noodling).** Five notes stacked mostly in fifths, **F3 C4 G4 A4 E5**,
sound complete over several different bass notes, so the pad can hold one shape while the bass
re-names it:

| Bass | The same five notes over it read as | Mood |
|---|---|---|
| F | Fmaj9 (F A C E G) | open, bright, home |
| D | Dm11 (D F A C E G) | the same light, sadder |
| B♭ | B♭maj13♯11 (B♭ D F A C E G; E is the ♯11) | the dreamiest; the Lydian glow of B♭ |
| C | C6 with an added fourth (C E G A, and F as a sus) | floating, a soft dominant that doesn't push |

Neighboring voices are three perfect fifths (F–C, C–G, A–E) and one major second (G4–A4), high
enough to shimmer instead of buzz. Low Tide's note on detuned saws ("close seconds beat") is why the
pad uses the gentler 6.6 SINE shapes and a small SWARM, and why there's only one second.

**A section: the sky breathes, the ground holds.** The bass holds F. The pad alternates two banks,
two bars each: Fmaj9, then the Lydian II over the F pedal (G/F):

| Bars | Chord | Bass | Pad (sounding) | Hypersynth bank (intervals above F-3) |
|---|---|---|---|---|
| 1–2 | Fmaj9 | F | F3 C4 G4 A4 E5 | `00 07 0E 10 17` |
| 3–4 | G/F (F Lydian) | F | F3 **B3** G4 A4 **D5** | `00 06 0E 10 15` |
| 5–6 | Fmaj9 | F | F3 C4 G4 A4 E5 | as bars 1–2 |
| 7–8 | G/F | F | F3 B3 G4 A4 D5 | as bars 3–4 |

Only two voices move: C4 sinks a half step to B3 and E5 sinks a whole step to D5, then they rise
back. F, G and A never move. The B natural over F is the Lydian ♯4, the "glint" of the song. The
pad holds one F-3 and changes bank with `CRD` on note-less rows (his finding: no re-attack).

**B section: the sky holds, the ground moves.** The pad freezes on the Fmaj9 stack (bank `00 07
0E 10 17` over F-3, unchanged); the bass walks, two bars a note:

| Bars | Bass | Chord heard | Roman (in F) |
|---|---|---|---|
| 1–2 | D | Dm11 | vi |
| 3–4 | B♭ | B♭maj13♯11 | IV |
| 5–6 | F | Fmaj9 | I |
| 7–8 | C | C6 (add 4) | V, softened |

D–B♭–F–C is the most familiar loop in pop (vi–IV–I–V); under a chord that never moves it stops
sounding like pop and starts sounding like a slow camera pan. The B natural of the A section is
gone in B (the pad simply isn't on the G/F bank), so the move from A to B is also a **mode change,
Lydian to major**, done by doing less. Bar 8's C under the stack has no B in it, so there is no leading tone: it leans back to
the A section's F instead of pulling there, and nothing resolves hard.

Bass registers: F1 for the A pedal (with a soft F2 octave allowed late in the row); B line
D2, B♭1, F1, C2. **Unverified:** whether F1 on the chosen bass voice is felt on his speakers or
needs F2 doubled. The parts writer chooses; the voices agent should say which reads better.

### Themes

**The signal (bells, track 5): a 7-note cycle in a 5-note set.** Every bell pitch comes from
**D E F G A**, which fits every chord in the song (over G/F and B♭ the E and D become color tones,
never a clash). The bell instrument's own table runs **TIC 00**: one row per trigger. Seven rows
hold seven transposes, a fixed melodic cycle, for example (sounding):

`A5  E6  D6  A5  G5  D6  F6`, then a HOP back to the top.

The phrase only says **when** to ring (eighth-note slots, with CHA dropping some); the table says
**which** note. Seven pitches against rhythms of 8 and 16 means the melody lands differently on
the bar every time round, the Music for Airports trick. Because a skipped trigger doesn't advance
the table, the order of the notes never changes even when CHA thins them: it always sounds like the
same tune, with a randomized rhythm. **SED** at the start of a chain makes the "random" dropouts
repeat exactly; leaving it out makes every pass different. The step teaches both.

**The theme (lead, track 6), A section, eight bars, slow.** Written C5–B5. Quarter note = a beat;
16 rows a bar.

| Bar | Chord | Notes and rhythm | Rows |
|---|---|---|---|
| 1 | Fmaj9 | A5 half, G5 quarter, E5 quarter | 0: A5, 8: G5, C: E5 |
| 2 | Fmaj9 | E5 whole (tied) | (held) |
| 3 | G/F | D5 half, **B5** half (tied →) | 0: D5, 8: B5 |
| 4 | G/F | → B5 half, A5 half | 8: A5 |
| 5 | Fmaj9 | A5 half, G5 quarter, E5 quarter | 0: A5, 8: G5, C: E5 |
| 6 | Fmaj9 | C5 whole | 0: C5 |
| 7 | G/F | D5 half, G5 half | 0: D5, 8: G5 |
| 8 | G/F | A5 whole (held over the bar line into the next row) | 0: A5 |

- **Character:** a falling three-note sigh (A G E), answered by a leap of a sixth up to the Lydian
  B5, held long. The B is the one note in the song that belongs only to the A section. The second
  half answers lower (down to C5) and ends rising, D G A, unresolved; A over G/F is the ninth, and
  when the next row's Fmaj9 arrives under the held A it becomes the third, so it resolves by the
  harmony moving under it, not by the melody moving.
- Every note is a chord tone or a ninth of its bar. Slides (PSL) into the long notes (the B5 and
  the closing A5); vibrato that arrives late.
- **Varies:** row 07 adds a turn (B5 A5 B5) before the long B and lets the ending climb D G A **C6**;
  row 09 plays bars 1–4 only and stops on the long B5, which then fades.

**The counter-line (lead, B section).** Long notes, one per bar, following the bass from above:

| Bar | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Bass | D | D | B♭ | B♭ | F | F | C | C |
| Lead | F5 | E5 | D5 | **E5** | C5 | D5 | G5 | G5 |

E5 over B♭ in bar 4 is the ♯11, the sweetest note in the B section. G5 in bars 7–8 steps up a tone
into the A theme's first note (A5) when the A section returns. Row 08 plays it an octave higher
(F6 … G6), thinner and further away.

### The parts and the feel of each instrument

| Part | Track | Role | Register | Rhythm | Sound | Likely M8 type | Teaches |
|---|---|---|---|---|---|---|---|
| Kick + snare | 1 | the slow pulse | kick ~F1–C2 pitch drop | kick on 1 and the "and" of 2; snare on beat 3 only (half-time), from row 06 | **kick:** a soft, round thump, felt more than heard, no click, like a kick drum heard through a wall. **snare:** a dry, dusty rim or brush, short, a little room; sometimes a hair late (MTT) | Kick: Wavsynth sine with a fast pitch envelope (AHD on PITCH). Snare: Macrosynth FILTERED NOISE (or Wavsynth noise) with a short envelope | **drums from scratch**; a pitch envelope; MTT |
| Ticks | 2 | the data coming in | high, 2–8 kHz feel | sixteenths, mostly sparse, never the same twice; small rolls (RET) now and then | tiny digital chirps and clicks, like a modem heard down a long hallway or a Geiger counter in the next room; short, bright, very quiet, slightly different every hit | Macrosynth DIGITAL MOD (its COLOR is the 8-bit "data" value), maybe CLOCKED NOISE for variety | **RNL/RND** on a parameter, CHA, MTT, RET, SED |
| Bass | 3 | the ground | F1–D2 | whole notes; the A pedal re-struck every two bars, softly; the B line two bars a note | round, warm, almost a sine; a soft felt attack, no buzz, a slight slow wow like everything else | Wavsynth (sine/triangle) or FM 2-op with low index | the bass that renames a chord |
| Pad | 4 | the sky | F3–E5 | one held note for whole sections; bank changes by CRD | warm, soft, wide, slightly seasick: a sine-organ / soft-saw chord with a slow tape wow (pitch LFO, tiny), a filter that breathes on a very long LFO | Hypersynth, a 6.6 SINE shape (SINE ORGAN or SOFT SAW), small SWARM | stacked-fifth voicing; REP opening the filter; wow |
| Bells | 5 | the signal | G5–F6 | eighth-note slots, CHA thinning them; dotted-eighth delay echoes | glassy, pure, a little inharmonic, like a toy glockenspiel heard over a shortwave radio: quick strike, long soft tail, slightly detuned partials | FM synth, bell ratio (not the Struck bell card: a new bell) | **polymeter by TIC 00 table**, CHA, SED, the delay as part of the instrument |
| Lead | 6 | the theme | C5–C6 (C6–G6 in row 08) | long notes, slides | a soft, slightly wonky synth flute-whistle, the classic BoC lead: sine/triangle with a strong slow wow, a touch of noise or drive, vibrato that arrives late, a delay | Wavsynth (triangle with a little warp) | a melody built on one color note; PSL; late vibrato |
| Sky | 7 | air | F3 (A), D3 (B) | one held note a section | a shimmering, breathing cloud of tiny sine grains, the sound of the sky itself; density rising and falling on a very long LFO | Macrosynth GRANULAR CLOUD | textures from nothing |
| Dust | 8 | the radio | very high | one held note the whole song | the crackle and hiss of an old set: sparse pops and a faint bed of noise, very quiet, never louder than a whisper | Macrosynth PARTICLE NOISE (pops); a second instrument of FILTERED NOISE for hiss if one track can't do both | textures from nothing |

The two textures (7, 8) and the delay and reverb sends do the job the Sampler's field recording
did in Low Tide. No Sampler, no samples, no resampling anywhere.

**Mix intent.** Wide pad and sky; bass, kick mono and centered (the side-mode low cut from the
meetups on the pad); bells and lead live in the delay; one long, dark reverb that everything sends
a little to; the limiter barely touching. Nothing above a gentle level: this is a headphones
record.

### What the guide will teach (10 steps)

1. **The plan and the setup.** 78 BPM, F, eight tracks, the pass as the arc; why there are no
   samples; how each step adds one layer. New: *a song whose structure is "add one thing".*
2. **The sky (pad).** The five-note stack, the two banks, CRD on note-less rows, the SINE shapes,
   the slow wow; then **REP/RTO** to open the filter over row 00. New: **stacked-fifth voicing,
   REP/RTO**.
3. **The ground (bass).** The F pedal under the A section; then the B line under the frozen pad, and
   listening to one chord become four. New: **the bass renames the chord**.
4. **Air and dust.** GRANULAR CLOUD for the sky, PARTICLE NOISE (and noise) for the radio; held
   notes, very long LFOs. New: **textures without samples**.
5. **The signal (bells).** The FM bell; the 7-row TIC 00 table of transposes; eighth-note slots
   with CHA; the delay; SED for the same randomness every time, or none. New: **polymeter,
   generative melody, SED**.
6. **Telemetry (ticks).** DIGITAL MOD; RNL on its COLOR for different data every hit; CHA; MTT to
   push hits off the grid; an occasional RET roll. New: **RND/RNL, MTT**.
7. **The pulse (kick and snare from scratch).** A sine and a pitch envelope make a kick; noise and a
   short envelope make a snare; half-time placement; a late snare with MTT. New: **drum synthesis**.
8. **The theme (lead).** The Wavsynth lead with wow and late vibrato; the A theme and its one
   Lydian note; the B counter-line; PSL into the long notes. New: *writing a melody around a
   color note*.
9. **The build.** Song rows 00–0B: one layer at a time, CHA rising on the bells and falling as the
   satellite sets, REP closing the pad at the end, the OFFs. New: **arranging a slow additive
   build**.
10. **Live mode and the mix.** Perform the pass yourself: Live mode, cueing tracks one at a time,
    LIVE QUANTIZE; then the space: delay, reverb, the side cut on the pad, the limiter. New:
    **Live mode**.

---

## Not settled (each becomes an Unverified box)

- Whether the Hypersynth chord bank reaches an interval of `17` (23 semitones). Low Tide's banks
  went to `18`, so likely yes.
- The exact name and position of the SINE shapes on 6.6.3's SHAPE list (from the 6.6 meetup).
- Which command sets the Macrosynth COLOR from a phrase (for RNL on the ticks), and whether RNL in
  FX2 randomizes the FX1 command's value as the manual implies.
- Whether a CHA-skipped trigger leaves a TIC 00 table where it was (expected; it isn't triggered).
- Whether SED resets CHA's randomness as well as RND/RNL ("all random values" suggests yes).
- MTT's sign convention and range on 6.6.3 (help line); "negative doesn't work on row 0".
- REP's behavior across a chain of phrases (the manual: it carries on, shown as `^^`).
- Whether Live mode loops a cued chain until another is cued (expected from the manual's
  wording and other trackers; to be checked on the device).
- DIGITAL MOD and GRANULAR CLOUD names on the 6.6.3 Macrosynth SHAPE list.
- Whether F1 is audible enough on his monitors (the JBL 305P MkII roll off around 43 Hz).

---

## Handoff

**To the voices agent.** Design all instruments in `docs/songs/polar-orbit-instruments.md`, in the
same shape as `docs/songs/overpass-instruments.md`: parameters as the screen shows them, mod slots,
the bells' table, every value either from his device findings or the manual, or under an
Unverified line, with the screen check that settles it. Use the sound descriptions above as the
target, and say in one line per instrument how its settings get there. Also: the mixer, delay and
reverb settings for the whole song. Don't write phrases.

**To the central agent.** Read this plan and the voices file together. Write
`docs/songs/polar-orbit-parts.md` in the parts-sheet format of `docs/m8-songs-plan.md` ("Format:
one parts sheet per song"): every chain, phrase and the song rows. Then check the whole for sense:
every note against its chord, each voice's register and envelope against its rhythm (a long
release under fast notes, a bell whose tail swamps the delay), levels and sends against the mix
intent, the build actually being additive, and the 10 steps each having enough to do. Fix what's
wrong in either file and list every change at the top of the parts sheet with the reason. Flag,
don't silently fix, anything that changes the plan's musical ideas.

**Fixed (don't change without asking Andrew):** title, tempo, key; the stack and both bank
voicings; the B bass line; the bell pitch set and the TIC 00 idea; the theme and counter-line
notes; the track layout and instrument types; no samples.
