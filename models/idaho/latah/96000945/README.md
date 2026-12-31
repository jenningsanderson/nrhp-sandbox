---
nrhp_ref: '96000945'
name: Kappa Sigma Fraternity, Gamma Theta Chapter
state: idaho
county: latah
city: Moscow
address: 918 Blake St.
gers_id: 920d18a3-2ba0-49d6-b3b8-fa92118c83d0
overture_version: 2
status: held
held_reason: held pending review
lon: -117.00799075
lat: 46.72633323
eave_height_m: 8.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000945.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000945.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000945
sculpt: sculpt.py
anchor:
  lon: -117.00799075
  lat: 46.72633323
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000a76fe36080405dc06114a9d5fc5c474081e6183584405dc0a2d524d3fc5c4740b686ad3484405dc05c430477fb5c47400a0f3fa484405dc05c430477fb5c4740aaeffca284405dc0f3b85e89f65c474039f29b1d84405dc08878358af65c47406f92301d84405dc0c4c43071f55c4740353e384481405dc0ee43de72f55c4740ff9da34481405dc082e90f28f65c4740b290ca5e80405dc017a9e628f65c4740a76fe36080405dc06114a9d5fc5c4740
  bbox:
  - -117.0080958
  - 46.7262403
  - -117.0078351
  - 46.7264659
publishable: false
footprint_problem: none
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000945 — Kappa Sigma Fraternity, Gamma Theta Chapter

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-and-one-half-story Neoclassical red-brick house facing west, full-facade porch six plain wooden Doric columns painted white, roof-line balustrade, five pedimented dormers on moderately pitched side-gabled roof, massed box plan, symmetrical seven-rank facade: three tall windows flank center door, seven windows across second floor, blind brick arches/keystones over ground windows (plain flat sash), ground casements sixteen panes, second double-hung six-pane with three-part windows center and flanking, dormer casements with arched transoms, paneled door sidelights, rear plainer sash and two dormers, brick quoins, stepped brick chimneys north/south ends. Photos front west face, looking north, back, side.

## Match decision

Named Kappa Sigma footprint 19.9x24.9m, 7.0m from point, west facade/porch side matches; Kappa Delta candidate rejected by name. Chosen 920d18a3-2ba0-49d6-b3b8-fa92118c83d0 v2 score 33.0, dist 7.0 m,
area 466.5 m2. Anchor = footprint ring vertex-mean (-117.00799075, 46.72633323),
never the NRHP point (-117.00793430099998, 46.726176801000065).
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 8.0 m / total 11.2 m from nomination form, documented dimensions
and photo proportion. Wall [0.5, 0.24, 0.18, 1], roof [0.34, 0.32, 0.3, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 96000945 Kappa Sigma Fraternity, Gamma Theta Chapter

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 3.5
- footprint fit: 3.5
- mean: 3.50

## Verdict
PASS

## Largest discrepancy
Five pedimented dormers render tiny/flush on an oversized roof plane and facade sash is partly hidden behind the porch entablature; quoins/blind arches absent.

## footprintProblem
none

Six-column full-facade porch, symmetrical brick facade, balustrade and end chimneys match photos; borderline pass.
