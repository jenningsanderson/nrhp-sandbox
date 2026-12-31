---
nrhp_ref: '87000789'
name: US Post Office--Yellowstone Main
state: wyoming
county: Park
city: Yellowstone
address: Mammoth, off Grand Loop Rd.
gers_id: 9d7bd2ee-bd9b-4371-a1ce-69c1fc007e05
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: wyoming-matches.json top candidate named 'Mammoth Springs Post
  Office', score 31.6, dist 8.4 m, area 269.0 m2, height 5.54 m; outline 30.2x12.4
  m rotated 38 deg with rear U-notch between wings, as documented in Section 7
lon: -110.698889
lat: 44.9769487
eave_height_m: 6.9
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000789.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000789.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000789
sculpt: sculpt.py
anchor:
  lon: -110.698889
  lat: 44.9769487
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 0103000000010000000a000000352e77c1bbac5bc0f9c907f30d7d464034f790f0bdac5bc02a406f850b7d4640f3525678bcac5bc096163fd7087d4640e2ea0088bbac5bc0e3512ae1097d46406a41391bbcac5bc0308d15eb0a7d464095b54df1b8ac5bc01ccefc6a0e7d4640726c3d43b8ac5bc0826b932f0d7d464096bb8564b7ac5bc0707033260e7d4640fbf087fab8ac5bc0bc010b05117d4640352e77c1bbac5bc0f9c907f30d7d4640
  bbox:
  - -110.699093
  - 44.9768323
  - -110.6986934
  - 44.9770819
