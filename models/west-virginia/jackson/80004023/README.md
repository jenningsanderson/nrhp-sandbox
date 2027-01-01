---
nrhp_ref: '80004023'
name: Armstrong House
state: west-virginia
county: jackson
city: Ripley
address: 315 North St.
gers_id: 14dbc22f-3348-4820-8ece-bf76ba230dfb
overture_version: 4
status: finished
held_reason: null
lon: -81.7141305875
lat: 38.820141025
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004023.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004023.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004023
anchor:
  lon: -81.7141305875
  lat: 38.820141025
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000c1b9d0a6b46d54c0f649496afc68434091bccee1b56d54c03d10b45dfc684340328683ceb56d54c016d1c0d9f76843408d1f741ab36d54c0b1c398f4f768434027fb4223b36d54c039fd8f02fa68434045fa48a5b36d54c0bc7f87fdf9684340c27751aab36d54c0fcdea63ffb684340443cc8a1b46d54c097a36c36fb684340c1b9d0a6b46d54c0f649496afc684340
  bbox:
  - -81.7142262
  - 38.8200638
  - -81.7140566
  - 38.8202031
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004023 — Armstrong House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Greek Revival brick house c.1848, single-pile two-story rectangle with two-story rear ell (modified T) and late two-story shed addition, five-bay front, centre trabeated doorway with 7-light transom and sidelights, interior end chimneys, paired gable-end openings, dentil brick cornice, 6/6 sash, stone lintels/lugsills, ashlar foundation, white-painted brick, standing-seam tin roof, front porch removed. Photo: white 5-bay front, dark shutters, low gable.


## Match decision

Dist 3.8 m score 36.2, 175.1 m2 T footprint; accepted.
Anchor = footprint ring vertex-mean (-81.7141305875, 38.820141025),
never the NRHP point [-81.71425786499998, 38.82011223500007]. Footprint 175.1 m2,
dist 3.8 m, score 36.2, sources ['Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche flags for shared/wrong claims).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.6 m, total 9.0 m from nomination
description + photo proportion; Overture height 4.3940324783325195 not used as eave.

## Review

Pending independent judge; sculptor did not self-judge. Status held.

## Judge reviews

# JUDGE — 80004023 Armstrong House

Independent judge (did not sculpt). Evidence: Nomination Text/Photos in cache-wv6, README evidence/match, render-80004023.png, sculpt.py inspected. Pass bar: mean >=3.5, no category <3, footprint fit >=3.

| Category | Score /5 | Notes |
|---|---|---|
| Massing/roof | 3.5 | Two-storey single-pile block with rear ell and shed addition, low gable roofs and interior end chimneys; ell roof junction heavy in render. |
| Openings/bays | 3.5 | Five-bay front with centre door and paired gable-end openings regular; 6/6 sash divisions, shutters, transom/sidelights absent, windows read as narrow dark slots. |
| Features | 3.0 | Dentil cornice band, steps and chimneys present; stone lintels/lugsills and trabeated doorway surround token. |
| Materials/color | 4.0 | White-painted brick and grey standing-seam tin roof match photo; foundation trim pale. |
| Footprint fit | 3.5 | 175.1 m2 T footprint, dist 3.8 m score 36.2; modified-T plan with ell/addition converges. |

Final scores: 3.5/3.5/3.0/4.0/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Facade rhythm is right but sash, shutters and doorway transom/sidelights are missing, leaving dark slots.
Specific fix instructions:
- Optional polish: widen sash slightly with 6/6 muntin hint, dark shutters per photo, 7-light transom and sidelights at centre door.
- Regression/detail: bay rhythm regular/symmetrical, chimney silhouette correct, no porch (correctly removed), no dormers.

footprintProblem: none
