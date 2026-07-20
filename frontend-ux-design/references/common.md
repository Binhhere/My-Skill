# Common UI/UX Knowledge

Use this reference for principles that apply across desktop, web, phone, and tablet interfaces. Load it before a device-specific reference when the task involves meaningful design, review, or implementation decisions.

## Contents

1. Frame the user task
2. Information architecture and content priority
3. Visual hierarchy and consistency
4. Interaction states and feedback
5. Control and choice decisions
6. Forms and microcopy
7. Loading, empty, error, and success states
8. Color, typography, icons, and surfaces
9. Behavioral UX and decision architecture
10. Accessibility, trust, and user autonomy
11. Reviewing AI-generated interfaces
12. Common visual examples
13. Common review checklist

## 1. Frame the user task

Start from the product, audience, and task rather than from a visual style.

For each screen or flow, identify:

1. the user who reaches it;
2. the single primary outcome;
3. the information required to reach that outcome;
4. the next likely action;
5. the states and recovery paths the product must support;
6. the trust, safety, permission, or legal information that must remain visible.

Do not add controls, cards, metrics, charts, or decoration merely to fill space. A visible element must support orientation, a decision, an action, status, trust, or recovery.

## 2. Information architecture and content priority

Define a clear priority order:

1. primary object, message, or task;
2. primary action;
3. supporting information;
4. secondary actions and controls;
5. decoration.

A quick glance should reveal the first and second focal points. Use size, weight, contrast, placement, proximity, alignment, and whitespace to create the order.

Keep repeated information only when its context changes the decision a user can make. Do not repeat the same KPI, summary card, or action row across several destinations without a task-specific reason.

Use progressive disclosure for advanced or infrequent options. Preserve enough summary information for users to understand the current configuration without opening every detail.

## 3. Visual hierarchy and consistency

Use consistent design tokens and behavior for elements with the same role:

- semantic color roles;
- spacing scale;
- typography roles;
- corner radii;
- icon family;
- button hierarchy;
- surface and border treatment;
- interaction feedback.

Consistency does not mean every element looks identical. A visual difference must communicate a difference in role, priority, state, or interaction.

Use more space between groups than within a group. Align related edges and repeated components. Prefer whitespace and grouping before adding more cards, borders, or background blocks.

Avoid unnecessary nested surfaces. Nest a container only when the inner element is a distinct object or interaction boundary.

## 4. Interaction states and feedback

Define the states a component can enter instead of leaving developers to infer them.

At minimum, consider:

- default;
- hover where a pointer exists;
- pressed;
- focus;
- selected;
- disabled;
- loading;
- success;
- error.

Selections must remain visible during quick scanning. Combine suitable cues such as background, border, checkmark, text weight, icon, or shape. Do not rely on color alone.

Every user action must produce immediate, perceivable feedback. Feedback should explain whether the action was accepted, is still processing, succeeded, failed, or requires correction.

Preserve user-entered data after recoverable errors. Do not erase work because a request failed.

## 5. Control and choice decisions

Choose controls from the selection model, not from visual preference.

### Radio buttons

Use radio buttons when options are mutually exclusive and users choose one item from a visible set.

- Show important options together when practical.
- Use a default only when it is safe, likely, visible, and easy to change.
- Permit no selection when the choice is optional.

### Checkboxes

Use checkboxes when options are independent or users may select multiple items.

- Make the label and checkbox one shared hit target.
- Use a checkbox for values collected and submitted as part of a form.

### Switches

Use a switch for a single setting that takes effect immediately. Use a checkbox when the value is saved with other form data.

### Direct choices and selectors

Expose two or three short choices directly instead of hiding them in a dropdown. Use a select, combobox, or searchable picker when the list is long, space is constrained, or simultaneous comparison is not useful.

For long lists:

- support typing and browsing;
- keep the query visible;
- show no-match and empty states;
- support keyboard or assistive-technology navigation where applicable;
- do not require users to know the exact term before searching.

### Single-page and multi-step flows

Use one page when the form is short, coherent, and easy to scan.

Use multiple steps when:

- the flow contains several logical sections;
- later questions depend on earlier answers;
- uploads or complex choices need explanation;
- a review step reduces costly mistakes;
- save-and-resume matters.

Do not split a tiny form into artificial steps. Do not keep a complex workflow on one page merely to reduce clicks.

For multi-step flows, preserve data, show accurate progress or clear step names, support backward movement, and reveal only relevant branches.

### Labels and icons

Use text labels when clarity, discoverability, localization, or content richness matters. Use icon-only controls only for established meanings, and provide accessible names.

Do not remove labels solely to make an interface look cleaner.

## 6. Forms and microcopy

### Labels, hints, and masks

Provide a persistent label. Do not use placeholder text as the only label.

Use helper text or a mask when the expected format is not obvious, such as dates, phone numbers, IDs, or password requirements.

