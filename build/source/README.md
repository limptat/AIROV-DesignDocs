AIROV is an AI-enabled remote operations platform: operators on shore pilot, stream and analyse underwater vehicles (ROVs) working offshore. Tagline: **Intelligence in Motion**. The visual direction is *Deep Ocean Technology*: dark navy depths, light that reads like sonar and instrument glow, precise geometry. Personality: intelligent, precise, reliable, innovative, industrial. The product is dark by default, with a light mode for daylight rooms. Write the name in capitals, **AIROV**; the product is **AIROV**.

Developers: the **For developers** section has every token as copy-ready Tailwind, CSS, TypeScript and DTCG JSON.

## Colour

- Dark mode is the default and the brand's home. Light mode swaps the same tokens under `data-color-mode="light"` on `<html>`; never write a separate light colour into a component.
- Token names describe a **role**, not a hue: `color-ice` is the text colour (Ice White in dark mode, deep navy in light), `color-abyss` is the page (deep navy in dark, Ice White in light).
- Grounds, from back to front: `color-abyss` page → `color-trench` panels and dialogs → `color-hull` menus, toasts and raised controls.
- Text is `color-ice`. Secondary text is `color-ice` at reduced opacity: 70% for supporting lines, 60–65% for paragraphs, 50–55% for metadata. In light mode, use 72% or more for anything under 24px so it stays at least 4.5:1.
- Hairlines and tints are `color-ice` at low opacity, never a grey: 7% panel borders, 8–10% control borders, 14% field borders; 3–6% fills on quiet buttons, 10% when pressed.
- One primary action per view, in `color-sea` with a white label. Buttons inside panels and cards are secondary. A primary button you can't use yet turns neutral; a busy one keeps its colour.
- `color-electric` is for focus, selection and signal only. `color-aqua` means live or healthy and nothing else. `color-warn` means waiting or caution. `color-alert` means error or destructive.
- Status pills put the status colour on a 10% tint of itself with a 30% border (`.pill-live`, `.pill-warn`, `.pill-alert`).
- Vision colours its data ports by type: image `color-sea`, telemetry `color-aqua`, predictions `color-warn`, QC `color-mist`. Ports connect only when the type matches.
- `color-signature` carries the brand in the logo and large brand moments (the login depth gradient). It is too dark for text in dark mode.
- Live dots and globe markers in light mode are `#00A08E`, a brighter teal than text-safe `color-aqua`: they are marks, not text (3.27:1 on white).

## Type

- Two families: **Archivo** (`--font-sans`) for everything, **JetBrains Mono** (`--font-mono`) for machine values: stream keys, IDs, addresses, telemetry and counters. Both are variable fonts in `fonts/`.
- Archivo's width axis gives the brand its industrial headline: set `type-display` at `font-stretch: 125%`, `type-page-title` and `type-brand-title` at 112%. Everything else stays at 100%.
- Weights: 400 for reading, 500 for labels and navigation, 600 for buttons and headings, 700 only for the LIVE badge.
- Headlines tighten slightly (`-0.01em`; `-0.025em` for `type-display`) and use line height 1.25 or less.
- UI text is 14px (`type-body`); labels and pills 13px; metadata 12px. Paragraphs of explanation take line height 1.625.
- Mono values are never truncated silently: wrap keys with `break-all` or truncate with a copy button next to them.

## Space, size and shape

