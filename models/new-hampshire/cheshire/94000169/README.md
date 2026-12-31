---
nrhp_ref: 94000169
name: Golden Rod Grange No. 114
state: new-hampshire
county: cheshire
city: Swanzy
address: W side NH 302, 0.1 mi. S of jct. with Eaton Rd.
gers_id: 27d86236-0d99-49ca-8b8d-b4040701f38b
overture_version: 4
status: finished
held_reason: null
lon: -72.281796
lat: 42.8724645
eave_height_m: 6.7
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000169
sculpt: sculpt.py
anchor:
  lon: -72.281796
  lat: 42.8724645
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000007280d350a1252c0d218ada3aa6f45400876fc17081252c00e4b033faa6f45405bea20af071252c0f452b131af6f45405a9c31cc091252c0b8205b96af6f454007280d350a1252c0d218ada3aa6f4540
  bbox:
  - -72.281873
  - 42.872383
  - -72.281719
  - 42.872546
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 5.0
  - 4.0
  - 3.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94000169 — Golden Rod Grange No. 114

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: assumptive match flagged (identity_held), awaiting independent
judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed, photos 1 and 3)

1915-16 rectangular two-story balloon-frame hall, about 60x32 ft, brick-on-
fieldstone foundation, clapboard walls, low-pitched asphalt gable roof, ogee
crown cornice over flat frieze. East facade: central double door with shed
hood, concrete steps and sign above, two closely spaced 2/2 windows each
side, kitchen window at south end, single stairhall door at north end; five
second-floor windows, flagpole at the central one. North end two windows per
floor toward the rear; south end central door flanked by windows with three
boarded/clapboarded former windows above. West rear: five first-floor windows
clustered centrally, five wider-spaced above (southernmost serving the steel
fire escape), 2x11 ft shed-roof privy projection at the north end with two
small two-light windows. Single-flue brick kitchen chimney near the south end.

## Match decision

Chosen GERS `27d86236-0d99-49ca-8b8d-b4040701f38b` v4, score 30.8, dist
9.2 m, area 176.0 m² vs nomination 60x32 ft = 178 m²; nearest candidate by
far (next 236 m), long axis N-S with east facade to the road as described.
Nearest ≤25 m with size/address convergence: assumptive, identity_held
flagged, anchor unverified. Anchor = footprint ring vertex-mean
(-72.281796, 42.8724645), never the NRHP point (-72.281905882, 42.872315119).

## Model / stages / palette / heights

1. Massing: 16.8x10.6 m block on footprint axes (u at 83°, south -u to north
   +u; east facade -v), low-pitched gable ridge along u, privy projection.
2. Openings/features: facade/rear/end fenestration exactly per Section 7,
   boarded south upper casings, privy two-light windows.
3. Refinement: brick foundation and cornice bands, sign board (lettering not
   modelled), door hoods and steps, flagpole, brick chimney, steel fire
   escape landing/stair/rail.

White clapboard, dark asphalt roof. Heights eave 6.7 m / total 8.4 m from
two-story form, tall 2/2 sash and low-pitched gable in text/photos; Overture
ML height 3.6 m rejected as implausible. Mapillary not used — NPS text/photos
sufficient.

## Judge reviews

# Judge review — 94000169 Golden Rod Grange No. 114
Judge agent: separate judge
Scores: M/O/F/Mat/FP = 4/5/4/3/5 = 4.2
Final scores: 4/5/4/3/5 = 4.2
Verdict: PASS
Largest discrepancy: Brick foundation and single-flue brick chimney use the dark slate accent colour; recolour those elements brick red-brown.
footprintProblem: none
Identity scrutiny: assumptive flag is overcome by exact size convergence (176.0 m2 footprint vs 60x32 ft = 178 m2 nomination), 9.2 m distance, next candidate 236 m away, and N-S axis with east facade to road.
Two-story low-pitched gable hall matches photos; east central double door/sign/hood/steps, paired lower and five upper windows, north stairhall door, boarded south upper casings, privy projection, flagpole and rear fire escape are all present with regular bay rhythm.
Roof rise is slightly shallow versus the gable-end photos and the flagpole is horizontal rather than diagonal, minor silhouette points.
White clapboard and dark asphalt roof are correct; only the brick-colour error above lowers materials.
