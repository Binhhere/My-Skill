# Handheld and Touch-First UI/UX Knowledge

Use this reference for native apps, mobile-first web apps, phones, foldables, and touch-first tablets. Read `common.md` first.

Treat tablet as handheld by default because touch targets, safe areas, on-screen keyboards, gestures, and platform conventions still apply. Add adaptive multi-pane layout only when the available width and task justify it.

## Contents

1. Handheld interaction model
2. Reframe the task for a small screen
3. Navigation architecture
4. Screen scope and information flow
5. Grouping and cards
6. Sheets, full screens, and context preservation
7. Contextual actions and gestures
8. Touch, reachability, safe areas, and accessibility
9. Mobile forms, keyboards, autocomplete, and OTP
10. Onboarding, loading, and empty states
11. Motion and haptics
12. Tablet and foldable adaptation
13. Handheld stack routing
14. Handheld visual examples
15. Handheld review checklist

## 1. Handheld interaction model

Handheld interfaces are commonly:

- touch-driven;
- used at variable viewing distance;
- interrupted frequently;
- constrained by safe areas and browser or system chrome;
- affected by the on-screen keyboard;
- expected to support text scaling and rotation;
- operated one-handed or while moving;
- dependent on platform navigation and gesture conventions.

Do not import desktop assumptions such as permanent sidebars, hover-only affordances, dense multi-column forms, or miniature dialogs.

Follow the target platform and existing product conventions before copying a pattern from another app.

## 2. Reframe the task for a small screen

Do not shrink a desktop dashboard until it fits.

For each handheld screen, identify:

1. the primary task;
2. the minimum information needed now;
3. the next likely action;
4. what can move to another screen, sheet, or disclosure layer;
5. what must remain visible for safety, trust, status, or orientation.

Keep one clear primary task per screen. Home and overview screens may summarize several areas, but every section must support a distinct action or decision.

Reduce scope before reducing legibility. Mobile typography and spacing should not become uniformly smaller than desktop. Touch accuracy, viewing distance, dynamic type, and narrow width may require equal or larger text and controls.

## 3. Navigation architecture

Choose navigation from the product's stable destination structure.

### Bottom navigation or tab bar

Use persistent bottom navigation when the product has roughly three to five stable, high-frequency top-level destinations.

- Keep destination meaning stable.
- Use labels when icons are ambiguous.
- Preserve selected state and navigation history.
- Do not mix transient actions with destinations.
- Add a visually separated primary action only when it is genuinely central and does not obscure the navigation model.

Do not use a floating bottom bar merely because it looks modern. Prefer established platform patterns unless the product has a clear reason to depart.

### Destination hub

When too many destinations matter for a tab bar, use a clear home or hub with recognizable rows, sections, or cards. Add recent items, counts, or status only when they help users choose the next destination.

Do not hide a large information architecture behind an unlabeled menu icon solely for visual minimalism.

### Contextual navigation

Top bars, bottom bars, and action areas may change during focused modes such as editing, selecting, searching, or reviewing. Preserve orientation and a predictable exit. Do not change an icon's meaning in place without a clear state transition.

### Back behavior

Respect platform back conventions. Define the difference between navigating back, dismissing an overlay, canceling an edit, and leaving unsaved work. Preserve state when users return.

## 4. Screen scope and information flow

Handheld sections should usually have one dominant reading or movement axis.

- Stack sequential information vertically.
- Use horizontal scrolling only for a bounded and recognizable set such as dates, media, or category previews.
- Avoid dense horizontal and vertical navigation inside the same section.
- Use small two-column grids only for short, comparable items with usable targets and text.

Choose what users need first instead of preserving every desktop module. Move secondary modules to another destination, disclosure layer, or detail screen.

Avoid accidental horizontal scrolling. Verify long labels, localization, large text, dynamic content, and error messages.

## 5. Grouping and cards

Use cards when a bounded object needs its own status, action, background, or repeated structure. Do not turn every section into a card.

Prefer whitespace, dividers, headings, and list grouping when they communicate the relationship with less spatial overhead.

Avoid nested cards. Padding inside padding consumes scarce width and weakens hierarchy. Nest only when the inner object is independently interactive or semantically distinct.

