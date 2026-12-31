---
nrhp_ref: '78000062'
name: Crompton Free Library
state: rhode-island
county: Kent
city: West Warwick
address: Main St.
gers_id: d64ecad4-9588-411f-9017-dcd055486013
overture_version: 2
status: finished
lon: -71.5232226
lat: 41.686400983333336
eave_height_m: 3.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000062
sculpt: sculpt.py
anchor:
  lon: -71.5232226
  lat: 41.686400983333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000c033ebd67ce151c043b8b87cdad74440736ec9607be151c0cc8756ddd9d74440c181dab97ae151c01ed66542ddd74440190687727de151c08281316cded74440e3ef28df7de151c0a71bcd36dcd74440d8309e9c7ce151c04e603aaddbd74440c033ebd67ce151c043b8b87cdad74440
  bbox:
  - -71.5233076
  - 41.6863362
  - -71.5231156
  - 41.6864753
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: c5aa9676-f30b-4178-88e5-62e58fc1d84d
  judge_agent: b5b6f7d0-724d-447c-a049-968aa57275e5
  fix_agent: 49e82177-ba9c-47ff-b031-b377dcaa5c06
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000062 — Crompton Free Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000062.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1876 balloon-framed one-storey (steep picturesque gable gives 1.5-storey appearance), granite foundation, clapboard + vertical boarding at ends above window level, barn red with white trim; slender brick chimney at south end (photo 1).
- Originally oblong 35x22ft long axis north-south; 1952 one-storey gabled extension at north-west/rear corner giving L shape.
- Street (east) elevation: entrance near south end under peaked projecting Gothic hood above eaves, two well-spaced windows under bracketed roof projection; north end jerkin-head over large high triple window, south end steep hip hood over two low windows.

## Match decision

REASSIGNED to candidate 1 (d64ecad4) name-sim 1.00 'Crompton Free Library' dist 149.8m from NPS point, area 142.1m2, L-plan 12m street frontage x 7.8m main width + NW extension converging with 35x22ft + 1952 L extension and 1679 Main St published location (41.68639,-71.523306 approx). Rejected candidate 0 (8023e63a, score 38.7 dist 1.3m) 24x19m/455m2 rectangle: far too large for documented 35x22ft library, wrong identity despite point proximity.
Chosen GERS d64ecad4-9588-411f-9017-dcd055486013 (Overture version 2, area 142.1m2).
Anchor = footprint ring vertex-mean (-71.5232226, 41.686400983333336), never the NRHP
point (-71.52358487999999, 41.685024190000036). Mapillary panorama search was
checked where identity was in doubt (Greene/Bowen: 0 panoramas in radius, so
no Mapillary imagery used; no attribution owed).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.6m /
   total 7.6m from documented storeys/form and photos
   (Overture height: 4.903378963470459).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text.

## Stage 5 (fix round, 2026-12-30)

Judge HELD 3.20; largest first: custom pentagonal roof slopes giving a
jerkin-head (clipped gable) north end over the triple window and a steep
hip-hood south end over the low windows, replacing plain gables. Slim tall
brick chimney, granite-grey foundation, vertical-boarding strips at both
ends above window level, Gothic hood posts, extra extension window.
Regression: plan bbox unchanged (height +0.35 m is the taller chimney),
window rhythm regular, no spire/finial invented. `rounds/stage-5.gltf` =
candidate, verified with `~/.local/bin/uv run python sculpt.py`; re-rendered
`judge-render.png`. Awaiting independent re-judge; no new score claimed,
front matter unchanged.

## Judge reviews

# Judge review — 78000062 Crompton Free Library

Independent critical judge (did not sculpt). Scored against nomination
Section 7 text + photos in cache-kent-4 and `judge-render.png` rendered
from `candidate.gltf` with `pipeline/render_gltf_png.py`; `README.md` and
`sculpt.py` read. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Note: judge renderer shows textured wall material as beige (it ignores
baseColorTexture); materials scored from sculpt.py WALL/TEXTURE values.

Final scores: 3/3/2.5/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: Jerkin-head north end and steep hip hood south end are modelled as plain gables, losing the bonneted picturesque silhouette in both photos
footprintProblem: reassigned

