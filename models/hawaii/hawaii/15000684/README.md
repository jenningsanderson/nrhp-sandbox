---
nrhp_ref: '15000684'
name: Honokaa People's Theatre
state: hawaii
county: Hawaii
city: Honokaa
address: 45-3574 Mamane St.
gers_id: 56a07b1b-c0a1-4440-9b6c-dbfaf81acd2a
status: finished
held_reason: null
lon: -155.4676864
lat: 20.079316275
eave_height_m: 7.6
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000684
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 38f2878d-7593-4a65-a1ce-ee0aabdce82f
  judge_agent: 06e75e42-2e2a-48b3-be51-c10a0d4ce856
  fix_agent: 8076924c-81e2-4ad6-a01a-b9cdc7c04540
  rejudge_agent: 6942ebb2-3244-49f6-a094-56b5279af0ef
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.4676864
  lat: 20.079316275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d5d06119f66e63c0cdbe3cae57143440a5ea6866f76e63c013036e275b14344057618e79f86e63c08a552877441434408747872cf76e63c01a9249fc40143440d5d06119f66e63c0cdbe3cae57143440
  bbox:
  - -155.4678314
  - 20.0791166
  - -155.4675414
  - 20.0795159
publishable: true
---

# 15000684 - Honokaa People's Theatre

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 2, lon/lat outline at
line start). Rounds: stage-1 massing, stage-2 +openings, stage-3
+materials/refinement (= candidate). Rendered render.png and compared
with nomination evidence. No generator, no photo textures.
Index/county README are the coordinator's; not touched. PENDING-JUDGE.

## Evidence / identity

Section 7 (incl. continuation sheets) read; Photos PDF is a 22,151-byte
placeholder, but nomination Text PDF embeds the photo log/photos —
Photos #1 (Mamane facade), #2 (facade + Waipio side + billboard) viewed.
Identity confidence: high. Queue top candidate 56a07b1b: point-in-
footprint, polygon-overlap 0.94, Overture name "Honokaa People's
Theater", 719.1 m2, 17.6x40.8 m vs nomination 50x134 ft (15.2x40.8 m;
extra width is canopy/pilaster projection). Overture height 4.33 m /
2 floors rejected for heights (mean-height artifact); heights from
text/photos: eave 7.6 m, parapet/monitor total 10.0 m.

Key evidence: two-story clapboard, three bays 20/12/20 ft demarcated by
pilasters, center entry recessed ~5 ft, paired display windows with
paneled kick plates and four-pane transoms in side bays, flat metal
canopy projecting 7 ft between stories, two 1/1 double-hung windows per
bay above, false-front parapet stepping up in center bay lettered
"Honokaa People's Theatre" + 1930, corrugated-metal front-facing gable
roof with louvered monitor over auditorium, corrugated side walls,
elevated stage roof at rear, pale blue-white facade with blue doors/base
in photos.

## Stages

1. Massing: footprint body, gable roof, stepped parapet, monitor,
   elevated rear stage block.
2. Openings: display windows+transoms, recessed entry doors, six upper
   windows, side lobby windows/exit doors, rear door/windows.
3. Materials: pilasters, canopy, cornice, blue base, display cases,
   monitor louver bands; pale clapboard palette.

## Gaps

Parapet lettering not modelled as geometry (no text); side/rear
fenestration partly regularized from text (exit doors documented,
exact side window count inferred); billboard/announcement board and
rear garage are separate resources, not modelled.

## Stage 5 (fix round, re-judge pending)

Addressing independent judge (HELD, mean 3.20) largest discrepancy first:
inner pilasters moved to u=±2.0 for the documented 20/12/20 ft bay
proportion across the modelled 17.6 m width, six upper windows re-spaced
two-per-bay, raised center parapet narrowed to the center bay with a
contrasting sign band (lettering still not modelled as text). Center
entry now truly recessed ~1.5 m: front wall segmented, scored-concrete
(trim) cheeks, set-back paired doors with glazed upper panels and
four-pane transom. Deleted invented high auditorium side windows; kept
three low Hilo lobby windows, one upper window per side near the front,
and documented exit doors. Blue base restricted to facade, display
windows dark glass over distinct trim kick plates, monitor louvers pale
trim with shadow slats and monitor peak reconciled to 10.0 m total,
side/rear walls grey-green corrugated ("roof" material) vs pale
clapboard facade, pilasters/cornice in contrasting trim. Display cases
now on all four pilasters; rear stage block raised/separately gabled
with junction strip and 6x16 ft dressing-room projection added behind
stage. Footprint width caveat not resolved by insetting: model retains
the 17.6 m Overture envelope (identity/overlap high; nomination width
15.2 m) with facade proportions corrected within it, recorded here per
judge alternative. Quality verdict unchanged; re-judge pending.

