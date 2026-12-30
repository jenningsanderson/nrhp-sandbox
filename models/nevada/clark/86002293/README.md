---
nrhp_ref: 86002293
name: Las Vegas High School Academic Building and Gymnasium
state: nevada
county: clark
city: Las Vegas
address: 315 S. Seventh St.
gers_id: fb70e0ed-c6b6-4856-b55d-83f71f02757c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.1398487409091
lat: 36.165300540909094
eave_height_m: 10.8
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002293
anchor:
  lon: -115.1398487409091
  lat: 36.165300540909094
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000170000008170aa5af7c85cc07d02cd8c23154240345d9901f8c85cc00762d9cc2115424077e805e9f3c85cc08b660a421e154240f5adc55df3c85cc06742380b201542406bc71eebf3c85cc0c602ba8a201542400c1ea67df3c85cc02433cd2a22154240efc27bb3f2c85cc0a1f88c9f21154240ebc9fca3efc85cc008cdae7b2b154240c1029832f0c85cc0903af0202c1542402ca281b3efc85cc0ef3cf19c2d1542406eabb420efc85cc0fbbc981c2d154240334ee89aeec85cc000ea61c32e15424054d0a398f2c85cc06375502e32154240a76f3e1af3c85cc02fc4ea8f30154240781c5080f2c85cc01dfdd41d30154240b3d2a414f4c85cc079e4b44c2b1542403c4382f3f3c85cc06d7eb2182b154240e8894226f4c85cc085645ccc2a15424035f6db8df4c85cc0432d173b2b154240881fad7bf5c85cc02daf01b628154240a6dc3301f5c85cc0c212b46e28154240e7dc92c1f6c85cc07d4a84fc221542408170aa5af7c85cc07d02cd8c23154240
  bbox:
  - -115.1401371
  - 36.1649859
  - -115.1395633
  - 36.1655939
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002293 — Las Vegas High School Academic Building and Gymnasium

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

Las Vegas High School Academic Building and Gymnasium (1930-31, 315 S Seventh St). NPS Text + Photos 1-2 viewed: Academic Building two-story (basement+2) reinforced concrete, NE-SW longitudinal axis fronting Seventh, 208x82 ft, sixteen-by-five bay symmetrical, flat roof, five-part design central three-bay entrance pavilion linked to projecting corner towers, abbreviated buttresses, ornamented entry with relief, basement 3/3 sash, upper double nine-light triple sash. Gymnasium is separate symmetrical building; modelled ONLY matched Academic Building footprint, gymnasium flagged not modelled.

## Match decision

ACCEPT top: score 90.0, point-in-footprint, named Main Building, 1376.2 m2, margin 72.8. Footprint 63.2x26.3 m converges with documented 208x82 ft (63.4x25.0 m).
Anchor = footprint ring vertex-mean (-115.1398487409091, 36.165300540909094),
never the NRHP point [-115.13971743799999, 36.16539064300008]. Footprint 1376.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Main Building'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (ashlar), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.8 m, total 12.6 m. Eave 10.8 m, pavilion/tower parapet 12.6 m (basement + two tall stories); Overture height 11.22 m consistent.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): basement+two-story reading strengthened with basement/floor bands, flat-roof parapet walls, pavilion and corner-tower parapet caps, ornamented entry relief panel, tower windows on all floors, and triple-sash mullions on the regular sixteen-bay front rhythm (central pavilion carries its three bays). Gymnasium remains a separate building, flagged not modelled; only the matched Academic Building is sculpted. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 86002293 Las Vegas High School Academic Building and Gymnasium

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 2.5/2.5/2.5/3.5/4.5 = 3.10
Verdict: HELD
Largest discrepancy: Academic Building reads squat with sloped roof; sixteen-by-five bay rhythm, central pavilion/corner towers and triple sash are sparse. Gymnasium not modelled.
footprintProblem: one-of-several

## Assessment
Footprint 63.2x26.3 m converges with 208x82 ft and named Main Building; flat-roof intent in palette/heights.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Raise to basement+2 stories, flat parapet, five-part pavilion/towers, full bay rhythm; model or flag gymnasium separately.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: basement+two-story reading strengthened with basement/floor bands, flat-roof parapet walls, pavilion and corner-tower parapet caps, ornamented entry relief panel, tower windows on all floors, and triple-sash mullions on the regular sixteen-bay front rhythm (central pavilion carries its three bays). Gymnasium remains a separate building, flagged not modelled; only the matched Academic Building is sculpted.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3/3/3/3.5/4.5 = 3.40
Verdict: HELD
Largest discrepancy: Sixteen-by-five bay rhythm, central pavilion/corner towers and triple sash remain sparse/squat in render; gymnasium separate and not modelled.
footprintProblem: one-of-several

Assessment: Flat-roof parapet, basement/floor bands, tower windows and entry relief improve massing; footprint convergence strong.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
