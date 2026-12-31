---
nrhp_ref: '79002003'
name: First National Bank and Trust Company Building
state: oklahoma
county: noble
city: Perry
address: 300 W. 6th St.
gers_id: 61d7aa3c-ee18-48f8-99ab-0dd2da9165a1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.2854755
lat: 36.28646249
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002003.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002003.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002003
sculpt: sculpt.py
anchor:
  lon: -97.2854755
  lat: 36.28646249
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f98ed085475258c0f555a824a1244240fce82f4f425258c0c5d10b2da12442406d455156425258c0e9b06774ac2442409c36e334445258c096b20c71ac24424025d5d237445258c0f97f7ad8b024424029441bdb465258c011c248d4b0244240a0a52bd8465258c0b988efc4ac2442406aebf18c475258c0900942c3ac244240f98ed085475258c0f555a824a1244240
  bbox:
  - -97.2856171
  - 36.2861677
  - -97.2852972
  - 36.2866469
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002003 — First National Bank and Trust Company Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1902 First National Bank, Italian Mannerist pressed brick/sandstone, white-stone horseshoe window bordered red brick on west front, narrow door on wooden columns with pediment, two double upper front windows, five double windows + door/three large windows on south side, turret-like roof structures, white stone corner piers. Photos SW/W viewed.

## Match decision

Chosen GERS `61d7aa3c-ee18-48f8-99ab-0dd2da9165a1` v4, score 90.0, dist 0.0 m,
area 1305.3 m², sources OpenStreetMap, Microsoft ML Buildings. score90 point-in but footprint 1305m2 merged downtown block 52.9x28.6; bank block modelled at SW/west-front portion offset from anchor, identity_held merged.
Anchor = footprint ring vertex-mean (-97.2854755, 36.28646249), never the NRHP point
(-97.28553405799994, 36.286188939000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.5×18 m block on footprint axes
   (u at 90°, front at +v, centre offset -25,3 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge largest discrepancy): enlarged turret-like roof structures with conical caps, white stone corner piers, horseshoe window and upper windows, pedimented door frame and string course, deeper brick; merged footprint remains held.
   Regression check vs stage-3: no added complexity without nomination/photo
   evidence; window regularity and silhouette details retained.

Heights eave 7.4 m / total 8.6 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 79002003 First National Bank and Trust Company Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: merged downtown block footprint 1305m2/52.9x28.6m; bank modelled at SW portion as a blank slab with horseshoe window, turret-like roof structures and white stone corner piers absent
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Pressed brick/sandstone palette is only suggested, narrow pedimented door and double upper/south windows do not read in render. Identity_held merged footprint.
Regression/detail check: No spurious dormers/chimney; window regularity unverifiable, turret silhouette missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/2.5/2.5/3.5/2 = 2.60
Verdict: HELD
Largest discrepancy: merged downtown block footprint 1305m2/52.9x28.6m; bank modelled at SW portion as a blank slab with horseshoe window, turret-like roof structures and white stone corner piers absent
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged turret-like roof structures with conical caps, white stone corner piers, horseshoe window and upper windows, pedimented door frame and string course, deeper brick; merged footprint remains he…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