Keep list rows large enough to scan and tap. Put metadata in a stable order and prevent trailing actions from colliding with long content.

## 6. Sheets, full screens, and context preservation

Use a bottom sheet for a bounded choice or short task that benefits from keeping the current screen visible, such as:

- choosing a filter or template;
- selecting from a short list;
- confirming a focused action;
- exposing contextual controls;
- entering a small amount of supporting information.

Use a full-screen sheet or page when the task is multi-step, content-heavy, requires deep navigation, needs extended keyboard use, or contains several sections and actions.

For sheets and drawers:

- provide an accessible title;
- make dismissal predictable;
- preserve and restore focus;
- support large text and the keyboard;
- keep the confirmation action above unsafe areas;
- do not rely on a drag handle as the only dismissal method;
- clarify whether swipe-down discards work.

Do not copy a desktop modal into a cramped mobile card.

## 7. Contextual actions and gestures

Keep the primary action visible or immediately reachable.

- Place frequent actions in visible controls.
- Put infrequent or secondary actions in an overflow menu.
- Keep destructive, safety-critical, or time-sensitive actions explicit and appropriately confirmed.
- Hide unrelated navigation during focused creation or selection only when orientation and exit remain obvious.

Do not remove capability merely to make the screen look cleaner. Reduce visible action density according to frequency and consequence.

Use platform gestures first. Custom gestures must not conflict with system back, edge gestures, scrolling, accessibility, or assistive technology.

Gestures may accelerate a task, but essential actions need a discoverable alternative.

- Use swipe actions for repeatable list operations only when another path exists.
- Use long press for contextual actions or previews, not as the only path to important functionality.
- Use drag or swipe-down dismissal only when cancellation is safe and state loss is clear.
- Teach an unfamiliar gesture when it becomes relevant, then avoid repeated instructional overlays.
- Do not require precise timing.

## 8. Touch, reachability, safe areas, and accessibility

- Meet the target platform's touch-target guidance. Use at least a 44 by 44 CSS-pixel or platform-equivalent hit area for primary controls.
- Separate adjacent targets enough to reduce accidental activation.
- Use hit slop when a visible icon must remain compact.
- Support system text scaling and long localized labels.
- Account for cutouts, status bars, home indicators, browser chrome, gesture areas, and the on-screen keyboard.
- Keep floating and fixed controls from covering content or input fields.
- Keep frequent actions reachable, but do not place critical controls using a generic thumb-zone diagram alone.
- Test portrait, landscape where supported, one-handed use, large text, and assistive technology.

Essential controls must remain discoverable without hover. Selected, pressed, focused, loading, success, and error states must be visible under touch interaction.

## 9. Mobile forms, keyboards, autocomplete, and OTP

Place labels above fields and align controls to a stable vertical edge. This supports narrow widths, long translated labels, and predictable scanning.

Use clear editable boundaries. Underlined controls are acceptable when they match the platform, preserve a generous hit area, and provide clear focus, error, and disabled states.

Provide the keyboard and autocomplete metadata that match the task:

- email: email keyboard and email autocomplete;
- phone: telephone or numeric keypad and telephone autocomplete;
- one-time code: numeric keypad and one-time-code support;
- name: appropriate capitalization and name autocomplete;
- address: platform address autocomplete when privacy and product needs permit;
- password: password-manager-compatible fields.

Do not force a generic keyboard when a specialized one reduces effort and errors.

Keep the active field and its error visible above the keyboard. Scroll deliberately and avoid layout jumps when the keyboard appears.

### One-time codes

A segmented OTP presentation may improve scanning, but implement it as one logical input when possible.

Support:

- paste;
- SMS or system autofill;
- backspace across positions;
- screen readers;
- a visible resend path;
- automatic advancement without requiring a tap in every box.

Use a plain single field when segmentation adds implementation or accessibility complexity without improving comprehension.

Prefer native or established touch controls for dates, time, toggles, and pickers when they reduce precision demands. Keep a direct-entry path when typing is faster or accessibility requires it.

## 10. Onboarding, loading, and empty states

Allow users to skip optional tutorials and nonessential personalization. Keep the skip action visible and understandable, and preserve a way to reopen guidance later.