## Per-category justification

- Massing/roof 3/5: Steep 1-storey gable main block (eave 3.6/ridge 7.6 m) + lower NW extension giving L-plan matches 35x22 ft original + 1952 extension. Deductions: main block 12.0x7.8 m is oversize vs documented 10.7x6.7 m; both ends plain gables (see largest discrepancy); extension roof form generic.
- Openings/bays 3/5: East street elevation door near south end + two well-spaced windows, north high triple window (centre taller), south two low windows all as documented and regular. Deductions: west/rear elevation sparse (3 windows), extension openings minimal, no vertical-boarding end treatment above window level.
- Features 2.5/5: Peaked Gothic entrance hood (small gable slab), steps, brackets under eaves and corner boards present. Deductions: hood lacks projecting Gothic profile/posts; bracketed roof projection over east windows is only a trim band; slender brick chimney is present but white (accent) and squat-capped, not the tall brick accent in photo 3.
- Materials/color 3.5/5: Barn-red clapboard wall texture (0.48,0.16,0.13) with white trim is correct in sculpt.py (judge render shows wall texture as beige - renderer ignores baseColorTexture). Deductions: chimney and foundation band use white accent instead of brick/granite; roof dark grey acceptable for asphalt shingle.
- Footprint fit 4/5: Model exactly fills L footprint (main u -0.4..7.4/v -5.4..6.6, extension u -7.0..-0.4/v -1.2..6.5); only entrance hood/steps project east, as documented. Plan fit strong.

## Identity assessment

Reassigned but identity confident: exact Overture name 'Crompton Free Library', L-plan/size converge, published Main St location; rejected point-in-footprint candidate is a 455 m2 rectangle far too large for 35x22 ft library. NPS point ~150 m off is a locator error, not wrong building.

## Regression/detail check

No regression stage 1->3; window rhythm regular, triple window centred/taller as photographed. No spire/statue confusion - entrance hood is a hood, chimney a chimney. Complexity if anything too low at gable ends.

## Concrete fix instructions (fix round)

1. Model jerkin-head (clipped gable) north end and hip-hood south end.
2. Recolour chimney brick red-brown and foundation granite grey; slim/tall chimney profile.
3. Add vertical boarding at ends above window level and proper Gothic hood posts/profile.

## Re-judge (stage-5, independent, 2026-12-30)

Independent re-judge (did not sculpt stage-5). Evidence: prior JUDGE/README/
sculpt.py, nomination Section 7 + photos in cache-kent-4, `judge-render.png`;
candidate.gltf hash-identical to rounds/stage-5.gltf. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Scores are
massing/openings/features/materials/footprint. Renderer ignores
baseColorTexture (walls beige); materials scored from sculpt.py values.

Re-judge scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Main block remains oversize vs documented 35x22 ft
(footprint-driven) and the Gothic entrance hood is still a small gable slab
on posts rather than the projecting photographed hood
footprintProblem: reassigned

- Massing/roof 3.5/5: Jerkin-head (clipped gable) north end and steep hip-hood
  south end now give the bonneted picturesque silhouette in both photos;
  lower NW extension retained. Deduction: 12.0x7.8 m main vs 10.7x6.7 m text.
- Openings/bays 3.5/5: East door + two windows, north high triple window
  (centre taller), south low pair, extra extension window; rhythm regular.
- Features 3/5: Slim tall brick chimney, Gothic hood posts, eave brackets,
  corner boards, steps. Deductions: hood profile coarse; vertical-boarding
  strips are trim-white, where photos show boarding in wall colour.
- Materials/color 3.5/5: Barn-red clapboard (0.48,0.16,0.13), white trim,
  brick chimney, granite-grey foundation, dark roof.
- Footprint fit 4/5: Both wall rectangles 100% inside the L footprint; only
  hood/steps project east as documented. Reassigned-by-name identity stands.
- Regression/detail: Plan bbox unchanged, height +0.35 m is the taller
  chimney; windows regular, triple window centred/taller, no spire/finial
  invented. White boarding strips are the one added-detail colour error.
