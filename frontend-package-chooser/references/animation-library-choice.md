# Animation Library Choice

Use this reference only when the user explicitly asks for an animation dependency. The default remains CSS transitions, `@starting-style`, or WAAPI for simple predetermined movement, as defined by `$web-and-app-animation`.

## Anime.js

`animejs` is a framework-neutral JavaScript engine. It is a good candidate when the actual requirement needs several of these together:

- a timeline coordinating many DOM or SVG targets;
- staggered animation, path drawing, or SVG attribute animation;
- text split, scramble, or type effects that are a real part of the product;
- programmatic scroll-linked animation or draggable behavior;
- the project is not React-specific, or it needs one engine across DOM, SVG, Canvas/WebGL, and optional Three.js work.

It is not a reason to replace an established project motion library, and it is too much for an opacity/transform transition, one menu, routine hover feedback, or frequent controls. Respect reduced motion, bundle size, and the current product motion system.

Before recommending it, inspect the existing package manifest and verify the current official Anime.js documentation, release health, framework fit, and license. If the user asks only how motion should feel or work, route to `$web-and-app-animation` instead of choosing a package.
