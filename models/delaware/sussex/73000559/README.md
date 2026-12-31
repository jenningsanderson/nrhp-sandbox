---
nrhp_ref: '73000559'
name: Hazzard House
state: delaware
county: sussex
city: Milton
address: 327 Union St.
gers_id: 3310b69f-7144-4f51-8550-6329c2e3acef
overture_version: 2
status: held
lon: -75.312430875
lat: 38.78209055
eave_height_m: 5.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000559.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000559.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000559
anchor:
  lon: -75.312430875
  lat: 38.78209055
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f5e45075fed352c0c27f040f1d6443408959d4ccffd352c033dfc14f1c644340839c9c46ffd352c0f94212071a644340ba8784effdd352c087e354c61a644340f5e45075fed352c0c27f040f1d644340
  bbox:
  - -75.3124878
  - 38.7820443
  - -75.312374
  - 38.7821368
publishable: false
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; identity unsure: garage-class too-small footprint, larger neighbours
  rejected without address evidence'
footprint_problem: too-small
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
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; identity unsure: garage-class too-small footprint,
    larger neighbours rejected without address evidence'
  sculptor_agent: dedf70cf-7812-4779-938c-641418cf9a50
  judge_agent: 0dbc3e2c-25a4-4f63-a2ee-4541524a8433
  fix_agent: f100c7d2-0b0b-406f-bdd9-ca8f88a0987b
  rejudge_agent: a712c76b-ce2c-4beb-b17a-42d31ba9ec90
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000559 — Hazzard House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text Section 7: "late-eighteenth-century single-pile hall and parlor house... sheathed in shingles with the exception of an exposed portion of the Flemish bond brick chimney on the south wall"; facade "expanded by a two-room double-pile addition, together with a northeast wing"; "three pedimented dormers... along with a large verandah covering the newer section and entry"; bay window in front/west room. Photos pp.1-4 viewed: p.1 west view (white shingles, dark shutters, columned verandah, dormer, steep gable), p.3 shingle-wall/shutter detail. Mapillary: no panoramas within 250 m (searched, 0 returned), not used.

## Match decision

Chosen top candidate 3310b69f-7144-4f51-8550-6329c2e3acef: score 90.0, point-in-footprint, dist 0.0 m, area 61.6 m2, height 5.19 m, class garage. Identity **assumptive/provisional**: point-in-footprint and west-facing facade orientation (long axis NNW-SSE) support it, but class=garage and 8.3x7.6 m footprint are too small for the enlarged house, so footprint_problem=too-small (verandah/NE wing/double-pile addition not captured; modelled modestly beyond footprint from text/photo). Rejected 60db2c74 (house, 90.4 m2, 19.9 m NE, score 20.1) and 3321af14 (house, 121.2 m2, 20.2 m NW, score 19.8) as neighbouring Union St houses with no point/address evidence.
Anchor = footprint ring vertex-mean (-75.312430875, 38.78209055), never the NRHP point [-75.31241789599994, 38.78205570000006].

## Model / stages / heights

Form: Two-story white shingle house, steep gable (ridge NNW-SSE), three pedimented front dormers, columned verandah + bay window on west facade, dark shutters, exposed south brick chimney, NE rear wing.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/dormers/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (shingle-wall), trim bands, shutters/brackets/chimneys as documented.

Heights: eave 5.6 m, total 8.0 m. Eave 5.6/ridge 8.0 m from two-story form + dormers in Photos p.1; Overture height 5.19 m noted.
Uncertainties are labelled in the match decision and sculpt.py docstring; unseen elevations follow the documented bay rhythm.

## Stage 5 (fix round)
Judge largest discrepancy partly addressed in geometry: main block elongated 8.2 m to 11.2 m at documented scale beyond the too-small 61.6 m2 garage-class footprint (identity/rematch still unsure — index/GERS unchanged, coordinator verification still needed). Verandah shortened to cover only the newer section and entry, leaving the right two-storey section exposed with shuttered windows per photo/text; bay window enlarged (2.1 m wide, deeper projection, larger light); south chimney slimmed and changed from black accent slab to dark-brown brick tone (palette limit: no brick-red slot without losing dark shutters); dormers/bays respaced regularly over the elongated facade. Render viewed vs Photos p.1; candidate == rounds/stage-5.gltf verified by cmp.

