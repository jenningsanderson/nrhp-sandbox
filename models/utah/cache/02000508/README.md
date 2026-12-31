---
nrhp_ref: 02000508
name: Richmond Interurban Depot
state: utah
county: cache
city: Richmond
address: 196 West Main
gers_id: 659f0e06-be9c-4fe8-bcf3-8d9255991d6f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.81412792500001
lat: 41.9141317625
eave_height_m: 4.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000508.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000508.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000508
anchor:
  lon: -111.81412792500001
  lat: 41.9141317625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000175f590e19f45bc0b1cc11e802f544402fa1270a19f45bc0dffc868906f5444063354c231cf45bc01ab9139106f544401553e9271cf45bc076864e7402f5444069b004ad1bf45bc04c07a17202f544407bede3b21bf45bc0d8e8e62cfdf44440c35d62d119f45bc05b6bde27fdf44440e7c017cb19f45bc0db4bbfe902f54440175f590e19f45bc0b1cc11e802f54440
  bbox:
  - -111.8142185
  - 41.9139757
  - -111.8140283
  - 41.9142629
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000508 — Richmond Interurban Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

One-story rectangular yellow-brick depot 46x30 ft, hipped roof, 4-ft bay window projection on west front facade, original sash windows, centre + south chimneys, freight door east (bricked). Photos p.1 viewed (west facade, bay right of centre). Trace is merged/oversize to south; depot modelled in north portion only, south trace not filled.

## Match decision

Nearest candidate 10.6 m, score 29.4 (<34), margin 7.7; <=25 m rule, size/orientation convergence for depot in north part of merged trace; identity held.
Anchor = footprint ring vertex-mean (-111.81412792500001, 41.9141317625),
never the NRHP point [-111.81397982399994, 41.91398090600006]. Footprint 380.5 m2,
dist 10.6 m, score 29.4, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 6.6 m. 1-story, 12ft ceilings; eave 4.4/ridge 6.6 from photo; Overture h 4.52.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Shrunk to documented 46x30ft (14.0x9.1m) in north of merged trace, west bay window made projecting with hip cap/brackets, centre+south chimneys repositioned, east freight door enlarged with platform.

Could not fix: Identity still held (merged trace); cache does not prove parcel identity.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [17.0, 7.2, 9.8] m, ymax 7.2 m,
658 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 02000508 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 + Section 7; identity-held, cache does not prove identity. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 2/3/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Identity held and trace merged: model is near-square (bbox 16.3x15.3 m) vs documented 46x30 ft (14.0x9.1 m) depot; west bay-window projection barely readable.
footprintProblem: merged
Fix instructions: Confirm identity/parcel first; then model only the 46x30 ft depot volume in the north trace, with projecting west bay, centre+south chimneys, freight door east.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 118 -> stage2 416 -> stage3 576 (monotonic detail add, no stage-4 geometry change by judge). Bbox [16.3, 7.2, 15.3] m (x/y/z), ymax 7.2 m. Palette wall/roof/trim/accent = [[0.72, 0.58, 0.38], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity held on a merged trace; modelled depot bbox 17.0x9.8 m still exceeds documented 46x30 ft (14.0x9.1 m), and tan walls are paler/yellower in the photo.
footprintProblem: merged
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 576 -> stage5 658; bbox [17.0, 7.2, 9.8] m (x/y/z), ymax 7.2 m; palette [[0.72, 0.58, 0.38], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: West bay projection, hip roof and chimneys now read at az180, but cache does not prove parcel identity.
