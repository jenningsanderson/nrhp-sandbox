---
nrhp_ref: '83004180'
name: Harvey, Belen, House
state: new-mexico
county: valencia
city: Belen
address: 104 N. 1st St.
gers_id: 5b2dc6ec-d85d-4559-b4ea-269b2d8e1d09
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.76772588
lat: 34.66000432
eave_height_m: 7.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004180.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004180.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004180
sculpt: sculpt.py
anchor:
  lon: -106.76772588
  lat: 34.66000432
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000e190573126b15ac0b40f689f7d54414010cd3cb926b15ac0276728ee78544140be4d7ff623b15ac02853bb1578544140a01dcb1624b15ac028e329f5765441406c89a6fd20b15ac0239cbb027654414025500eb020b15ac04b85c2b1785441403d36b86320b15ac00491459a78544140a8d5a1e41fb15ac0a81f2fff7c5441403143e38920b15ac08a0684317d544140c08a9d3a20b15ac095a8cdee7f544140eeee5c7322b15ac08351499d805441402a3520e722b15ac03750e09d7c544140e190573126b15ac0b40f689f7d544140
  bbox:
  - -106.7679885
  - 34.6598514
  - -106.7675716
  - 34.660175
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 209a5735-45d1-4c06-bb8a-e8d0f7991c73
  judge_agent: 59171e00-6c1a-4b84-9788-91cbe7288c98
  fix_agent: null
  rejudge_agent: 79d658f7-6af1-48b5-b447-a56f75d8b39a
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004180 — Harvey, Belen, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1901/1910 Mission Revival Harvey House: two-story T-plan brick under beige pebble-dash stucco, pitched cross-gable roof with heavy brackets/purlins covered flat red clay tile, flat-roofed wrap-around horseshoe-arch portal with stepped parapet (porch for upper bedrooms), single/paired/tripled casement transoms trackside, 6/1 upper windows concrete lug sills, cast canales, broad banded chimney with Sullivanesque trim, one-story step-parapeted additions N/S/W. Photos 1-4 viewed.
Nomination availability: Text+Photos PDFs digitized; Section 7 read, photos viewed.

## Match decision

Chosen GERS `5b2dc6ec-d85d-4559-b4ea-269b2d8e1d09` v2, score 106.2, dist 0.0 m,
area 819.1 m², name 'Harvey House Museum', evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.65 'Harvey House Museum'"].
Score106.2 point-in + name 'Harvey House Museum', 104 N 1st St.
Anchor = footprint ring vertex-mean (-106.76772588, 34.66000432), never the NRHP point
(-106.76781488099999, 34.660027822000075).
Footprint problem: merged T-plan/additions/portal in prism outline.

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.1×36.18 m plan on footprint axes
   (u at 27.4°, front at +u), gable_u roof, eave 7.4 m / total 9.6 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: portal roof/piers, cross gable, broad chimney, parapet band.

Heights: Eave 7.4/total 9.6m cross-gable from photos; Overture height 6.1m is portal/addition average. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Giant red triangulated roof over merged prism replaced by T-plan masses with panelized red-tile cross gables (ridge 9.6/9.0); horseshoe-arch wrap portal (piers, 6 arch openings, flat roof, stepped parapet) restored; grouped casements/6/1 windows, canales, eave brackets, banded chimney, step-parapet additions.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Tile roof lowered and desaturated so it no longer dominates; horseshoe portal arches as box openings between widened piers with keystones and raised stepped parapet; one-story additions demoted; canales enlarged; pebble-dash trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
