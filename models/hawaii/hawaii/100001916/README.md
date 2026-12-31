---
nrhp_ref: '100001916'
name: First Bank of Hilo, Ltd.
state: hawaii
county: Hawaii
city: Honoka'a
address: 45-3490 Mamane St., Unit G
gers_id: c174096f-366a-4207-9306-c0ae7941f4df
status: held
held_reason: shared merged footprint c174096f with Botelho/infill; east strip only,
  identity of strip inferred
lon: -155.465836875
lat: 20.078464
eave_height_m: 3.6
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001916
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: shared merged footprint c174096f with Botelho/infill; east strip only,
    identity of strip inferred
  sculptor_agent: f05b2e23-9355-4c7e-8168-c3e167dc94cf
  judge_agent: 4cd270a7-17db-42f6-b6d6-092ce4246cdb
  fix_agent: ee00a409-8924-4bba-958d-af3bb63e04db
  rejudge_agent: bfbe1b11-d0b9-45bf-8f02-8fca665125d6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.465836875
  lat: 20.078464
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d0cbcddce86e63c0614381881e1434400932a770e96e63c001463c7e1414344093358f68e76e63c0409072e60d1434403f7febd4e66e63c0a08db7f017143440d0cbcddce86e63c0614381881e143440
  bbox:
  - -155.4659961
  - 20.0783371
  - -155.4656777
  - 20.0785909
publishable: false
---

# 100001916 - First Bank of Hilo, Ltd.

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline at line start). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the evidence
below. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Quality verdict PENDING-JUDGE.

## Evidence

Section 7 read; 12 nomination photos in Text PDF viewed (Photos PDF is a 1,965-byte placeholder PNG, not digitized separately). Single-story wood commercial bank (1910), false front with modillion-like bracketed cornice, green corrugated pent awning on six brackets, four bays (fixed two-pane windows in end bays, double doors + single door center), front-facing corrugated gable behind false front, shed-roofed rear addition, post-and-pier understory with vertical slat apron, ohia hitching rail, mint/aqua shiplap with dark-green trim (photos).

## Match decision

MERGED/SHARED FOOTPRINT, flagged: queue-top c174096f (523 m2, 28.2 m front) merges Botelho main + noncontributing infill + First Bank. Botelho nomination plot plan (garage west, main center, infill, First Bank east/pink, residence NE) and photos (Botelho west of First Bank) place First Bank as the east ~10 m strip of c174096f, modeled u=4.0..14.1 only. Candidate d92c059d west is the Botelho garage, rejected for this ref. Same GERS as 100002214 main; coordinator should group shared-GERS refs. Identity confidence: high for strip location, footprint fit limited by merge.

## Stages

1. Massing: footprint-rooted body/roof form as documented in sculpt.py.
2. Openings/features: documented (or labeled inferred) doors/windows/awning/porch features.
3. Materials/refinement: trim bands, brackets/columns/steps, palette.

## Palette / heights

Eave 3.6 m, total 5.4 m (see sculpt.py docstring for basis;
Overture height/floors were null for the chosen footprint unless noted).

## Gaps

West ~18 m of footprint intentionally not modeled (Botelho/infill). Heights from photos, no stated dimensions except ~4,000 sq ft building. Rear jalousie/stair detail simplified.

## Stage 5 (judge fix round, re-judge pending)

Addressing the independent judge's largest discrepancy first: the raised
post-and-pier understory is now modeled — Mamane front stays flush to grade,
but side/rear walls start at the raised floor (1.05 m main, 1.35 m rear
addition) over a recessed vertical slat apron with piers/posts on the three
non-street sides, with floor-slab edges. Added Hilo-side rear stair/landing,
Waipio lanai deck + stair, Hilo-side wood ramp rising along the side wall,
and the painted 'First Bank of Hilo Ltd. 1910' sign field as a dark band on
the false front (lettering as text geometry not attempted). Hitching rail
corrected to four ohia posts. Rear openings differentiated: two jalousie
columns at center makai wall, louvered pair in the shed extension, six-pane
sash by the rear stair; rear addition walls weathered paler (trim) than the
mint facade — a true greyer shiplap is not available in the 4-material
palette (wall/roof/trim/accent), so trim is the closest read. Model not
widened into the Botelho/infill portion of merged footprint c174096f.
Quality verdict unchanged (HELD, judge mean 3.30); re-judge pending.

