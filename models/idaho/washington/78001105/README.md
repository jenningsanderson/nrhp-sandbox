---
nrhp_ref: '78001105'
name: Galloway, Thomas C., House
state: idaho
county: washington
city: Weiser
address: 1120 E. 2nd St.
gers_id: e2826556-24bf-49de-b56b-39843b264557
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.96661615
lat: 44.252706475
eave_height_m: 6.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001105.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001105.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001105
sculpt: sculpt.py
anchor:
  lon: -116.96661615
  lat: 44.252706475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000041367f02de3d5dc025d0bb0c5a204640ac76a801de3d5dc04992318859204640a6e4e665de3d5dc0b4d25a8759204640be26b561de3d5dc00ac9b8985520464001254fa3da3d5dc0458545a0552046401f8315a7da3d5dc0f08ee78e59204640f428a61cdd3d5dc07311df8959204640bf88111ddd3d5dc04f4f690e5a20464041367f02de3d5dc025d0bb0c5a204640
  bbox:
  - -116.9666991
  - 44.2526122
  - -116.9664696
  - 44.2527483
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001105 — Galloway, Thomas C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1900 two-story brick late Queen Anne/Colonial, central five-sided dormer octagonal peak, Doric columned balustraded porch west facade (footprint porch strip north), two-story bay south corner mock tower peaked roof, beveled leaded transoms west + north bay, oval-window oak door, south side entry porch + sleeping porch, dormers pair north/south, hip roof. Photo NW: brick, porch, tower bay, dormers, chimney.

## Match decision

Point-in-footprint e2826556 score90, 18.2x15.0m; main block + porch strip as footprint.
Candidate score 90.0, dist 0.0m, area 249.3m2, evidence ['point-in-footprint', 'dist 0.0m'].
Anchor = footprint ring vertex-mean (-116.96661615, 44.252706475), never the NRHP point [-116.96656594599995, 44.252663847000065].
Duplicate GERS: none in this tranche for this footprint.

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 0.3deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers/crosses
   as documented; lettering not modelled.

Heights eave 6.6 m / total 11.4 m from nomination stories/dimensions and photo proportion.
Wall [0.52, 0.28, 0.2, 1], roof [0.32, 0.3, 0.28, 1], accent [0.86, 0.84, 0.78, 1], texture brick — documented material colours.
Gaps: unseen elevations plain from footprint/text; B&W photos do not document paint colour where
nomination is silent. Mapillary not used — NPS/SHPO text/photos were sufficient.

Stage-5 fix (judge defects): plain dark accent sash/picture/arch openings via local seated-box helpers (outward from model centre, no X/star fan muntins), central five-sided dormer with octagonal peak and sash, two-storey mock-tower bay sash both faces, Doric porch entablature and balustrade, east/south rhythm. Wall material carries baseColorFactor over light pattern texture; flat roofs roof-coloured where applicable. Candidate = `rounds/stage-5.gltf`; status remains held pending re-judge.

## Judge reviews

# Independent judge — stage-3 — 78001105 Galloway, Thomas C., House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 rotations (azimuth 45/135/225/315) and compared with cache-tranche2-7 nomination Section 7 text and Photos sheets (100000958: photos inside Text PDF, Photos PDF placeholder; 100011321: SHPO substitute, NPS placeholder). Wall colour judged from embedded texture average/sculpt palette. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see footprintProblem).

## Scores
- massing/roof: 3
- openings/bays: 2.5
- features: 2.5
- materials/color: 3.5
- footprint fit: 3.5
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Five-sided dormer/octagonal peak, two-story mock-tower bay and Doric balustraded porch do not read (thin canopy), dormer pairs tiny, windows X sash vs NW photo.

## footprintProblem
merged — point-in-footprint 18.2x15.0 m incl. porch strip; capped at 3.5

Two-story brick hip-roof massing, porch columns and chimney broadly match.

## Independent re-judge — stage-5

Method: independent re-judge (not sculptor); rendered `rounds/stage-5.gltf` in 4 rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text/photos in cache-tranche2-7 and README match record; regression-checked against prior stage-3 scores (mean 3.00). Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint capped <3 for too-big/too-small/unsure-match/wrong-building, identity-unproven capped.

Final scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Five-sided dormer and mock-tower bay still do not read; dormer windows float in oversized hip roof
footprintProblem: one-of-several