publishable: true
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87000789 - US Post Office--Yellowstone Main

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf` and `rounds/stage-5.gltf`; `candidate.gltf` equals stage 5, sha256-verified; stages 1-3 byte-identical to the judged versions). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **HELD, stage-5 fix done, pending re-judge**, publishable false. footprintProblem: `none`.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (1984: views to south, southeast, east). 1937 French Renaissance Moderne two-story (shortened second story) concrete building on raised basement, stucco walls, random ashlar sandstone facing grade-to-belt-course and framing three central semicircular-arched bays, slate-clad steep hipped roof, seven flat-arched second-floor bays breaking the eave as segmentally-arched dormers, stucco quoins dividing five-bay centre from single-bay end wings, centered double entry with fanlight flanked by Palladian-like arched windows (6-over-6 with 4-light sidelights, fanlights, granite panels below), 12-over-12 windows between arches and quoins and at ends, six granite steps, square granite buttresses with sculpted Indiana limestone grizzly bears, bronze lanterns. Sides: sandstone base, stucco above, quoins, dormered second floor; west centered entry portico and east south-corner portico, slate hipped roofs on square sandstone pillars. Rear U-plan second floor, first-floor workroom between wings, loading platform/double loading bay on east wing under flat metal roof, four 20-over-20 workroom windows, square central chimney.

## Match decision / footprintProblem evidence

Top candidate 9d7bd2ee-bd9b-4371-a1ce-69c1fc007e05 v2 named "Mammoth Springs Post Office" (OpenStreetMap + Microsoft ML Buildings), score 31.6, 8.4 m from NRHP point, at Mammoth off Grand Loop Rd. Outline with rear U-notch matches the documented plan; footprintProblem: `none` (single value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: two-story block on raised basement, steep slate hipped roof, rear U-notch/workroom, side porticos, entry steps/buttresses. 2 Openings/features: three central arched bays with fanlights/sidelights, flanking and end 12-over-12 windows, seven eave dormers, side/rear windows, loading bay. 3 Materials: ashlar sandstone base and arch framing, stucco quoins, belt course, granite panels/steps, bear buttresses (block form), lanterns, chimney. Render (NW front) viewed against the 1984 southeast front photo: seven dormers, three arches, quoin divisions and stone base read correctly; stucco texture carries the pale wall colour.

5 Judge fix (HELD 3.00): massing rebuilt on the actual footprint ring — front block (v -0.2..6.85) to eave 6.9 with slate hip to 10.6, rear wings stepping down (eave 6.2, hips 8.4) with the U-notch OPEN behind the recessed workroom rear wall at v=-0.2; four 20-over-20 workroom windows (grid bars) on that recessed wall, loading platform/double bay/flat metal roof on the east wing rear, square chimney at the centre of the rear facade in the notch. Coursed ashlar base (course lines + staggered joints around the ring), true semicircular voussoir arch surrounds with coursed jambs, separated 6-over-6 centre sash / 4-light sidelights / radial fanlights, subdued stucco (wall-material) quoins, shortened dormer windows, porticos firmly attached (landing, pillar bases/capitals, entablature, side rails, steps), seated grizzly silhouettes (haunches/torso/forelegs/head/snout/ears) on the buttresses, bracketed lanterns. Render (NW front, az -118) plus rear check render (az 52, /tmp) viewed: notch, wing step-down, workroom windows, loading bay and central chimney read from behind; seven dormers, three arches and coursed base read from the front.

## Palette / heights

Pale stucco (stucco texture), slate-grey hipped roof, sandstone/granite trim, dark sash. Heights photo-estimated: eave 6.9 m, ridge/total 10.6 m (Overture height 5.54 m reads low for two stories plus steep roof).

## Gaps

Grizzly bears are stacked-block seated silhouettes, not carved detail; lettering unlettered; rear elevation detail from text only (no rear photo); anchor unverified. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# Judge review — 87000789 US Post Office--Yellowstone Main

Independent judge: a separate agent who did not sculpt this model.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD means below the bar and needing another
fix round, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---:|---:|---:|---:|---:|---:|---|
| 3.0 | 3.5 | 3.0 | 3.0 | 2.5 | 3.00 | **HELD** |

- Massing/roof 3.0: two-story block, steep slate hip and seven eave
  dormers read, but the main prism is a full rectangle that fills the
  documented rear U-notch/workroom plan, and the chimney is a small stub
  on the ridge rather than the square central rear chimney.
- Openings/bays 3.5: seven front bays, three central arched bays with
  fanlights, flanking/end 12-over-12 windows and seven dormered second-
  floor windows are correctly counted; sidelights, fanlight divisions and
  sash patterns merge into dark slabs, and dormer windows are too tall
  for the shortened second story.
- Features 3.0: quoins, belt/sill courses, entry steps/buttresses,
  lanterns and side porticos are present, but quoins render as scattered
  tan checker blocks, the grizzly bears are invisible blocks, and the
  visible portico pillars/roof look detached from the side wall.
- Materials/color 3.0: pale stucco and slate-grey roof are right in kind;
  the random ashlar sandstone base and arch framing are flat uniform tan,
  with no ashlar coursing and arch frames reduced to side strips plus a
  top bar.
- Footprint fit 2.5: the named footprint and front dimensions are right,
  but the rectangular prism (about 30.2 x 11.9 m) fills the rear notch of
  the 269.0 m2 footprint, overstating the plan by roughly a third, and
  the porticos project outside it; anchor remains unverified.

## Evidence checked

Nomination Section 7 text and the 1984 nomination photos (views to south,
southeast/front, and east) in the shared Wyoming NPS cache, README.md,
sculpt.py, and render.png. Candidate verified equal to stage 3:
`candidate.gltf` and `rounds/stage-3.gltf` are identical (sha256
a8e1e2ba84b9b87586a834f4b28a2e3bc180c1d605b7d6d3b7ecfffdad225f0d).

## Identity check

FIRM. GERS `9d7bd2ee-bd9b-4371-a1ce-69c1fc007e05`, named "Mammoth Springs
Post Office" at Mammoth off Grand Loop Rd., score 31.6, 8.4 m from the
NRHP point; the footprint outline with rear U-notch matches the
documented plan. The identity/footprint source is sound — the low
footprint-fit score is the model's rectangular simplification of it.

footprintProblem (single allowed value): `none`

## Largest remaining discrepancy

The rear plan: Section 7 and the footprint both give a U-shaped second
floor with projecting side wings and the first-floor workroom between
them, but sculpt.py extrudes one full rectangle to the eave and adds only
a shallow workroom face zone, so from behind/above the building is a
solid slab with no notch, no wing hierarchy, and the rear loading bay,
four 20-over-20 workroom windows and central chimney have no correct
wall to sit on. The front elevation is recognisable; the plan is not.

## Specific fixes for next round

1. Rebuild massing on the actual footprint ring: front block plus two
   rear wings with the U-notch open, workroom block recessed between the
   wings at first-floor height, and the roof stepping down to the wings
   as documented.
2. Put the loading platform/double loading bay on the east wing rear,
   the four workroom windows on the recessed rear wall, and the square
   chimney at the centre of the rear facade.
3. Make the ashlar base and the three arch surrounds read as coursed
   sandstone with true semicircular arch framing; separate fanlights,
   6-over-6 sash and 4-light sidelights in the arched bays.
4. Subdue the quoins to slightly projecting stucco (not tan checker
   blocks), shorten the dormer windows for the shortened second story,
   and attach the side porticos firmly with pillars, landing and rails.
5. Give the buttress bears at least a readable seated silhouette and
   scale the bronze lanterns to the entry.

Judge touched only this JUDGE.md; sculpt.py and README.md were not edited.

## Re-judge (stage 5)

Independent re-judge: a separate agent who did not sculpt or fix this model.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule noted: HELD would still ship, recorded honestly.

### Evidence actually read/seen

Nomination Section 7 text in the shared Wyoming NPS cache
(`87000789.txt`: three central semicircular-arched bays, 6-over-6 sash
with 4-light sidelights and fanlights, 12-over-12 flanking/end windows,
seven segmentally-arched eave dormers over a shortened second story,
stucco quoins, ashlar sandstone grade-to-belt-course, slate hipped roof
stepping down to rear wings, side porticos on square sandstone pillars,
rear U-shaped second floor with first-floor workroom between projecting
wings, four 20-over-20 workroom windows, east-wing loading platform/
double bay under flat metal roof, square central rear chimney, granite
buttresses with Indiana limestone grizzly bears, bronze lanterns);
1984 nomination photo sheet viewed (`87000789-sheet.jpg`: views to
south, southeast/front, east); README.md; sculpt.py including
`build5()`; and render.png viewed (front: seven dormers, three arched
bays, coursed stone base, entry steps/buttresses, lanterns, attached
side portico at the left edge). No rear render is on disk, so the rear
was verified from `build5()` geometry, not seen rendered. Candidate
verified equal to stage 5: `candidate.gltf` and `rounds/stage-5.gltf`
are byte-identical (sha256
3b3c0a0456df54a61220743a16d07a36f772ff5dbe9cb4efc97d2afc70139ecd).

### Identity assessment

FIRM, unchanged. GERS `9d7bd2ee-bd9b-4371-a1ce-69c1fc007e05`, named
"Mammoth Springs Post Office" at Mammoth off Grand Loop Rd., score
31.6, 8.4 m from the NRHP point; the footprint outline with rear
U-notch matches the documented plan. Anchor remains unverified.

footprintProblem (single allowed value): `none`

### Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---:|---:|---:|---:|---:|---:|---|
| 3.5 | 4.0 | 3.5 | 3.5 | 4.0 | 3.70 | **PASS** |

- Massing/roof 3.5: front block to eave 6.9 m with steep slate hip to
  10.6 m, rear wings stepping down (eave 6.2 m, hips 8.4 m) and the
  U-notch now open behind the recessed workroom wall, as documented;
  the main roof still reads as one large plain slate slab in the render
  and the dormer caps merge into the eave.
- Openings/bays 4.0: seven front bays and seven shortened eave
  dormers, three central arched bays with separated 6-over-6 centre
  sash, 4-light sidelights and radial fanlights, flanking/end
  12-over-12 windows, side windows/portico door+window, and in code
  four grid-barred 20-over-20 workroom windows on the recessed rear
  wall plus wing/notch windows; sash divisions still read dark at
  render scale.
- Features 3.5: true semicircular voussoir arch surrounds with coursed
  jambs, subdued wall-material quoins (no longer tan checker blocks),
  belt/sill courses, attached porticos with landing, pillar
  bases/capitals, entablature, rails and steps, bracketed lanterns,
  loading platform/double bay/flat metal roof and square central rear
  chimney in the notch; the seated grizzly silhouettes (haunches/
  torso/forelegs/head/snout/ears in code) still barely read as bears
  in the render, and lettering is absent.
- Materials/color 3.5: pale stucco, slate-grey roof and sandstone/
  granite trim are right in kind and the base now reads as coursed
  ashlar with course lines and staggered joints; the coursing is
  regular rather than random ashlar and the trim remains uniform tan.
- Footprint fit 4.0: massing rebuilt on the actual footprint ring
  (front block, two rear wings, open notch, recessed workroom), so the
  plan no longer overstates the 269.0 m2 footprint; the ring is
  approximated by rectangles, the documented porticos/landing project
  outside it, and the anchor is unverified.

Verdict vs bar: mean 3.70 >= 3.5, no category < 3, footprint fit
4.0 >= 3 — **PASS** (was HELD 3.00 at stage 3).

### Largest remaining discrepancy

The entry sculpture and surface detail: the limestone grizzly bears
are still stacked-block silhouettes that do not read as bears at
render scale, the ashlar is regular coursing rather than random
ashlar, and the facade lettering is missing. The plan, bays and roof
hierarchy now match the nomination; the carved detail does not.

### Regression check vs stage 3

No regression. Every stage-3 fix landed: rectangular prism filling
the notch (footprint fit 2.5) replaced by ring-based front block +
wings + open notch + recessed workroom (4.0); loading bay, workroom
windows and central rear chimney now sit on their documented walls;
flat tan arch strips replaced by voussoir surrounds with separated
fanlights/sidelights; tan checker quoins subdued; dormer windows
shortened; porticos attached; bears given a seated silhouette.
Scores vs stage 3: Massing 3.0→3.5, Openings 3.5→4.0, Features
3.0→3.5, Materials 3.0→3.5, Footprint 2.5→4.0, Mean 3.00→3.70.

Re-judge touched only this JUDGE.md; sculpt.py and README.md were not edited.