## Judge reviews

# Judge review — 100001916 First Bank of Hilo, Ltd.

Judge identity: independent judge (did not sculpt). This agent did not sculpt
this building; review is against nomination evidence and the candidate model
only. No sculpt.py/README/index files were edited by the judge.

Evidence basis: Section 7 + summary read in cached Text PDF; Photos PDF is a 1,965-byte placeholder PNG (not digitized separately), so nomination Photos #1, #4, #6, #8 embedded in the Text PDF were viewed (Mamane facade, Hilo side, makai rear/understory). Render.png plus opposite/azimuth re-renders from candidate.gltf viewed; wall colour checked from sculpt palette/texture because render_gltf_png.py ignores the wall texture.

## Scores (0-5, 0.5 steps)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / colour | 4.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.30** |

Verdict: **HELD** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Category notes: Massing: false-front/gable/shed-rear sequence correct, heights plausible, but grade/understory wrong. Openings: front four bays and side aperture counts broadly right; rear simplified. Features: awning on six brackets, cornice brackets, hitching rail present; sign/ramp/stairs missing. Materials: mint/aqua shiplap, dark-green trim and green corrugated roofs match photos. Footprint: east strip of merged/shared c174096f only; identity high, fit capped by merge and by modeled area well under the stated ~4,000 sq ft.

## Regression / detail pass

Front bay rhythm is regular and correct (fixed window / double door / single door / fixed window); no window over-complication. Silhouette: false front + bracketed cornice + pent awning match Photo #1, but the blank sign field and missing ramp/understory are silhouette/feature losses. Panelization diagonal seams are a renderer/panel artifact, not counted as openings, but they do muddy the shiplap read.

## Largest discrepancy

Raised post-and-pier understory is not modeled as such: walls run to grade on all sides with only a 0.55-0.7 m trim band, whereas Section 7/photos show a slat-apron skirt on the three non-street sides and an approximately 7 ft makai understory with stairs, landing and lanai. The model therefore reads as a slab-on-grade block from the rear/sides.

## Specific fix instructions (next round)

1. Raise main/rear floor level toward the makai side (or cut the rear/side walls back to a skirt) and add post-and-pier understory, vertical slat apron, Hilo-side rear stair/landing and Waipio lanai stair per Photo #8; keep the Mamane front flush as documented.
2. Add the painted 'First Bank of Hilo Ltd. 1910' sign field on the blank false front (lettering may be a dark sign band if text geometry is impractical) and the Hilo-side wood ramp; correct hitching rail to four ohia posts (currently rail n=5).
3. Differentiate rear openings: two jalousie columns at center makai wall, louvered pair in shed extension, six-pane sash by the stair; weather the rear shiplap greyer than the mint facade. Do not widen the model into the Botelho/infill portion of merged footprint c174096f.

## Re-Judge (stage-5, independent — did not sculpt or fix)

Evidence re-read: cached nomination Text PDF Section 7 (Photos PDF is a
1,965-byte placeholder; embedded photos as noted above) or, where marked,
not-digitized status. Viewed `render.png`, an opposite-elevation re-render
from `candidate.gltf` (hash-identical to `rounds/stage-5.gltf`), and
stage-3 front/opposite for regression. No sculpt.py/README/index edited.

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / colour | 4.0 |
| Footprint fit | 3.0 |
| **Mean** | **3.50** |

Verdict: **PASS** (pass bar: mean >= 3.5, no category < 3, footprint fit >= 3).

Stage-5 fix verified in render + opposite elevation: raised floor over recessed vertical-slat apron/piers on the three non-street sides (Mamane front flush), Hilo rear stair/landing, Waipio lanai stair, Hilo ramp, dark sign band on the false front, four-post hitching rail, differentiated rear jalousie/louver/sash. Regression vs stage-3: no loss — front four-bay rhythm regular, no invented irregular windows; added detail is documented, though the two-tone slat apron reads more contrasty/striped than the photographed skirt and the sign is a band, not lettering.

Largest remaining discrepancy: Understory is still only ~1.05-1.35 m on flat grade versus the documented ~7 ft makai understory on the downslope, and the modeled east strip of merged footprint c174096f remains well under the stated ~4,000 sq ft — footprint fit stays capped at 3.0. Borderline pass.
