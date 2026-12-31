---
nrhp_ref: 06000422
name: Holt, Lemon Wond, House
state: hawaii
county: Honolulu
city: Honolulu
address: 3704 Anuhea St.
gers_id: 1cb19548-563a-49a9-bec5-d120e523d35c
status: held
held_reason: "merged/oversize footprint (28.7 m vs 13.1 m house); modelled segment position inferred"
footprint_problem: too-big
lon: -157.79237312
lat: 21.284380719999998
eave_height_m: 5.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000422.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000422.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000422
quality:
  verdict: HELD
  mean: 3.00
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "merged/oversize footprint (28.7 m vs 13.1 m house); modelled segment position inferred"
  review_status: "independent re-judge after stage-5 fix (rejudge-1.json); see JUDGE.md"
  evidence_label: "digitized-text+photos-viewed"
sculpt: sculpt.py
anchor:
  lon: -157.79237312
  lat: 21.284380719999998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000024f895bd5bb963c0175234c5d2483540efe1372a5cb963c0550cfc4dcd48354025fecd305ab963c0b94cf2c8c44835405b142cc459b963c051137d3eca48354024f895bd5bb963c0175234c5d2483540
  bbox: [-157.7925006, 21.2842527, -157.7922078, 21.2844661]
publishable: false
---

# 06000422 - Holt, Lemon Wond, House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 4,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered with `pipeline/render_gltf_png.py` (`render.png`) and
compared with nomination evidence. No generic generator, no photo textures.
Materials status: digitized Text+Photos PDFs; photos viewed. Quality verdict HELD at stage 3 (prior mean 2.80); stage-5 fix pending independent re-judge.

## Evidence

Two-story Fantasy Picturesque/Tudor house 43x34ft on lava-rock foundation, high-pitched lateral gable flaring at eaves, off-center portico with skewed gable + half-timbering, enclosed wrap lanai one side, 3 casements other side, shed dormers front/rear, clapboard walls, composition shingles. Photos viewed (front south, entry SW, sides).

## Match decision

Point-in 8668c51a (74m2 rotated square, score90) REJECTED: contradicts 43x34ft (136m2) plan; likely cottage/roof fragment NE of house. Chosen 1cb19548 (308m2, 8.5m SW): width 10.8m = 34ft depth, long axis NW-SE parallel Anuhea St/front SW, but length 28.7m is merged/oversize (neighbour west); modelled 13.1m segment centred near NPS point, flagged merged.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py).
2. Openings/features: documented doors/windows/porch-lanai/tower features.
3. Materials/refinement: trim bands, pilasters/posts/steps, palette.
4. Independent judge gate: HELD, mean 2.80 (pass bar mean>=3.5, none<3, footprint>=3). Largest discrepancy: Blank gable/side elevations and a token corner portico replace the picturesque front: skewed portico gable, half-timbering, lanai and side windows. Full scores/fix instructions in JUDGE.md.
5. Fix round (stage-5, addressing the judge's largest discrepancy): Opened both gable/side elevations (French doors, casements both floors, enclosed wrap-lanai sliding sets with redwood panels below continuing around the east side); portico rebuilt open on hewn timber posts with a skewed gable, curvilinear half-timber strips, scalloped bargeboard discs and the plank door with three diagonal keep windows; main roof rebuilt as a flared-eave lateral gable; dormers are now shed-roofed with casement pairs; lava-rock foundation thickened with rock blocks and lattice-screened openings. Retaining wall/24-step approach not modelled: they fall outside the merged footprint width. Regression/detail pass: window/opening grids kept regular, silhouette details checked against nomination text/photos, no complexity added without evidence. No new verdict or score set here; independent re-judge follows.

## Palette / heights

Eave 5.6 m, total 8.6 m (evidence in sculpt.py/README above).
Wall [0.9, 0.88, 0.8, 1], roof [0.32, 0.3, 0.3, 1], accent [0.35, 0.25, 0.18, 1], texture clapboard.

## Gaps

Footprint problem: merged. merged footprint; house segment inferred; stage-5 fix pending re-judge. Colours from photos/text as
noted; interior and non-modelled contributing/ancillary structures excluded
where stated in match decision.
