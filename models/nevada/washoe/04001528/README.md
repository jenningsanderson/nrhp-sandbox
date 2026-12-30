---
nrhp_ref: 04001528
name: Pioneer Theater--Auditorium
state: nevada
county: washoe
city: Reno
address: 100 S. Virginia St.
gers_id: 7c5630a4-e027-43e9-8e28-80228b9a945b
overture_version: 3
status: finished
held_reason: null
lon: -119.81140715
lat: 39.524285758333335
eave_height_m: 2.2
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001528.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001528.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001528
sculpt: sculpt.py
anchor:
  lon: -119.81140715
  lat: 39.524285758333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture (tranche2-5a candidates)
  footprint_wkb_hex: 01030000000100000019000000ab178dc6ebf35dc0361488e821c34340d57f31b6ebf35dc0b93a5b9b21c3434004013274ecf35dc0421e66d421c3434075fbf6bfedf35dc0b3bfa21122c343407ae3a430eff35dc0b3bfa21122c343409d121093f0f35dc08ae4d0c721c343401f645930f1f35dc096c09c8f21c34340fbcff5d8f1f35dc0554d10751fc34340964c0460f2f35dc06eafbb2f1dc34340c543ceb1f2f35dc0871167ea1ac34340bf55e8cdf2f35dc0d53e1d8f19c34340f5e10ff5f1f35dc0a0e9db3818c343404f75c8cdf0f35dc0a11d26d016c343406e7a06c3eff35dc0a7e095c915c34340a90881a6eff35dc0782ee7ad15c34340039c397feef35dc0fb9c71d014c343404b6540acedf35dc03711476815c3434045f0bf95ecf35dc08951216816c343403a5f4777ebf35dc03b246bc317c34340e74c7f9beaf35dc09aca47f718c34340f9d11511eaf35dc0eddc0fd319c34340b8f99001eaf35dc0c3013e8919c34340c5f53988e7f35dc0b16202c81ac34340b813364de9f35dc024754c2723c34340ab178dc6ebf35dc0361488e821c34340
  bbox:
  - -119.8116946
  - 39.5240727
  - -119.8110066
  - 39.5245103
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: a558ba99-df9a-4c6c-af6d-d579749e8a49
  judge_agent: 050cf993-27de-44b3-aebf-cf19934b124c
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: none
---

# 04001528 — Pioneer Theater--Auditorium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+refinement, judged HELD), `stage-5.gltf` (judge-fix round =
candidate, pending independent re-judge; stage 4 was the judge gate). Package `stages.html`/`stages/`.
No generic generator, no photo textures. County index/README are the
coordinator's; not touched here.

## Evidence (Section 7 read; Photos viewed unless noted substitute/text-only)

1961 Pioneer Theater-Auditorium: reinforced concrete, five post-tensioned concrete arches support gold-anodized aluminium geodesic dome 140ft diameter 500 faceted panels, stage loft steel/stucco rises behind dome, stucco under side arches, Low-E glass under front arches, plaza entrances. Photo1 gold geodesic dome, arches, stage loft behind.

## Match decision

Top 7c5630a4 score105 dist0 area1898m2 name Pioneer Center point-in-footprint; shared with 13000011 point, resolved: this is Pioneer, library reassigned to exact-name candidate.
Chosen GERS `7c5630a4-e027-43e9-8e28-80228b9a945b` v3, score 105.0, dist 0.0 m,
area 1898.5 m². Anchor = footprint ring vertex-mean (-119.81140715, 39.524285758333335),
never the NRHP point.

## Stages

1. Massing: footprint-rooted block(s) u -26..26 m, v -21..21 m
   at 0°, roof form per evidence.
2. Openings/features: bays, doors, porch/tower/dormers per evidence.
3. Refinement: bands, chimneys, rails, brackets, steps; palette below.
4. Independent judge gate: HELD, mean 3.20 (scores 3/2.5/2.5/3.5/4.5).
5. Fix round: Faceted the gold dome (12-segment tiers with ring bands at each tier), modelled five post-tensioned arches as paired piers with arch bands/diagonals and Low-E glass panels under the front arches (removing floating front windows), and reduced/detailed the stage loft with vertical panel strips and a lower cap.
   Candidate = stage 5, pending independent re-judge.

