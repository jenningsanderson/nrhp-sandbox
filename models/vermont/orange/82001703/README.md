---
nrhp_ref: '82001703'
name: Stratton's Inn
state: vermont
county: Orange
city: Brookfield
address: E of Brookfield on East St.
gers_id: 17da1414-311e-48a3-8151-ad96d5d6abd7
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Four-bay side elevations,
  open garage porch, west shed, rear kitchen entrance, five-light transom and cornerboards address the
  stage-3 discrepancy with no regression to hip-roof/central-chimney massing or white clapboard; still
  held because the garage's three arched bays are barely readable in the render (porch reads as posts/slit
  openings, garage side largely blank), sash are plain brown planes without 12/12 detail, and identity
  remains assumptive 43.5 m from the NRHP point on a merged house+garage outline.
lon: -72.58358125
lat: 44.04742703333333
eave_height_m: 6.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001703.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001703.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001703
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Four-bay side
    elevations, open garage porch, west shed, rear kitchen entrance, five-light transom and cornerboards
    address the stage-3 discrepancy with no regression to hip-roof/central-chimney massing or white clapboard;
    still held because the garage's three arched bays are barely readable in the render (porch reads as
    posts/slit openings, garage side largely blank), sash are plain brown planes without 12/12 detail,
    and identity remains assumptive 43.5 m from the NRHP point on a merged house+garage outline.
  sculptor_agent: ae616ac0-f94b-4982-af91-59cf33b9098b
  judge_agent: independent judge (judge-orange-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.5
footprint_problem: assumptive identity, 43.5m from point; merged house+garage outline; house and garage
  modelled as separate blocks inside
sculpt: sculpt.py
anchor:
  lon: -72.58358125
  lat: 44.04742703333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000f0a88cda582552c0c3407c050e064640a353fc84582552c08b8ba372130646401499147a582552c0f6b12726140646406eb36785582552c01f31d52714064640ddefabcd5a2552c0490ca77114064640a2bd55325b2552c0169bfb500e064640f0a88cda582552c0c3407c050e064640
  bbox:
  - -72.5836912
  - 44.0473029
  - -72.5835252
  - 44.0474989
publishable: false
---

# 82001703 — Stratton's Inn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; judged HELD, mean 3.1, see
`JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest
discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and
rendered with `pipeline/render_gltf_png.py` against the nomination evidence
(regression check in `JUDGE.md`). **Pending independent re-judge; no
stage-5 score claimed. Status held.**

## Evidence

Stratton's Inn/Tavern c.1795-98, two-story Federal central-chimney plan, ~38x31ft, wood frame clapboard, five-by-four bays, central entrance east with splayed lintel/cornice + five-light transom, side entrances west/south, high hip roof pierced by large central chimney (12x12ft in cellar tapering), cornerboards/frieze/molded box cornice, 12/12-appearing sash, stone foundation, 1890s shed west, 1963 three-bay garage SW corner gable roof matching pitch with open porch three arched bays (Sec.7). Photos 1-4 viewed (east front, garage left, entrance detail).

## Match decision

assumptive nearest 43.5m (score 0, beyond scoring radius) east of NRHP point on East St, elongated 239m2 outline consistent with house+SW garage merged; next candidates 121m+ rejected; identity flagged assumptive. Anchor = footprint ring vertex-mean (-72.58358125, 44.04742703333333), never
the NRHP point (-72.58422551899997, 44.047394577000034).
Footprint problem: assumptive identity, 43.5m from point; merged house+garage outline; house and garage modelled as separate blocks inside.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.0m,
   total 10.0m. Eave 6.0m, high hip ridge 9.2m, massive central chimney 10.0m; Overture height 5.1m below eave, not used. Garage eave 3.2m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks. Stage-5 fix: Side elevations corrected from three to the documented four bays (five-by-four), south entrance taking one lower bay; 1963 garage porch rebuilt as an open three-arched porch (piers, spandrel, shed roof, recessed arched garage bays) replacing the solid connector box with glazed arches; added the 1890s single-pitch west/rear shed, rear kitchen entrance, five-light transom with splayed lintel, and cornerboards. Assumptive identity / merged outline remain flagged. Candidate bytes 215608, sha256 e345bfd4c1e61b2eb014f422e42ec8dcbd128de2edc2821585ebb09b82234a34.
