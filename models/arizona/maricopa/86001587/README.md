---
nrhp_ref: '86001587'
name: Safeway Pay 'n Takit
state: arizona
county: maricopa
city: Wickenburg
address: 42 N. Tegner
gers_id: 406e2253-3410-4501-91d2-6f137ddfab1f
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.72947623333334
lat: 33.96944505
eave_height_m: 4.3
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001587.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001587.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001587
sculpt: sculpt.py
anchor:
  lon: -112.72947623333334
  lat: 33.96944505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003b191c25af2e5cc08d727a281bfc40407670b037b12e5cc0b1c45e8319fc40403bb7bf69b02e5cc0eee87fb916fc4040ff8469ceb02e5cc0b3d0ce6916fc4040b83764a8af2e5cc00ecc1b7112fc4040b9122631ad2e5cc0ba51bf6614fc40403b191c25af2e5cc08d727a281bfc4040
  bbox:
  - -112.7295665
  - 33.9693128
  - -112.7293208
  - 33.9695788
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001587 — Safeway Pay 'n Takit

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Safeway Pay 'n Takit 1929 commercial 130x30ft, cast-in-place concrete frame stucco, flat roof parapet with S-tile, aluminum fixed windows, side entry, 2-bay storefront, metal awning; photo (Western Auto) shows rounded corner, pale sign band on parapet, full glass storefront.

## Match decision

Chosen GERS `406e2253-3410-4501-91d2-6f137ddfab1f` v2, score 34.9, dist 5.1 m,
area 363.9 m², sources OpenStreetMap, Microsoft ML Buildings.
Score34.9 dist5.1m 364m2 L vs documented 39.6x9.1m; modelled 24x8m range inside footprint. identity_held (dims).
Anchor = footprint ring vertex-mean (-112.72947623333334, 33.96944505), never the NRHP point [-112.72952029299995, 33.96929138000007].
Identity: identity_held dimension mismatch.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at -64.2°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): stucco wall colour encoded; true rounded corner (quarter-arc walls/parapet/coping, curved glass) replacing square pier, range lengthened/deepened to 25.1x9.1 m (documented depth; 39.6 m length cannot fit footprint), side entry. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.9, 0.85, 0.74, 1] (stucco), ROOF [0.82, 0.78, 0.7, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 4.3 m / total 5.2 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001587 Safeway Pay 'n Takit

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: modelled 24x8 m range inside 364 m2 L footprint vs documented 130x30 ft (39.6x9.1 m), identity_held dimension mismatch
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: cast-concrete/stucco commercial, flat roof, parapet with S-tile, aluminum fixed windows, side entry, 2-bay storefront, metal awning; photo shows rounded corner, pale sign band and full glass storefront. Renders show flat parapeted block, storefront/awning on the opposite view and blank sign band, but length is well short of documented, rounded corner is a crude square pier, and S-tile coping is only a trim band. Stucco reads pale correctly though glTF 'wall' has no baseColorFactor.

## Regression / detail check
Storefront and side windows are regular; blank sign band correctly has no WESTERN AUTO lettering, no chimney/dormer/spire invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3.5/3/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: modelled 25.1x9.1 m inside 364 m2 L footprint vs documented 130x30 ft (39.6x9.1 m); length cannot fit, identity_held
footprintProblem: too-small

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
True rounded corner (quarter-arc walls/parapet/coping, curved glass) replaces square pier and is visible in render; range lengthened/deepened to documented depth, side entry added. Wall [0.90,0.85,0.74] encoded warm stucco; S-tile coping still a trim band, blank sign band unlettered.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
