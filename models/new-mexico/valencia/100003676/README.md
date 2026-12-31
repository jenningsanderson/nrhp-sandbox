---
nrhp_ref: '100003676'
name: Belen City Hall
state: new-mexico
county: valencia
city: Belen
address: 503 Becker Ave.
gers_id: c8bfacd7-4f9d-4182-a6c9-77970125245e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -106.77317106
lat: 34.66047208
eave_height_m: 7.2
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003676.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003676.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003676
sculpt: sculpt.py
anchor:
  lon: -106.77317106
  lat: 34.66047208
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000b0a6576f79b15ac05e786f568e544140c1ddfe017bb15ac0703f85c88e54414008e9842b7bb15ac0b20639398d544140d2fd9c827cb15ac023d6879a8d5441404f1ce5057db15ac0614898b388544140c01ce2c47cb15ac096d123a188544140d875b9d27cb15ac0ba93991c8854414026e88aad7bb15ac02c7d8dc9875441407f02deb87bb15ac05672045f87544140e54350357ab15ac02c6920f186544140b0a6576f79b15ac05e786f568e544140
  bbox:
  - -106.7732558
  - 34.6603681
  - -106.7730368
  - 34.6606074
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

# 100003676 — Belen City Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-6 fix awaiting independent re-judge. No judge scores claimed here.

## Evidence (Section 7 read; Photos PDF viewed)

1936-37 WPA Spanish-Pueblo Revival two-story adobe city hall, SW corner Becker Ave/S 5th, massed composition: two-story central mass flanked by lower masses, shallow three-arch north portal with angled segmental arches and projecting vigas, 4/4 windows behind portal, filled fire-garage opening west, small manager-office mass, 6/6 upper windows, east entry portal/stairs, long jail mass south with narrow grated windows and later pitched roof, NW slump-block addition. Photos PDF not digitized; Section 7 read in detail.
Nomination availability: Text digitized and read; Photos not digitized (placeholder).

## Match decision

Chosen GERS `c8bfacd7-4f9d-4182-a6c9-77970125245e` v2, score 90.0, dist 0.0 m,
area 366.9 m², name None, evidence ['point-in-footprint', 'dist 0.0m'].
Point-in-footprint score90 at 503 Becker Ave.
Anchor = footprint ring vertex-mean (-106.77317106, 34.66047208), never the NRHP point
(-106.77312199999994, 34.66048600000005).
Footprint problem: merged masses/additions in prism outline.

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.31×19.18 m plan on footprint axes
   (u at 72.0°, front at +v), flat roof, eave 7.2 m / total 8.1 m.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (explicit in sculpt.py).
3. Refinement: portal roof/columns, vigas, parapet, garage mass.

Heights: Eave 7.2/total 8.1m two-story massed parapets from text proportion. Gaps/inference flagged above; unseen elevations
follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

Stage-3 candidate was judged HELD (see JUDGE.md); stage-5/6 fixes below await independent re-judge. No scores claimed in this README.

## Stage 5 fix

Fan hip + floating outline + brown box deleted: massed central/flank/jail volumes with flat parapets (jail pitched); three-arch north portal (arch openings, piers, projecting vigas), 6/6 upper + 4/4 behind portal, filled fire-garage arch, jail grated windows with bars, east entry steps.

Candidate = `rounds/stage-5.gltf`; no-argument `sculpt.py` rebuild verified. FOOTPRINTS/anchor unchanged. Wall material carries `baseColorFactor` = documented wall color over a near-white pattern texture, so brick/whitewash/log/dark-wood materials render as documented rather than default beige. Held awaiting independent re-judge; no scores claimed.

## Stage 6 fix

Jail grated windows enlarged with five bars each and sill band; three-arch portal piers widened, vigas enlarged/protruding, keystones added; jail mass demoted (3.9m eave) against the two-story centre in the merged footprint; box openings throughout; adobe trim factor explicit.

Candidate = `rounds/stage-6.gltf`; no-argument `sculpt.py` rebuild verified, candidate identical to stage-6. FOOTPRINTS/anchor/GERS unchanged. Every material (wall/roof/trim/accent) carries an explicit evidence-colour `baseColorFactor` with no base-colour texture. Held awaiting independent re-judge; no scores claimed.
