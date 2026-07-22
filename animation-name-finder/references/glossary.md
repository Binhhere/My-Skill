# Animation Glossary

Use this reference only to map descriptions to terms. Give the smallest set of terms that resolves the user's ambiguity.

## Entry, exit, and sequencing

- **Fade in / fade out**: appear or disappear through opacity.
- **Slide in**: enter from an edge through translation.
- **Scale in**: appear by growing from a smaller visible size.
- **Pop in**: scale in with a slight spring-like overshoot.
- **Reveal**: uncover content through a clip, mask, or changing boundary.
- **Stagger**: sequence several entrances with small delays.
- **Orchestration**: coordinate multiple animations as one moment.
- **Keyframes**: named intermediate states in a prescribed animation.
- **Tween / interpolation**: generate the in-between values between two states.

## Transform and spatial terms

- **Translate**: move along the X or Y axis.
- **Scale**: change visual size.
- **Rotate**: turn around an origin.
- **Skew**: slant an element.
- **3D tilt / flip**: rotate on X or Y for depth.
- **Perspective**: control the apparent depth of a 3D transform.
- **Transform origin**: the anchor from which a transform occurs.
- **Origin-aware animation**: scale or transform a surface from its trigger rather than its center.

## State and navigation transitions

- **Crossfade**: old and new content overlap while one fades out and the other in.
- **Morph**: one shape transforms into another.
- **Continuity transition**: preserve orientation by visibly connecting before and after states.
- **Shared element transition**: an element travels and transforms between locations or views.
- **Layout animation**: animate an element to its new position or size after layout changes.
- **Accordion / collapse**: expand or contract a section to reveal content.
- **Direction-aware transition**: use opposite directions for forward and backward navigation.
- **View transition**: a browser-supported visual transition between rendered states or pages.

## Scroll, feedback, and gestures

- **Scroll reveal**: reveal content as it enters the viewport.
- **Scroll-driven animation**: tie animation progress to scroll position.
- **Parallax**: layers move at different rates while scrolling.
- **Press / tap feedback**: immediate visual response to a press.
- **Hold to confirm**: fill or progress while a press is sustained before committing.
- **Drag**: continuously move an element by pointer or touch.
- **Drag to reorder**: drag an item while nearby items make space.
- **Swipe to dismiss**: drag a surface away to close it.
- **Rubber-banding**: progressive resistance and return past a boundary.
- **Shake / wiggle**: short side-to-side rejection or error feedback.
- **Ripple**: expanding feedback from a tap location.

## Easing and physics

- **Ease-out**: fast start, slow landing; common for responsive entrance or exit.
- **Ease-in**: slow start, fast end.
- **Ease-in-out**: slow, then fast, then slow; useful for on-screen movement.
- **Linear**: constant velocity; appropriate for progress or deliberate continuous motion.
- **Cubic-bezier**: a custom easing curve.
- **Spring**: physics-based motion that can carry velocity and retarget smoothly.
- **Stiffness / tension**: how strongly a spring pulls toward its target.
- **Damping**: how quickly a spring settles.
- **Mass**: how heavy a spring feels.
- **Bounce**: visible overshoot before settling.
- **Momentum**: carried velocity after an interaction.
- **Interruptible animation**: motion that can be redirected from its live state.

## Ambient motion and polish

- **Marquee**: continuously scrolling text or content.
- **Pulse**: repeating scale or opacity emphasis.
- **Float**: gentle repeating vertical drift.
- **Idle animation**: subtle motion while an element waits.
- **Clip-path**: crop an element to a geometric region for reveals or comparisons.
- **Mask**: hide or reveal with a shape or gradient, often with soft edges.
- **Skeleton / shimmer**: loading placeholder with moving highlight.
- **Number ticker**: digits transition as a value changes.
- **Tabular numbers**: equal-width digits that prevent numeric layout shift.
- **Typewriter**: reveal text character by character.

## Performance and judgment

- **Jank / dropped frame**: visible stutter from missed rendering deadlines.
- **Compositing**: move or fade a separate layer without layout and paint work.
- **Layout thrashing**: repeated layout calculation caused by costly reads/writes or layout-property animation.
- **Purposeful animation**: motion that provides feedback, orientation, state indication, explanation, or a smoother change.
- **Frequency of use**: how often the user sees an effect; high frequency requires less motion.
- **Reduced motion**: gentler alternatives for people who request less vestibular movement.