Auto-format only when it preserves cursor position, copy and paste, assistive-technology behavior, and the actual value.

### Search fields

Describe the searchable domain instead of using only `Search`. Examples: `Search assets`, `Search by transfer ID`, or `Artists, albums, or songs`.

### Field states

Distinguish empty, focused, filled, invalid, valid when useful, disabled, read-only, loading, and autofilling states. A filled field is not the same as a focused field.

### Validation and recovery

Place validation near the field or action that caused it.

A useful error message:

1. identifies the problem;
2. explains the requirement when useful;
3. states how to recover;
4. preserves the user's work.

Prefer `Password must contain at least 8 characters` over `Something went wrong`.

Do not validate every keystroke before the user has had a fair chance to complete the value. Validate on blur, submit, or when failure is already certain.

### Action labels

Name actions after their result or destination.

Prefer:

- `Save changes`;
- `Discard changes`;
- `Download report`;
- `Review photos`;
- `Create transfer`.

Avoid vague labels such as `Click here`, `Submit`, `Yes`, or `No` when the outcome is not obvious. `Continue` is acceptable when the next step is already clear.

For confirmations, use explicit paired actions such as `Keep editing` and `Discard changes`.

### Concise interface copy

Front-load meaningful words. Use numerals for counts, time, sizes, progress, and metrics when they improve scanning. Use active voice when the actor matters and passive voice when the state matters more.

Keep terminology consistent across labels, confirmations, notifications, and documentation. Avoid double negatives, manipulative decline copy, shame, hidden consequences, and word-for-word localization.

## 7. Loading, empty, error, and success states

Use a skeleton when the final content structure is predictable and previewing it helps orientation. Match the real layout closely enough to avoid a large shift.

Use a spinner or compact progress indicator for short indeterminate work, blocking actions, or operations without a stable layout.

Do not use loading treatments to conceal stalled or failed requests. Provide timeout, retry, cancellation, or offline guidance when relevant.

Distinguish first-use emptiness from no-results emptiness.

- **First use:** explain what belongs here and lead to the primary creation or import action.
- **No results:** acknowledge the query or filter and offer relevant recovery, such as clearing filters, correcting a term, broadening the query, or returning to the unfiltered state.

Success feedback should confirm the result and expose the next useful action without interrupting routine work unnecessarily.

## 8. Color, typography, icons, and surfaces

Assign colors a job:

- neutral and base surfaces;
- primary brand or action;
- supporting accent;
- focus and selected state;
- success, warning, error, and information;
- data visualization where needed.

Limit competing high-attention colors. Accompany semantic color with text, icon, shape, or another non-color cue.

Treat dark mode as a separate palette, not a color inversion. Re-evaluate text brightness, surfaces, elevation, borders, accent saturation, imagery, focus, disabled, and semantic states.

Use one primary typeface and add another only when it has a clear role. Build hierarchy through size, weight, line height, spacing, and width rather than through many unrelated fonts.

Keep icons consistent in optical weight, stroke or fill logic, complexity, corner treatment, and metaphor. Do not use emoji as default interface icons.

Prefer the lightest separation method that communicates structure:

1. whitespace;
2. background contrast;
3. divider or subtle border;
4. shadow or elevation when depth matters.

Use heavy shadows only when the spatial model needs elevation. Avoid decoration that competes with the task.

For nested rounded surfaces, fit the inner curve to the outer surface instead of blindly repeating the same radius. Use optical judgment rather than a fixed formula.

## 9. Behavioral UX and decision architecture

Use behavioral patterns to reduce avoidable effort and clarify consequences, not to override user autonomy.

### Smart defaults

Use defaults when the product has strong evidence about the likely answer and the choice is low-risk and easy to change.

Good uses include restoring a previous selection, inferring locale or time zone with a correction path, or prefilling known project data with permission.

Do not preselect consent, marketing permission, paid upgrades, insurance, donations, or irreversible actions merely to improve conversion.

### Honest progress

Count only real completed work. Keep the denominator stable or explain branches. Show what remains and allow back, save, resume, or skip when appropriate.

Never fabricate a head start or hide the real remaining effort.

### Value before gating

When feasible, let users experience a useful result before requiring an account or payment. Ask for signup when it provides a clear benefit such as saving, syncing, sharing, or continuing across devices.

### Constructive user investment

Let users shape useful work before signup when the product supports it, preserve that work through the account step, explain expiration, and avoid artificial busywork or sunk-cost pressure.

### Legitimate consequence framing

State real consequences precisely: what will happen, when, what is affected, whether it is reversible, and what the user can do next.

Avoid fake countdowns, exaggerated threats, hostile decline labels, or invented loss.

### Truthful anchoring and contrast

Use real comparisons. Show the full billed amount, renewal terms, important limits, and the basis for a recommendation. Do not inflate reference prices or visually suppress meaningful alternatives.

