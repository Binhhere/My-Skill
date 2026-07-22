# Fluid Gesture and Apple-Inspired Interaction

Use this reference for drag, swipe, sheets, drawers, momentum, interruptible spring transitions, translucent material layers, or Apple-like interaction feel. It is a behavior reference, not an instruction to mimic Apple visual styling.

## Direct manipulation

- Respond on pointer-down, not only on release.
- Track drag 1:1 with the pointer and preserve the user's grab offset.
- Use Pointer Events and pointer capture once a drag begins.
- Require a small movement threshold before committing to a directional gesture; allow cancellation before that point.
- Ignore additional pointers after a drag starts and provide a visible alternative for essential gestures.

## Interruption, velocity, and momentum

- Start a new gesture or spring from the live presentation value, not the old target value.
- Carry release velocity into the resting spring so drag and release do not form a visible seam.
- Project the release position before choosing a snap point; do not choose from distance alone. A quick flick should be able to dismiss or advance a surface.
- Use progressive resistance beyond natural bounds rather than an abrupt hard stop.
- Use critically damped or nearly critically damped springs by default. Add bounce only when momentum makes it physically meaningful.

## Spatial consistency and materials

- Enter and exit a dismissible surface along a coherent path.
- Grow trigger-anchored surfaces from their source. Center modal tasks in the viewport.
- Use translucency to express a floating functional layer, not as decoration on every surface. Do not stack light translucent layers where legibility collapses.
- Make material weight communicate hierarchy. Use a dimming scrim for a blocking task; use offset/translucency without a scrim for a parallel panel.
- Respect `prefers-reduced-transparency` and increased contrast with more solid surfaces and clearer borders.

## Gesture verification

- Test long, slow drags and short, fast flicks.
- Test interruption and reversal before an animation settles.
- Test the edge resistance, pointer leaving the surface, multi-touch, keyboard alternative, and reduced-motion path.
- Test the same interaction on actual touch hardware before calling a physical gesture complete.
