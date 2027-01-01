---
nrhp_ref: '86001916'
name: Odessa Jail
state: minnesota
county: big_stone
city: Odessa
address: Main and Second Sts.
gers_id: da43b770-8bfd-4153-9aff-4c68f4ca58af
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: assumptive 21.8/18.2m, footprint 3.8x documented
  plan'
lon: -96.32884185
lat: 45.26002315
eave_height_m: 3.6
total_height_m: 3.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001916.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001916.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001916
sculpt: sculpt.py
anchor:
  lon: -96.32884185
  lat: 45.26002315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d064ff3c0d1558c01dad6a4947a14640b95cb34b0a1558c0edfabb2d47a14640604260400a1558c0d4c6229749a14640764aac310d1558c00479d1b249a14640d064ff3c0d1558c01dad6a4947a14640
  bbox:
  - -96.328933
  - 45.2599847
  - -96.3287507
  - 45.2600616
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: assumptive 21.8/18.2m, footprint 3.8x
    documented plan'
  sculptor_agent: mn15 c5268b9c+b750de25
  judge_agent: mn15 judge 2544d0c3 (independent)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001916 — Odessa Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1913 one-story square jail, approx 18x18 ft, stretcher-bonded soft yellow brick,
simple brick cornice on three sides, rectangular openings with concrete-covered
sills/lintels, west entrance single-leaf barred door with iron-plate inner door,
double-hung windows with metal grates and iron bars on north/west/south, two cage
cells inside, near NE corner of Main/Second in a small city park. Section 7 read.
Photos PDF viewed: west door close-up looking east + caption only — no full
elevation or roof view, so roof form/height are inference. Mapillary search
300 m around point returned 0 images (checked, none used).

## Match decision

Chosen GERS `da43b770-8bfd-4153-9aff-4c68f4ca58af` v4, score 21.8, dist 18.2 m,
area 115.5 m², sources Microsoft ML Buildings, evidence ['dist 18.2m'].
Assumptive nearest (<=25 m) at the documented Main/Second NE-corner site, but
identity_held: footprint 14.3x8.5 m is ~3.8x the documented 30 m² plan — ML
merged/inflated (possibly jail plus adjacent park structure). Documented
5.49x5.49 m square modelled in the western portion, aligned to the footprint
west edge and centred N-S; eastern remainder of footprint not modelled.
Rejected: 309 m² unnamed 35.3 m south; 46.5 m² at 37.9 m north (house-like,
height 6.1 m); named Odessa Post Office / Town Offices 144-167 m north.
Anchor = footprint ring vertex-mean (-96.32884185, 45.26002315), never the
NRHP point [-96.32916161099996, 45.26007532500006].

## Model / stages / palette / heights

1. Massing: documented square u -7.0..-1.51, v -2.75..2.75 m at -1°, flat roof slab.
2. Openings: west barred door + west window, two grated windows each N and S
   (two cells), none east (none documented).
3. Refinement: cornice band, concrete lintels (west door lintel per photo),
   iron door/window bars, entrance steps, base band.

Palette wall soft yellow brick [0.78,0.64,0.42,1], roof [0.36,0.34,0.32,1],
accent iron [0.18,0.17,0.16,1], texture brick.
Heights eave 3.6 m / total 3.9 m inferred from one-story form + door photo;
roof form undocumented — low flat roof behind cornice/parapet is a flagged guess.
Gaps: exact window count/placement per facade (text gives facades only),
door position on west facade, roof, and footprint identity all flagged above.

## Judge reviews

# Judge review — 86001916 Odessa Jail

Independent critical judge (separate from sculptor, mn15 retry). Compared candidate render and sculpt.py against nomination Section 7 text and Photos PDF in cache-mn15 (11000469 Photos not digitized, text-only). Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean >= 3.5, no category < 3, footprint fit >= 3. Wall colour is in the embedded wall texture, which the PNG renderer does not show.

Scores: 3.5/3.0/3.5/3.0/2.0 = 3.0
Verdict: HELD
Largest discrepancy: the 115.5 m2 footprint is about 3.8x the documented 18x18 ft plan and the flat roof is undocumented inference (photos show only the west door), so placement within the footprint is unproven
footprintProblem: too-big

Massing/roof: documented 5.49x5.49 m one-story square is modelled in the western portion; low flat roof behind the cornice is a flagged guess with no elevation/roof photo. Openings/bays: west barred door plus grated windows on north/west/south and none east follow the text, but exact counts/positions per facade are invented. Features: iron door/window bars, concrete lintels including the photographed west-door lintel, and step are strong. Materials/color: soft yellow brick correct, but the cornice band uses dark accent on all four sides versus a simple brick cornice on three sides. Footprint fit: assumptive nearest at 18.2 m/score 21.8, oversize ML footprint possibly merged with a park structure.

Regression/detail check: stage-3 bars/lintels/cornice keep openings rectangular and regular; no chimney, dormer, signage or spire invented.
