# Focused Frontend Library Map

Check the existing project first. Verify official documentation, framework compatibility, license, release health, bundle impact, and accessibility before adopting a package.

## Primitives and common UI capability

| Need | Primary choice | Use when | Watch for |
| --- | --- | --- | --- |
| Accessible unstyled primitives | Base UI | Dialogs, menus, popovers, selects, and focus-sensitive surfaces need owned styling | Do not add beside an established equivalent primitive system without a migration need |
| Command menu | cmdk | A searchable command palette is a real product task | Keep keyboard opening immediate; do not animate the high-frequency toggle |
| Toasts | Sonner | App-wide nonblocking notifications | Preserve existing notification semantics and accessibility |
| OTP / verification input | input-otp | One-time-code entry with paste, autofill, and accessible behavior | Prefer a logical single input when segmentation adds no value |
| Control panel | Leva | A developer-facing tuning or demo panel is part of the task | Do not ship it as accidental production UI |

## Motion and rendering

| Need | Primary choice | Use when | Watch for |
| --- | --- | --- | --- |
| Dynamic, interruptible, or gesture motion | Motion | Springs, layout transitions, enter/exit, and gesture-driven values are needed | Use CSS for simple predetermined transitions first |
| Framework-neutral animation engine | Anime.js | A project specifically needs timelines across many DOM/SVG targets, text effects, scroll control, or draggable motion and does not already have an equivalent | Read `animation-library-choice.md`; do not add it for a simple transition |
| Animated numbers | NumberFlow | Values genuinely benefit from digit-level transitions | Use tabular numbers and avoid decorative counters |
| Animated text | torph | The text transition carries meaning or presentation value | Do not use for routine high-frequency labels |
| 3D globe | Cobe | A globe is product-relevant and performance budget permits it | Provide a non-3D fallback and avoid decorative WebGL |
| Dynamic OG imagery | Satori | Generate image responses from HTML/CSS on the server | Check runtime/font constraints first |
| Syntax highlighting | Shiki | Documentation or code display needs high-quality highlighting | Avoid loading large language bundles unnecessarily |

## Data and interaction

| Need | Primary choice | Use when | Watch for |
| --- | --- | --- | --- |
| Streaming chart | Liveline | Data arrives continuously and time progression matters | Confirm the data and update model fit its streaming assumptions |
| General chart | Recharts | Standard interactive or static dashboard charts | First confirm the chart answers a real decision |
| Drag and drop | dnd kit | Reordering or transfer is an actual workflow | Preserve keyboard alternatives and touch behavior |
| Virtualized list/table | Virtuoso | Rendering volume makes direct rendering slow | Do not virtualize small lists prematurely |

## State and styling

| Need | Primary choice | Use when | Watch for |
| --- | --- | --- | --- |
| Shared client state | Zustand | Shared state outgrows local component state but does not need a larger architecture | Keep server state and ephemeral state separate |
| Conditional class names | clsx | Class conditions are ad hoc and local | Do not create unreadable conditional strings |
| Typed component variants | cva | A component has real intent, size, status, or layout variants | Do not use for one-off styling |
| Theme switching | next-themes | A compatible Next.js app needs persisted theme selection without flash | Test system preference and contrast in each supported theme |
