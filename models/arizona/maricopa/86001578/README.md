---
nrhp_ref: '86001578'
name: House at 160 Apache
state: arizona
county: maricopa
city: Wickenburg
address: 160 Apache
gers_id: eccacc9a-1e08-431a-8d14-05fce4d2d24f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.73273801
lat: 33.96733098
eave_height_m: 3.1
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001578
sculpt: sculpt.py
anchor:
  lon: -112.73273801
  lat: 33.96733098
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000009e066f1e22e5cc09bac510fd1fb4040d3985a00e42e5cc053e0aea8d2fb40408b8a389de42e5cc07defca89d1fb404037161406e52e5cc0caa07f27d2fb4040c113c48ae42e5cc02ff02609d3fb4040d27b197be52e5cc0c37bb372d4fb4040c53df1f7e62e5cc05fd61fbcd1fb404084c42c6ae62e5cc01e0137e6d0fb40405acfb5d4e62e5cc03c629923d0fb4040493ceaf9e42e5cc0e4c6e358cdfb404009e066f1e22e5cc09bac510fd1fb4040
  bbox:
  - -112.7328472
  - 33.9672042
  - -112.7326015
  - 33.9674209
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001578 — House at 160 Apache

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

c.1933 1-story English Period Revival, 30x20ft, frame/stucco, steep gable wood shingles, boxed eaves with purlins at ridge/springer, wood casements, offset-left glass/wood panel entry, concrete stoop, decorative attic ventilator; photo shows front cross-gable and chimney at side gable.

## Match decision

Chosen GERS `eccacc9a-1e08-431a-8d14-05fce4d2d24f` v2, score 36.6, dist 3.4 m,
area 272.0 m², sources OpenStreetMap, Microsoft ML Buildings.
Score36.6 dist3.4m, 272m2 L-shaped merged footprint; documented 9.1x6.1m house modelled inside it toward NRHP point. identity_held (merged).
Anchor = footprint ring vertex-mean (-112.73273801, 33.96733098), never the NRHP point [-112.73272964999995, 33.96744270500005].
Identity: identity_held merged footprint, documented dims.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 47.5°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): purlin ends at ridge/springer of cross- and main gables; stucco wall colour encoded. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.9, 0.85, 0.74, 1] (stucco), ROOF [0.36, 0.28, 0.22, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.1 m / total 6.2 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001578 House at 160 Apache

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3.5/3.5/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: merged L-shaped 272 m2 footprint vs documented 30x20 ft house modelled inside it, identity_held
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Section 7/form: English Period Revival, stucco, steep gable wood shingles, boxed eaves/purlins, wood casements, offset-left entry, concrete stoop, decorative attic ventilator; photo shows front cross-gable and side chimney. Opposite render shows the cross-gable, round attic ventilator, wide casement, paired windows, offset door and stoop; front render is the plainer 4-window side. Purlins at ridge/springer are not modelled. Stucco/roof colours read correctly in render, but glTF 'wall' has no baseColorFactor, so README stucco is not encoded.

## Regression / detail check
Openings stay regular and evenly spaced; chimney is seated at the side gable as photographed, ventilator is a disc not a dormer, no signage or spire-like detail added. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3.5/3.5/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: merged L-shaped 272 m2 footprint vs documented 30x20 ft house modelled inside it, identity_held unchanged
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Purlin ends at ridge/springer of cross- and main gables now present; wall [0.90,0.85,0.74] encoded and renders warm stucco (not default beige), steep wood-shingle gables, round attic ventilator, casements, offset door/stoop and side chimney retained.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