Do not make required security, legal, or safety setup appear optional. Explain the dependency.

Use a skeleton only when the final structure is predictable. Use a compact spinner or progress indicator for short indeterminate work. Provide failure and retry behavior rather than showing an endless loader.

For first-use empty states, explain the destination and lead to the primary creation or import action. For no-results states, acknowledge the query or filter and offer recovery.

Avoid generic illustrations and identical copy for every kind of emptiness.

## 11. Motion and haptics

Use motion to preserve spatial continuity, confirm state changes, and clarify relationships.

- Animate navigation and sheets consistently with platform expectations.
- Keep background scaling, blur, parallax, and overshoot restrained.
- Provide immediate pressed, selected, loading, success, and error feedback.
- Pair haptics with meaningful confirmations or state boundaries, not every tap.
- Respect reduced-motion settings.
- Keep the interface understandable without animation or haptics.

Do not let polish conceal latency, unclear navigation, or missing states.

## 12. Tablet and foldable adaptation

Tablet is not simply a larger phone or a smaller desktop.

Retain handheld rules for touch, keyboard avoidance, gestures, safe areas, text scaling, and platform navigation. Add width-specific structure only when it improves the task.

Useful tablet patterns include:

- list-detail split view;
- navigation rail or adaptive sidebar for stable destinations;
- persistent inspector when the source remains useful;
- two-pane creation or review workflows;
- larger sheets that keep meaningful context visible;
- drag and drop when the platform supports it and a visible alternative exists.

Avoid stretching a single phone column across the full width. Also avoid forcing a dense desktop dashboard onto touch users.

Classify a tablet workflow as hybrid when keyboard and pointer are primary. In that case, load both `desktop.md` and `handheld.md`, then resolve conflicts by input mode and platform convention:

- use desktop guidance for density, keyboard, multi-pane comparison, and stable URLs;
- use handheld guidance for targets, gestures, safe areas, on-screen keyboard, and platform navigation.

For foldables, test folded and unfolded postures, hinge or occlusion areas, continuity during posture changes, and whether a split layout creates real value.

## 13. Handheld stack routing

Handheld and native stacks:

- `flutter`
- `jetpack-compose`
- `react-native`
- `swiftui`

Examples:

```bash
python scripts/search.py "bottom navigation and empty states" --device handheld --domain ux
python scripts/search.py "keyboard-safe form" --device handheld --stack react-native
python scripts/search.py "adaptive tablet split view" --device handheld --stack swiftui
```

Use `--design-system --device handheld` for a touch-first app design-system recommendation.

## 14. Handheld visual examples

- Keyboard and autocomplete: `../assets/visual-examples/handheld/mobile-keyboard-and-autocomplete.png`
- Sheet or new screen: `../assets/visual-examples/handheld/modal-vs-new-screen.png`
- Optional onboarding: `../assets/visual-examples/handheld/onboarding-skip-option.png`
- OTP input: `../assets/visual-examples/handheld/otp-input-pattern.png`
- Touch-optimized control: `../assets/visual-examples/handheld/touch-optimized-native-control.png`

Use the shared examples in `common.md` for hierarchy, color, typography, controls, forms, and states.

## 15. Handheld review checklist

- Is the screen designed around one primary task rather than a compressed desktop layout?
- Are top-level destinations stable, recognizable, and suitable for the chosen navigation?
- Is back behavior predictable across pages, sheets, dialogs, and focused modes?
- Does each section have one dominant reading or movement axis?
- Are cards used for meaningful grouping rather than by default?
- Are nested containers consuming unnecessary width?
- Is a bottom sheet used for a bounded contextual task rather than a complex workflow?
- Are primary, destructive, safety-critical, and time-sensitive actions discoverable?
- Can every essential gesture action be completed through another visible path?
- Do targets, spacing, typography, safe areas, keyboard behavior, and text scaling work on real devices?
- Do fields use the correct keyboard, autocomplete, focus behavior, and recovery messages?
- Does OTP support paste, autofill, backspace, resend, and assistive technology?
- Are first-use and no-results states distinct?
- Does motion explain state and hierarchy rather than decorate the interface?
- Does tablet adaptation preserve handheld interaction while using additional width productively?