## Palette / heights

Wall [0.82, 0.78, 0.7, 1] (stucco), roof [0.78, 0.58, 0.22, 1], accent [0.35, 0.42, 0.5, 1].
Eave 2.2 m, total 15.5 m (nomination/photo proportion;
Overture height 3.2765917778015137).

## Gaps / judge

Stage-3 independent judge HELD (mean 3.20); stage-5 fix applied
against the judge's largest discrepancy (see JUDGE.md), pending independent
re-judge — no pass claimed. Unseen elevations inferred from Section 7;
merged/assumptive footprint caveats in Match decision above.

## Judge reviews

# Judge review — 04001528 Pioneer Theater--Auditorium

Independent judge (did not sculpt this model), Nevada Washoe tranche2-5a/5b caches, stage-3 candidate.
Sculptor: a558ba99-df9a-4c6c-af6d-d579749e8a49
Judge: 050cf993-27de-44b3-aebf-cf19934b124c
Compared depth-buffer re-renders (two azimuths; texture-color loss in re-render not scored as a model defect; materials scored from sculpt.py/README palette) against README evidence, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a where digitized (text-only/substitute where README so states), and tranche match data.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2.5/2.5/3.5/4.5 = 3.20
Verdict: HELD
Largest discrepancy: Gold dome is a smooth saucer with no geodesic facets or five supporting arches; stage loft is a blank oversize block.
footprintProblem: none

## Assessment
Circular gold dome, rear stage loft and plaza entrances present on exact-name footprint, but dome/arch identity is under-modelled.

## Regression / detail checks
Stage-3 is the first independently judged round (no prior judged version to regress against). Window/bay regularity checked in depth-buffer renders: openings are regular rectangles/arches except where noted above. Silhouette details (chimneys, dormers/belfry/cupola/towers, signage, porch/portico) checked against Section 7/photos or substitute text; discrepancies are in Largest discrepancy / fix instructions. Unseen elevations remain inferred.

## Fix instructions
Facet the dome, model post-tensioned arches/glass under front arches and reduce/detail stage loft.

## Stage-5 fix applied (fix agent ce97b4f7-250e-442e-b7aa-ee16cf143927; not a re-judge)
Faceted the gold dome (12-segment tiers with ring bands at each tier), modelled five post-tensioned arches as paired piers with arch bands/diagonals and Low-E glass panels under the front arches (removing floating front windows), and reduced/detailed the stage loft with vertical panel strips and a lower cap.
Regression/detail self-check by fix agent: stage-5 geometry compared with stage-3 (bounds/triangles recorded at package verify); openings kept regular rectangles/arches except documented diamond/triangular/Palladian details; silhouette details checked against the fix instructions above. Independent re-judge owed; verdict remains HELD until then.

## Re-Judge (independent; did not sculpt/judge/fix; stage-5 candidate = rounds/stage-5.gltf)
Re-judge agent: 916b979f-34bd-4d74-9f46-796a26e3d2fb
Compared two-azimuth stage-5 renders vs stage-3, nomination Section 7/description or substitute summary and nomination photos in cache-tranche2-5a/5b where digitized (text-only/substitute where README so states), README match record, and sculpt.py palette (render texture-colour loss not scored as a defect). Category order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, no category<3, footprint>=3.
Re-Judge scores: 3.5/3/3.5/3.5/4.5 = 3.60
Verdict: PASS
Largest discrepancy: Gold dome is still a coarse faceted saucer rather than 500-panel geodesic, supporting arches read as blue glass panels between piers, and the stage loft is a blank block.
footprintProblem: none

Assessment: Tiered faceted gold dome with ring bands, five arch piers with Low-E glass under the front arches and reduced panelled stage loft match Section 7/Photo 1; point-in footprint fit is strong.
Regression/detail check vs stage-3: openings remain regular rectangles/arches at documented bay rhythm except where noted in Largest discrepancy; silhouette details (chimneys, dormers, towers/spires, porch/portico, signage) checked against Section 7/photos or substitute text, with no statue/spire confusion; unseen elevations remain inferred.