- Everything sits on a 4px grid (the `space-*` tokens are Tailwind's steps).
- Controls share fixed heights: `size-control` 40px for buttons, fields, value boxes and tabs; `size-control-sm` 32px in dense toolbars; `size-control-lg` 48px for the one main action of an empty state. The app header is `size-header`, 64px.
- Panels pad `space-5`; dialogs `space-6`. Pages use a `space-4` gutter on phones and `space-6` from 1024px.
- Corners grow with the size of the surface: `radius-md` small controls and tooltips, `radius-lg` buttons and fields, `radius-xl` menus and toasts, `radius-2xl` panels and dialogs, `radius-full` pills, toggles, avatars and dots.
- The layout works from 360px wide. The workflow editor (Vision) is built for large screens.

## Surfaces and elevation

- In dark mode, depth comes from the three grounds and hairlines, not shadows. Panels have a 7% `color-ice` border and no shadow.
- Only floating layers cast shadows: `shadow-tip`, `shadow-menu`, `shadow-toast`, `shadow-dialog`. In light mode panels get the faint `shadow-panel`.
- Dialogs dim the page with `color-abyss` at 72% and a 4px blur (light mode: navy at 32%).
- Toasts and the sticky header are slightly translucent (`color-hull` at 95%, `color-abyss` at 85%) with a backdrop blur.

## Hierarchy

- The eye goes first to what the page is for: the page heading and its one primary action, then the panels of work, then everything else.
- Every page opens the same way: `.page-title`, one sentence of `.page-lede` (15px, `color-ice` 60%, 72% by day), the status and actions on the right. An action for one panel goes in that panel's header (Sync's *Pause all* beside *Add folder*).
- Key figures sit on filled cards (`.stat`) with no outline and no shadow, a level below the panels: `color-sea` 6% by day (the same fill as Pilot's *How streaming works* cards), a flat 5% `color-ice` fill at night, each with an icon for what it measures. The figure leads; a figure that blocks the work fills its card in `color-alert`, one that needs attention colours only the figure.
- Callouts are filled, like a toast: no border, a soft fill in their tone, the icon in a round badge. Keep them for what matters on the page.
- Every count beside a label is one filled badge (`.count`); on the selected tab or an active chip it turns blue.
- Inside a panel, cards are filled rather than outlined, and list rows are divided by 1px `color-ice` hairlines (7%, 10% by day).

## States

- **Focus**: every interactive element shows a solid 2px `color-electric` outline with a 2px offset on keyboard focus (`:focus-visible`). Fields show focus with a `color-electric` border and a 4px ring at 15%.
- **Hover**: raise the fill or text one step (`color-ice` 6% → 10% fill; 60% → 100% text). Primary buttons go to `#0A78F2` on hover and `#0560C9` when pressed.
- **Current / selected**: full-strength text plus a 2px underline, `color-electric` in dark mode and `color-sea` in light (`.nav-link`, `.tab`).
- **Disabled**: 50% opacity and a not-allowed cursor. A disabled button shows no tooltip. A disabled primary button turns neutral instead (`color-ice` 7% fill); with `aria-busy="true"` it keeps its colour.
- **Invalid**: `color-alert` border and ring, with the message in words below the field.
- **On / off**: `.toggle` turns `color-aqua` with the knob on the right.

## Logo

- Use the files on this page; never redraw or recolour them yourself. On white and light grounds use the colour wordmark `airov-logo`; on Signature Blue and dark grounds the reversed one, `airov-logo-reversed` (A in Sea Blue and Electric Cyan, "IROV" in Electric Cyan).
- Use the one-colour wordmarks only where colour isn't possible: `airov-logo-black` on light grounds, `airov-logo-white` on dark grounds and photos.
- For app icons, profile pictures and avatars, use the `airov-icon` files: the A alone on a transparent square, in colour, reversed, black or white. Don't add a circle or rounded corners; the app store, the OS or the avatar slot applies its own shape.
- Every file comes as SVG (for screens and code) and PNG (for documents, slides and places that don't take SVG).
- In the app header the logo is 22px tall. Below 640px wide, show the A symbol alone (`airov-symbol-reversed.svg` dark, `airov-symbol.svg` light).
- Swap logos with the mode by placing both and toggling with `.logo-for-dark` / `.logo-for-light`.
- `favicon.svg` is the A on a transparent square, for browser tabs.

## Iconography

- Line icons on a 24px grid, 2px stroke, round caps and joins, no fill, drawn inline as SVG with `stroke="currentColor"` so they take the text colour. They come from Lucide (lucide.dev, ISC License): take any new icon from Lucide, so it matches.
- Default size 16px (`size-4`) beside 13–14px text, 20px (`size-5`) in large buttons. A confirmation tick uses a 2.5px stroke.
- A solid glyph only where a shape must read at a glance: the play triangle in "Start session".
- In callouts the icon sits in a round badge of the callout's tone (16px icon, 30px badge). On stat cards it stands alone at the top right, 18px, muted grey (`color-ice` 45%) with a 1.75 stroke and no background.
- Icon-only buttons always have an `aria-label` and a tooltip with the same words (`data-tip`).
