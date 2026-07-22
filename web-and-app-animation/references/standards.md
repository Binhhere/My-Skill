# Motion Standards

Use these values as a starting point. Extend project tokens where they exist; do not overwrite intentional product personality without evidence.

## Purpose and frequency

| Frequency | Motion decision |
| --- | --- |
| Keyboard or 100+ times/day | No open/close animation; preserve immediate response |
| Tens of times/day | Remove motion or keep feedback nearly imperceptible |
| Occasional | Use a clear, standard transition |
| Rare / first use | Allow restrained explanation or delight |

Valid purposes: feedback, spatial consistency, state indication, preventing a jarring change, explanation, or rare delight. “Looks cool” is not sufficient for a frequent interaction.

## Easing and duration

| Situation | Direction |
| --- | --- |
| Entering or exiting | strong ease-out |
| On-screen movement or morph | ease-in-out or spring |
| Hover or color | ease |
| Continuous progress | linear |

Avoid `ease-in` for UI response. Prefer project tokens; when no token exists, use deliberate curves such as:

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
```

| Element | Typical budget |
| --- | --- |
| Press feedback | 100-160ms |
| Tooltip or small popover | 125-200ms |
| Select or dropdown | 150-250ms |
| Modal or drawer | 200-500ms |
| Marketing explanation | longer only when it earns the time |

## Physicality and interruptibility

- Use `scale(0.9-0.97)` plus opacity for an entering surface, never `scale(0)`.
- Set a popover, tooltip, or dropdown origin at its trigger. Keep centered modals centered.
- Give pressable elements subtle `:active` feedback, for example `scale(0.97)` with a short transform transition.
- Use CSS transitions for rapidly retargeted state; do not use restarting keyframes for toasts, toggles, or collapses.
- Use springs for dynamic gestures, velocity, and interruption. Begin with no or very subtle bounce. Reserve noticeable bounce for momentum-driven or explicitly playful moments.
- Use `@starting-style` for simple entry without JavaScript where supported; use an established fallback where it is not.

## Performance and accessibility

- Prefer `transform` and `opacity`. Treat `transition: all`, animated layout properties, and heavy filters as findings unless clearly justified.
- Do not drive a child's per-frame transform through an inherited parent CSS variable.
- Use CSS/WAAPI for predetermined motion; use JavaScript or spring libraries for dynamic, interruptible motion.
- Reserve layout space for images, fonts, and embeds to avoid movement from loading rather than design.
- Under `prefers-reduced-motion`, retain comprehension feedback such as opacity or color but remove travel, parallax, elastic overshoot, and large repositioning.
- Gate hover motion with `@media (hover: hover) and (pointer: fine)`.
- Keep blur modest and test it on Safari or lower-power devices when it is part of motion.

## Cohesion and debugging

- Keep curves and duration scales tokenized where the project has a system.
- Match motion personality to the product and frequency. Operational tools usually benefit from crisp restraint.
- Use a 30-80ms stagger only for an occasional group entrance and never to delay interaction.
- Inspect in slow motion and frame-by-frame when the feel is uncertain. Test touch gestures on real hardware.