## Judge reviews

# Independent judge — 15000684 Honokaa People's Theatre

Judge: independent judge (did not sculpt). Candidate = stage-3
(`candidate.gltf` hash-matches `rounds/stage-3.gltf`). Viewed `render.png`
plus judge-rendered 8-azimuth orthographic views of `candidate.gltf`
(front az0/315, Hilo side az45, rear az180) against nomination evidence.

Evidence re-read: Section 7 summary + continuation sheets pp.1–4 in cached
`.cache-nrhp-match/nps-hi/15000684-Text.pdf`; the separate Photos PDF is a
22,151-byte placeholder (not digitized), but the Text PDF embeds the photo
log/photos — viewed Photo #1 (Mamane facade), #2 (facade + Waipio side +
billboard), #3 (facade + Hilo side). Identity/footprint caveats from
README/sculpt.py noted (Overture name match, point-in-footprint, overlap
0.94; footprint 17.6×40.8 m vs nomination 50×134 ft = 15.2×40.8 m).

## Scores (0–5, pass bar mean ≥3.5, none <3, footprint ≥3)

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.20** |

**Verdict: HELD** (mean below 3.5).

## What is right

Long two-story false-front block, stepped center parapet, full-width flat
canopy at the right height/projection (~7 ft), four pilasters, paired
display windows with transoms in the side bays, six upper 1/1 windows
(two per bay), front-to-rear gable roof behind the parapet, louvered
monitor over the auditorium, raised rear stage block, pale facade with
blue doors/base. Silhouette from Photo #3 is recognizably this theatre;
correctly no finials/central ornament (removed, Section 7 p.1) and no
billboard/garage (separate resources).

## Largest discrepancy

The facade bay rhythm is wrong and the entry is not recessed. Inner
pilasters at u=±2.75 with outer at ±8.45 make three near-equal ~5.5–5.7 m
bays, but Section 7 p.1 and Photo #1 give a distinctly narrow 12 ft center
bay between 20 ft side bays. The center entry is a flush blue panel on the
front plane; the nomination/photo show it recessed ~5 ft with the paired
bi-fold doors and four-pane transom set back in a scored-concrete entry.
Together these flatten the defining Classical Revival facade composition.

## Other discrepancies

- Footprint width: model fills the full 17.6 m Overture width although the
  nomination building is 15.2 m wide (length 40.8 m matches exactly). The
  extra ~2.4 m is unexplained (canopy projects forward, not sideways), and
  it stretches every facade proportion. Identity is not in doubt, hence 3.0
  not lower, but the width caveat should be resolved or the facade inset
  within the footprint with the reason recorded.
- Side walls over-fenestrated and regularized: three high windows
  (4.8–6.4 m) plus two exit doors plus three low windows on *both* sides.
  Photo #3 / Section 7 show the Hilo side with three lobby windows near the
  front at ground level and one upper side window, the long auditorium
  wall essentially blank corrugated metal; exit doors exist at the base/top
  of the seating on both sides but the invented high auditorium windows do
  not. This is over-complication without evidence.
- Blue is overused: the blue base band wraps all four sides (Photo #3 side
  base is weathered grey/green), display windows read as solid blue panels
  merging with the base instead of dark glass over paneled kick plates, and
  the monitor louver bands are dark blue (photo/text: wood slats, pale).
- Trim is the same color as the wall, so pilasters, cornice/architrave and
  parapet stepping nearly vanish; in Photo #1 they are pale-green and read
  clearly against the blue-white clapboard. Side/rear walls should be
  corrugated-metal grey-green, distinct from the clapboard facade.
