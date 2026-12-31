---
nrhp_ref: '86001586'
name: Old Brick Post Office
state: arizona
county: maricopa
city: Wickenburg
address: 144 N. Frontier
gers_id: 70aafbe1-811a-4db2-906d-e3c0782865c3
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.73096287142857
lat: 33.969152228571424
eave_height_m: 4.1
total_height_m: 4.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001586
sculpt: sculpt.py
anchor:
  lon: -112.73096287142857
  lat: 33.969152228571424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000080000003b504c83c72e5cc0891a96500bfc40403ccfe9c3c42e5cc075b169a510fc4040b286e695c62e5cc097676f3a13fc4040d4c62297c92e5cc0e1cff0660dfc40402e292d12c92e5cc07cae5ba90cfc40400a360939ca2e5cc0fb4b416d0afc40403a1c02ecc82e5cc0a8f7f99408fc40403b504c83c72e5cc0891a96500bfc4040
  bbox:
  - -112.7310927
  - 33.9690119
  - -112.7307596
  - 33.9693368
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 1.5
  footprint_fit: 1.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86001586 — Old Brick Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged HELD), `stage-5.gltf` (= candidate, fix round).
Status held: stage-3 judged HELD (see JUDGE.md); stage-5 fix awaiting re-judge. Identity/footprint flags unchanged.

## Evidence

Old Brick Post Office 1909-1915 commercial 90x20ft, brick, parapet, segmental-arch wood fixed windows, central entry with transom, single-bay storefront, covered porch log posts, large rear CMU addition; photo shows long brick storefront row under full porch with sign band.

## Match decision

Chosen GERS `70aafbe1-811a-4db2-906d-e3c0782865c3` v1, score 18.2, dist 21.8 m,
area 445.0 m², sources OpenStreetMap.
Nearest 1693m2 merged block rejected; second candidate 445m2 L (dist21.8m) size-converges: 24x6m historic range modelled in its main leg toward NRHP point. identity_held.
Anchor = footprint ring vertex-mean (-112.73096287142857, 33.969152228571424), never the NRHP point [-112.73125145799997, 33.96926702600007].
Identity: identity_held merged/row segment, nearest rejected.

## Model / stages / palette / heights

1. Massing: footprint-rooted range(s) on footprint axes (u at 49.3°),
   roof form per nomination/photos; merged/oversize footprints shrunk to
   documented dimensions inside the footprint where noted.
2. Openings/features: flat dark strip-panels proud of modelled wall planes
   with trim backing and sub-panels ≤1.1 m, dense regular rhythm on all
   elevations, doors/windows per Section 7/photos, no overlap.
3. Refinement: panelized walls/roofs (~1.6 m), parapets/cornices, open
   porch colonnades, chimneys only where documented/photo-evident and seated
   within total height, blank pale sign panels (no lettering), accent
   near-black used for dark glass only.

5. Fix round (stage 5, addressing judge's largest discrepancy within identity/footprint cap): brick wall colour/texture encoded; large rear CMU addition as distinct pale lower volume. Wall material now carries baseColorFactor=WALL with near-white pattern texture (`write_model(..., stage=5, texture_from_stage=5, wall_color_from_stage=5)` in sculpt.py; no shared-library change). No GERS/footprint/anchor change.

Palette WALL [0.56, 0.33, 0.26, 1] (brick), ROOF [0.8, 0.76, 0.68, 1], ACCENT dark glass [0.09, 0.12, 0.16, 1].
Heights eave 4.1 m / total 4.9 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in match
decision and held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient or labelled not-digitized.

## Judge reviews

# Judge — 86001586 Old Brick Post Office

Independent judge (did not sculpt), tranche az8-10. Compared nomination Section 7/form and photos in cache-az8-10, front and opposite renders of candidate.gltf, README palette/match flags, and sculpt.py openings/features. Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Identity-held/merged/inferred flags cap footprint below pass.

Scores: 3/3.5/3/2/1.5 = 2.60
Verdict: HELD
Largest discrepancy: merged/row segment: nearest merged block rejected, second 445 m2 L candidate at 21.8 m with 24x6 m range modelled in its main leg, identity_held; brick colour also lost
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

## Critique
Form/photo: brick commercial, parapet, segmental-arch fixed windows, central entry with transom, single-bay storefront, log-post covered porch, sign band, large rear CMU addition. Front render shows long parapeted range, full porch, arched openings and blank sign panel; opposite is a regular window row. Rear addition is not modelled as a distinct volume and arch shape is only approximated by stacked strips. Brick fails: README WALL is brick red-brown but glTF 'wall' has no baseColorFactor, so walls render pale beige.

## Regression / detail check
Arched openings keep a regular rhythm with no overlap; blank sign panel has no lettering, porch posts match photo, no chimney/dormer/spire invented. No complexity was added without evidence in the stage-3 candidate as rendered; window/opening regularity and silhouette details (signage, chimneys, dormers, finials) were checked against the nomination photos above.

## Re-judge — stage 5 (separate re-judge, not sculptor/judge/fixer)

Compared rounds/stage-5.gltf (= candidate.gltf, verified identical) renders vs stage-3 renders, cache-az8-10 nomination form/Section 7 and photos, and README palette/stage-5 notes. Wall baseColorFactor verified in glTF materials (stage-3 wall had none) and in render. Pass bar mean>=3.5, none<3, footprint>=3; identity caps as before (no GERS/footprint/anchor change in stage 5).

Final scores: 3.5/3.5/3.5/3.5/1.5 = 3.10
Verdict: HELD
Largest discrepancy: merged/row segment: second 445 m2 L candidate at 21.8 m, 24x6 m range in main leg, identity_held unchanged
footprintProblem: merged

Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

### Critique
Brick fix verified: wall [0.56,0.33,0.26] renders red-brown; large rear CMU addition now a distinct pale lower volume behind parapet. Arched openings, log-post porch and blank sign band retained; arches still approximated.

### Regression / detail check
Vs stage-3: openings remain regular rectangles with no overlap or irregular complication; added detail is documented (see critique) with no new signage lettering, spire/statue, chimney or dormer invented beyond evidence. Silhouette details checked against nomination photos. Materials improvement is real where noted; footprint/identity verdict unchanged, hence HELD despite higher non-footprint scores.
