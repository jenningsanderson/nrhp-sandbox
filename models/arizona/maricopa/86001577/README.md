---
nrhp_ref: '86001577'
name: City Hall and Jail
state: arizona
county: maricopa
city: Wickenburg
address: 117 Yavapai
gers_id: ddab7ac7-7a9f-442b-bccc-f6b6096a9062
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.73104310625
lat: 33.97017854375
eave_height_m: 3.4
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001577.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001577.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001577
sculpt: sculpt.py
anchor:
  lon: -112.73104310625
  lat: 33.97017854375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000940e7b46c72e5cc0ac89aa0430fc4040d762015dc52e5cc06227614b34fc40402855ec79c82e5cc007fe012038fc4040e0fb766dca2e5cc033eb7bc333fc4040aa865858cb2e5cc0c71ae4e434fc4040a367c416cc2e5cc06fefbf3a33fc4040ced20440cb2e5cc04c33823232fc4040445cefedcc2e5cc071d355702efc40407a19c572cb2e5cc031bced9d2cfc404062331bbfcb2e5cc09611cdf22bfc404069f926f2c92e5cc026ec91bc29fc4040b77f65a5c92e5cc0745bc75d29fc4040d4957439ca2e5cc06380441328fc40405e85ef58c72e5cc07c444c8924fc4040b94f8e02c42e5cc0e40a39002cfc4040b82c150ac72e5cc0eeee01ba2ffc4040940e7b46c72e5cc0ac89aa0430fc4040
  bbox:
  - -112.7312579
  - 33.969865
  - -112.7307135
  - 33.9704628
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001577 — City Hall and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Text PDF not digitized; Photos PDF form+photo read: ca.1906 1-story Neo-Colonial City Hall/Jail, 30x25ft, painted brick, hip roof wood shake, box cornice, central entry with toplight (sidelights infilled), wood fixed windows partially infilled, roof ridge cap with finials, brick corbel cornice and water table, rear addition.

## Match decision

Chosen GERS `ddab7ac7-7a9f-442b-bccc-f6b6096a9062` v2, score 24.1, dist 15.9 m,
area 1688.2 m², sources OpenStreetMap, Microsoft ML Buildings.
Nearest candidate is merged Wickenburg Town Hall complex (1688m2, score24.1, dist15.9m); historic 9.1x7.6m block shrunk to documented dims at east side of footprint toward NRHP point. identity_held.
Anchor = footprint ring vertex-mean (-112.73104310625, 33.97017854375), never the NRHP point [-112.73062418999996, 33.97035795800008].
Identity: identity_held merged-complex segment.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 53.2°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): rear addition modelled as distinct lower volume, second corbel band; painted-brick wall colour/texture now encoded. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.88, 0.84, 0.76, 1] (brick), ROOF [0.42, 0.36, 0.3, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 3.4 m / total 5.7 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001577 City Hall and Jail

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3.5/3/3/3/1.5 = 2.80
Verdict: HELD
Largest discrepancy: merged 1,688 m2 Town Hall complex footprint vs documented 30x25 ft (about 70 m2) historic block; model is a shrunk segment inside it, identity_held
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Evidence (Photos form+photo, Text not digitized): 1-story Neo-Colonial, painted brick, hip wood-shake roof, box cornice, central entry with toplight and infilled sidelights, partly infilled fixed windows, ridge finials, corbel cornice/water table. Front render shows hip massing, central door/toplight, flanking windows and pale infill panels, steps and cornice/water-table bands; opposite render is a regular 3-window elevation. Roof/wall palette reads pale painted brick with brown shake, though the glTF 'wall' material carries no baseColorFactor so the README wall colour is not actually encoded and only coincidentally reads right. Rear addition is not legible as a distinct volume.

## Regression / detail check
Windows are regular rectangles with no overlap or irregular complication; finials are small cones on the ridge (not a spire/statue), no signage, chimney or dormer is invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3.5/3/3.5/3.5/1.5 = 3.00
Verdict: HELD
Largest discrepancy: merged 1,688 m2 Town Hall complex footprint vs documented 30x25 ft historic block; shrunk segment inside it, identity_held unchanged
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Stage-5 rear addition now reads as a distinct lower volume and a second corbel band was added; wall baseColorFactor [0.88,0.84,0.76] is encoded (stage-3 had none) and renders pale painted brick as documented, with brown shake hip roof. Central toplight entry, infilled sidelights/panels, cornice/water table and ridge finials remain. No GERS/footprint change, so identity cap stands.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