- Coming-attraction cases only on the two inner pilasters; text says all
  four. Parapet lettering absent (accepted limitation, but it is the
  building's main sign — a simple raised-letter or contrasting band would
  help identity). Monitor roof peaks at 10.35 m vs README total 10.0 m.
- Rear stage block is present but weakly differentiated — its roof merges
  into the main gable in side/rear views; Photo #3 shows a more clearly
  elevated, separately-gabled rear volume, and the 6×16 ft dressing-room
  projection behind the stage is only implied by rear door/windows.

## Regression / detail pass

Stage 3 vs stage 2: added pilasters/canopy/cornice/base/display cases —
all evidence-based, no regression. Windows remain regular rectangles in a
clean rhythm (no irregular/overlapping openings); the diagonal
panelization lines in renders are a rendering artifact, not geometry.
Silhouette details checked against text/photos: stepped parapet yes,
finials correctly absent, canopy yes, monitor yes, no invented spire/sign
tower. The one detail-class error is invented side fenestration (above).

## Specific fix instructions (next round)

1. Move inner pilasters to u≈±2.0 (12:20:20 proportion across the modelled
   width; ±1.83 if the facade is inset to the true 15.2 m), re-space the
   six upper windows two-per-bay within the corrected bays, and narrow the
   raised center parapet box to match the center bay.
2. Recess the center entry ~1.5 m: side cheeks + set-back paired doors
   (blue, with glazed upper panels) + four-pane transom above, under the
   canopy.
3. Delete the three high side windows per side; keep three low lobby
   windows near the front on the Hilo side, one upper side window per
   side near the front, and the documented auditorium exit doors.
4. Restrict the blue base/kick plates to the facade; make display windows
   dark glass with a distinct kick plate below; monitor louvers pale wood;
   side/rear walls corrugated grey-green; pilasters/cornice/parapet trim
   pale green contrasting with the facade.
5. Add display cases to all four pilasters; raise/clarify the rear stage
   block separation and add the rear dressing-room projection; reconcile
   monitor peak with the stated 10.0 m total.

## Re-Judge (independent, stage-5)

Re-judge: independent judge (did not sculpt or fix). Candidate = stage-5
(`candidate.gltf` hash-matches `rounds/stage-5.gltf`, differs from stage-3).
Viewed `render.png` plus judge-rendered 8-azimuth views (facade az0/315,
sides az45/90/225/270, opposite/rear az180) against Section 7
continuation pp.1–4 and embedded Photos #1–#3 in
`.cache-nrhp-match/nps-hi/15000684-Text.pdf`; separate Photos PDF is the
22,151-byte not-digitized placeholder.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 4.0 |
| Features | 3.5 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.50** |

**Verdict: PASS** (mean ≥3.5, none <3, footprint ≥3).

Stage-5 fixes verified: narrow center bay between wider side bays with
six upper windows two-per-bay, recessed center entry under the canopy,
invented high auditorium side windows deleted (one upper side window near
the front, three low lobby windows on the Hilo side, documented exit
doors kept), blue base restricted to the facade, side/rear walls now
corrugated grey-green distinct from the facade, display cases on all four
pilasters, rear dressing-room projection added, monitor peak reconciled
to 10.0 m total. Regression check vs stage-3: no regression — openings
stay regular rectangles in a clean rhythm, no irregular/overlapping
windows, no invented finials/spire/sign tower; diagonal panelization in
renders is a rendering artifact. Detail pass: stepped parapet, canopy,
louvered monitor, and raised rear stage block all read, though the stage
block still merges somewhat into the main gable and the raised center
parapet is now slightly narrow against Photo #1.

Largest remaining discrepancy: footprint width — the model still fills
the full ~17.6 m Overture width against the nomination's 50 ft (15.2 m)
building (length matches), stretching every facade proportion; identity
is not in doubt, hence footprint 3.0. Secondary: parapet lettering
("Honokaa People's Theatre" / 1930, the building's main sign in Photo #1)
is still absent, replaced by a plain blue band, and the facade reads
beige rather than blue-white clapboard with pale-green trim, with ground
display windows still solid dark blue rather than dark glass over
paneled kick plates.
