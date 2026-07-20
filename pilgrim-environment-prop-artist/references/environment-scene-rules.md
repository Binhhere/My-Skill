# Pilgrim Environment And Prop Rules

## Source Of Truth

- Workspace: `C:\Users\PC\Desktop\Prayer`
- Root agent instructions: `AGENTS.md`
- First journey plan: `docs\product\FIRST_JOURNEY_PLAN.md`
- Religious sensitivity guide: `docs\product\RELIGIOUS_SENSITIVITY_GUIDE.md`
- Architecture/state model: `docs\technical\ARCHITECTURE.md`
- Locked chibi references: `art\pilgrim_chibi\locked_reference`
- Working Blender scripts/previews: `art\pilgrim_chibi\blender`

## Launch Journey

Use one fixed launch journey:

- Title: `Assisi to Rome - The Road of St. Francis, 1209`
- Distance: `288 km`
- Prayer conversion: `1 minute = 0.4 km`
- Total prayer time: `720 minutes`
- Base scene count: `8`

Do not calculate route distance from user location. Do not request GPS.

## Eight Base Scenes

| # | Scene | Mood | Visual anchor |
|---|---|---|---|
| 1 | Assisi Before Dawn | intention | hill town, stone gate, early blue light |
| 2 | The Olive Road | simplicity | olive trees, low sun, quiet path |
| 3 | Umbrian Fields | steadiness | wheat/grass field, small chapel, open sky |
| 4 | Spoleto At Dusk | turning point | old town silhouette, dusk, inward pause |
| 5 | Mountain Mist | endurance | ridge path, fog, cold light |
| 6 | Night By The Valley | trust | moonlit valley, river/stream, stars |
| 7 | The Road To Rome | nearness | ancient road, distant city, morning haze |
| 8 | Rome Arrival | quiet recognition | church light, bells, candlelit arrival |

Each scene must answer: if the user opens their eyes here, what does this moment make their prayer time feel like?

## Scene State Rules

Prayer active:

- chibi walks through current scene
- distance increases only from eligible completed prayer minutes
- timer text is secondary to scenery and chibi state
- primary action is making camp

Prayer inactive:

- chibi rests at camp
- no forward movement and no route progress
- minimum camp objects: temporary tent, campfire on/off, small food bowl
- night camp: tent up, fire burning, chibi inside tent or sitting quietly near fire
- day camp: fire out or ash, chibi outside near tent with food bowl

Do not show the chibi praying when the timer is off.

## Tone Rules

Use:

- quiet moment
- reflection
- private progress
- inspired journey
- quiet arrival
- journey archive
- humble road, chapel light, fields, candlelight, stone, mist

Avoid:

- level up
- beat the journey
- better believer
- earn holiness
- your chibi is waiting
- loot/reward spectacle
- leaderboard energy

Use "Christian/Catholic-inspired" or "inspired by the story of St. Francis and the early brothers" unless exact historical scene text has been reviewed.

## Environment Workflow

1. Write the emotional purpose.
2. Gather references from local docs and accepted art.
3. Block large composition first: camera, horizon, route, landmark, chibi scale.
4. Add gameplay/product readability: walking path, camp placement, arrival focus.
5. Add hero props.
6. Add small set dressing only after the scene reads at thumbnail scale.
7. Add lighting variants.
8. Render previews and write verification notes.

## Prop Rules

- Starter camp props: tent, campfire on/off, food bowl.
- Torch/burned branch is primitive and humble, not a polished fantasy torch.
- Props should support scale readability from the app camera.
- Prefer simple silhouettes, matte materials, and reusable geometry.
- Do not expand character customization scope just because a prop needs context.

## Verification Checklist

- Does the scene read in a small mobile preview?
- Is the chibi state clear: walking or resting?
- Does camp create zero route-progress implication?
- Does lighting guide the eye without spectacle?
- Does the scene avoid exact historical claims unless source-reviewed?
- Are materials and geometry mobile-friendly?
- Are preview renders saved?
- Are verification notes saved when acceptance criteria exist?