Treat behavioral changes as hypotheses. Track task success, activation, retention, regret, refunds, cancellations, support complaints, accessibility, and trust rather than only immediate clicks.

## 10. Accessibility, trust, and user autonomy

Preserve visible focus, sufficient contrast, semantic structure, accessible names, logical reading order, scalable text, reduced-motion support, and non-color state cues.

Establish trust where money, health, identity, permissions, destructive actions, or irreversible changes are involved.

Make consequential actions explicit. Confirm destructive operations proportionately and keep cancellation neutral.

Do not hide costs, permissions, renewal terms, data loss, or important constraints inside secondary text.

## 11. Reviewing AI-generated interfaces

Treat an AI-generated interface as a functional draft, not as a design system.

Review in this order:

1. identify the primary task and necessary information;
2. inventory repeated metrics, cards, controls, and destinations;
3. remove filler and repair information architecture;
4. reduce action clutter and choose suitable containers;
5. verify states, accessibility, and recovery;
6. refine visual language only after structure and behavior are coherent;
7. verify the correct device-specific behavior.

Look for common generator artifacts:

- repeated KPI rows;
- unrelated content forced into identical card grids;
- decorative chips, badges, or icons without meaning;
- placeholder analytics or unsupported controls;
- excessive gradients, shadows, or floating surfaces;
- routes that exist only because a template created them;
- generic copy that does not match the product language.

Preserve choices that already fit the product. Prefer the smallest coherent change that fixes the user problem. Do not invent backend features or data semantics to imitate a reference image.

For a review, provide:

1. strengths worth preserving;
2. findings grouped by structure, interaction, visual language, and product presentation;
3. evidence from the current interface or code;
4. a redesign plan ordered by impact and dependency;
5. risks introduced by the proposed changes;
6. verification steps.

## 12. Common visual examples

Open only the examples relevant to the current decision.

- Hierarchy: `../assets/visual-examples/common/visual-hierarchy-good-vs-bad.png`
- Content priority: `../assets/visual-examples/common/content-minimalism.png`
- Grouping: `../assets/visual-examples/common/group-related-elements.png`
- States: `../assets/visual-examples/common/component-state-matrix.png`
- Selection visibility: `../assets/visual-examples/common/selected-state-weak-vs-strong.png`
- Radio versus checkbox: `../assets/visual-examples/common/radio-vs-checkbox.png`
- Direct choices versus dropdown: `../assets/visual-examples/common/direct-options-vs-dropdown.png`
- Searchable selection: `../assets/visual-examples/common/searchable-and-browsable-select.png`
- Explicit action labels: `../assets/visual-examples/common/action-labels-yes-no-vs-explicit.png`
- Input hints: `../assets/visual-examples/common/input-helper-and-mask-hints.png`
- Focus versus filled state: `../assets/visual-examples/common/focus-vs-filled-field-state.png`
- Inline validation: `../assets/visual-examples/common/inline-validation-specific-vs-generic.png`
- Search placeholder: `../assets/visual-examples/common/specific-search-placeholder.png`
- Field boundaries: `../assets/visual-examples/common/boxed-vs-underlined-fields.png`
- Form alignment: `../assets/visual-examples/common/form-label-alignment.png`
- Skeleton versus spinner: `../assets/visual-examples/common/skeleton-vs-spinner-loading.png`
- Color restraint: `../assets/visual-examples/common/purposeful-color-vs-chaotic-color.png`
- Semantic colors: `../assets/visual-examples/common/semantic-feedback-colors.png`
- Destructive actions: `../assets/visual-examples/common/destructive-action-color.png`
- Dark mode: `../assets/visual-examples/common/dark-mode-adaptation.png`
- Typography: `../assets/visual-examples/common/typography-generic-vs-intentional.png`
- Icon consistency: `../assets/visual-examples/common/icon-consistency-checklist.png`
- Surfaces and shadows: `../assets/visual-examples/common/borders-vs-heavy-shadows.png`
- Nested radii: `../assets/visual-examples/common/nested-border-radius.png`
- Text versus icon navigation: `../assets/visual-examples/common/text-vs-icon-navigation.png`

## 13. Common review checklist

- Can the user identify the screen purpose and next action quickly?
- Does every visible element support a real task, decision, state, or trust need?
- Are primary and secondary actions visually distinct?
- Are interactive, selected, disabled, expandable, and destructive states clear?
- Does every action produce feedback?
- Are empty, loading, error, success, and disabled states covered?
- Are labels and messages written from the user's perspective?
- Are consequential defaults, comparisons, warnings, and prices truthful and reversible?
- Is meaningful work preserved through errors, signup, navigation, refresh, or return?
- Are contrast, focus, semantic structure, scalable text, and reduced motion supported?
- Does the interface use the correct device-specific reference rather than applying one surface's conventions to another?
