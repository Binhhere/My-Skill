# Flutter Navigation and Motion

This reference distills the official Flutter `animations` package. Use it to choose a pattern from the state relationship, not as a catalogue of effects.

| State relationship | Use | Typical case |
| --- | --- | --- |
| A visible container becomes the destination | `OpenContainer` | card/list item/FAB/search field to detail |
| States have a directional or hierarchical relationship | `SharedAxisTransition` or `SharedAxisPageTransitionsBuilder` | onboarding x-axis, stepper y-axis, parent-child z-axis |
| States replace each other without a strong spatial relationship | `FadeThroughTransition` or `FadeThroughPageTransitionsBuilder` | bottom-navigation destination, account switcher, refresh result |
| A bounded surface enters or exits in place | `FadeScaleTransition` or `showModal` | dialog, menu, snackbar, FAB modal |
| A child changes in one stable area | `PageTransitionSwitcher` | local tab/step/body replacement |

## Safe integration

1. Check the project's Flutter/Dart constraints before changing `pubspec.yaml`. `animations` v2.2.0 requires Flutter 3.38+ and Dart 3.10+.
2. Keep the existing router/Navigator, theme, colors, shapes, and ownership rules. A transition must not become a second navigation system.
3. `OpenContainer` keeps both builders alive while it transitions. Avoid duplicated expensive work, duplicated side effects, and independently keyed copies of mutable state.
4. Prefer established platform conventions over forcing Material motion. If the app deliberately uses Cupertino/native transitions, keep that decision unless the user changes it.
5. Test opening, closing, fast repeated input, returned result values, and visual clipping/shadows. Test on Android/iOS when the route is platform-facing.