## Judge reviews

# Judge — 73000559 Hazzard House (independent, did not sculpt)

Final scores: 2.5/3.0/3.5/3.5/2.0 = 2.90
Verdict: HELD
Largest discrepancy: Footprint is too small (61.6 m2, Overture class=garage) for the enlarged double-pile house — verify identity/address and rematch or enlarge before trusting placement.
footprintProblem: too-small

Identity: UNSURE-MATCH. NRHP point-in-footprint supports it, but class=garage and 8.3x7.6 m contradict the text (three-bay facade expanded by two-room double-pile addition + northeast wing + large verandah); the two larger neighbouring houses 19-20 m away were rejected without address evidence either way. Cannot confirm this is the house, not an outbuilding.

- Massing/roof 2.5: Steep gable, dormers and NE wing present, but main block is near-square (8.2x7.5 m) vs the elongated facade in Photos p.1; verandah runs the full front whereas the photo/text verandah covers only the newer section and entry, leaving the right two-story section exposed.
- Openings/bays 3.0: Regular three-bay rhythm with shutters is right in kind, compressed in width; bay window present but small and tucked under the verandah.
- Features 3.5: Three pedimented dormers, columned verandah, bay window and south chimney all modelled; chimney is an oversized black slab, not the exposed Flemish-bond brick stack in text/photo.
- Materials/color 3.5: White/cream shingle texture, dark roof and shutters match p.1/p.3; black chimney material is wrong.
- Footprint fit 2.0: Model spills beyond the footprint (verandah, wing) because the footprint cannot contain the documented house; fit is asserted, not demonstrated.

## Re-Judge (independent, stage-5; did not sculpt or fix)

Evidence: initial JUDGE.md, README stage-5 note, sculpt.py, nomination Text Section 7 + Photos p.1 west view (cache-A4), fresh render of candidate.gltf (candidate == rounds/stage-5.gltf verified by cmp; renderer ignores shingle texture, colour judged from sculpt.py WALL/TEXTURE).

Re-Judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.3
Verdict: HELD
Largest discrepancy: Footprint is too small (61.6 m2, Overture class=garage) for the enlarged double-pile house and identity is unsure-match, so the documented-scale model spills beyond the footprint at both ends, verandah and NE wing.
footprintProblem: too-small

Stage-5 partly addressed the initial largest discrepancy in geometry but did NOT fix it: main block elongated 8.2 m to 11.2 m at documented scale beyond the too-small footprint, yet identity/rematch remain unsure (GERS/index unchanged, coordinator verification still needed), so footprint fit is 2.5 and the model is HELD (pass requires footprint >=3, none <3). Secondary judge points fixed: verandah shortened to the newer section and entry with the right two-storey section exposed and shuttered per photo/text, bay window enlarged, south chimney slimmed and changed from black slab to dark-brown brick tone, dormers/bays respaced regularly over the elongated facade.
- Massing/roof 3.5: elongated two-storey steep-gable block, partial verandah and NE rear wing match text/photo; modelled as one uniform block, so the double-pile addition is not distinguished in form.
- Openings/bays 3.5: regular upper bay rhythm with shutters, entry under verandah, exposed right-section pair and enlarged bay window correct in kind; rear fenestration is invented regular rhythm.
- Features 3.5: three pedimented dormers, columned verandah, bay window and exposed south chimney all present and correctly placed; chimney tone approximates Flemish-bond brick within palette limits.
- Materials/color 3.5: white/cream shingle walls, dark roof and shutters match Photos p.1; chimney is dark brown rather than brick red.
- Footprint fit 2.5: form is now documented-scale but placement is asserted, not demonstrated — class=garage footprint cannot contain the house and the two larger neighbouring houses remain unexcluded by address evidence. No stage-5 regression or unevidenced complexity found.
