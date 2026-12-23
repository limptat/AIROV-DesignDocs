# For developers

Everything on this page is ready to copy. The values match `platform/src/styles.css`; rebuild with `build/build.py` when platform changes.

## What to take

| You need | Take |
| --- | --- |
| Every token as data (for scripts, Style Dictionary, a Figma plugin) | `project/tokens.json`, or the DTCG block below |
| CSS variables for a Tailwind v4 app (the AIROV stack) | The `@theme` block below → your `src/styles.css` |
| CSS variables without Tailwind | The plain CSS block below, or `project/tokens.css` (the page builds it; it uses `data-theme` instead of `data-color-mode`) |
| Colours in canvas, D3 or WebGL code (the Fleet globe) | The TypeScript block below |
| Component styles without Tailwind | `project/components/bundle.css` (plain CSS, light mode included) |
| Fonts | `project/fonts/archivo-variable.woff2`, `project/fonts/jetbrains-mono-variable.woff2` (both SIL Open Font License) |
| Logos | The **Assets** page → Logos |

Colour mode is an attribute on `<html>`: `data-color-mode="dark"` (default) or `"light"`. Put `data-color-mode="dark"` on any element to keep it dark inside a light page (video players do this).

## Tailwind v4 (`src/styles.css`)

Paste after `@import "tailwindcss";`. This gives you `bg-sea`, `text-ice/70`, `border-electric`, `rounded-2xl` and so on. Tailwind's default spacing and radius scales already match the AIROV ones, so only colours and fonts are declared. Shadows stay Tailwind utilities tinted with `shade`, e.g. `shadow-2xl shadow-shade/50`.

```css
@custom-variant light (&:where([data-color-mode="light"], [data-color-mode="light"] *):not(:where([data-color-mode="dark"], [data-color-mode="dark"] *)));

@font-face {
  font-family: "Archivo";
  src: url("/fonts/archivo-variable.woff2") format("woff2");
  font-weight: 100 900;
  font-stretch: 62% 125%;
  font-display: swap;
}
@font-face {
  font-family: "JetBrains Mono";
  src: url("/fonts/jetbrains-mono-variable.woff2") format("woff2");
  font-weight: 100 800;
  font-display: swap;
}

/* Dark-mode values. "static" keeps every variable in the CSS, so scripts can read them. */
@theme static {
  --color-signature: #00338F; /* Signature Blue */
  --color-sea: #026BE3;       /* Sea Blue: primary actions */
  --color-electric: #00CCFF;  /* Electric Cyan: focus, selection */
  --color-aqua: #45D6C5;      /* Aqua Teal: live, healthy */
  --color-ice: #EAF2F5;       /* text; hairlines and tints at low opacity */
  --color-abyss: #020A1C;     /* page background */
  --color-trench: #051632;    /* panels, dialogs */
  --color-hull: #0A2049;      /* menus, toasts, raised controls */
  --color-warn: #F5B544;      /* waiting, warnings */
  --color-alert: #FF7A85;     /* errors, destructive actions */
  --color-mist: #8FA3BF;      /* neutral metadata */
  --color-shade: #000000;     /* shadow colour */
}

@theme {
  --font-sans: "Archivo", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}

@layer base {
  html { color-scheme: dark; }
  [data-color-mode="light"] {
    color-scheme: light;
    --color-electric: #0079A8;
    --color-aqua: #00857A;
    --color-ice: #0B1E3F;
    --color-abyss: #EAF2F5;
    --color-trench: #FFFFFF;
    --color-hull: #FFFFFF;
    --color-warn: #875400;
    --color-alert: #C8323F;
    --color-mist: #5A6E8A;
    --color-shade: rgba(11, 30, 63, 0.4);
  }
  [data-color-mode="dark"] {
    color-scheme: dark;
    --color-electric: #00CCFF;
    --color-aqua: #45D6C5;
    --color-ice: #EAF2F5;
    --color-abyss: #020A1C;
    --color-trench: #051632;
    --color-hull: #0A2049;
    --color-warn: #F5B544;
    --color-alert: #FF7A85;
    --color-mist: #8FA3BF;
    --color-shade: #000000;
    color: var(--color-ice);
  }
  body { @apply bg-abyss font-sans text-ice antialiased; }
}
```

## Plain CSS variables (no Tailwind)

```css
:root,
[data-color-mode="dark"] {
  --color-signature: #00338F; /* Signature Blue */
  --color-sea: #026BE3;       /* Sea Blue: primary actions */
  --color-electric: #00CCFF;  /* Electric Cyan: focus, selection */
  --color-aqua: #45D6C5;      /* Aqua Teal: live, healthy */
  --color-ice: #EAF2F5;       /* text; hairlines and tints at low opacity */
  --color-abyss: #020A1C;     /* page background */
  --color-trench: #051632;    /* panels, dialogs */
  --color-hull: #0A2049;      /* menus, toasts, raised controls */
  --color-warn: #F5B544;      /* waiting, warnings */
  --color-alert: #FF7A85;     /* errors, destructive actions */
  --color-mist: #8FA3BF;      /* neutral metadata */
  --color-shade: #000000;     /* shadow colour */
  --shadow-panel: none;
  --shadow-tip: 0 10px 15px -3px rgba(0, 0, 0, 0.3), 0 4px 6px -4px rgba(0, 0, 0, 0.3);
  --shadow-menu: 0 25px 50px -12px rgba(0, 0, 0, 0.4);
  --shadow-toast: 0 25px 50px -12px rgba(0, 0, 0, 0.4);
  --shadow-dialog: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
}

[data-color-mode="light"] {
  --color-electric: #0079A8;
  --color-aqua: #00857A;
  --color-ice: #0B1E3F;
  --color-abyss: #EAF2F5;
  --color-trench: #FFFFFF;
  --color-hull: #FFFFFF;
  --color-warn: #875400;
  --color-alert: #C8323F;
  --color-mist: #5A6E8A;
  --color-shade: rgba(11, 30, 63, 0.4);
  --shadow-panel: 0 1px 3px 0 rgba(11, 30, 63, 0.04), 0 1px 2px -1px rgba(11, 30, 63, 0.04);
  --shadow-tip: 0 10px 15px -3px rgba(11, 30, 63, 0.12), 0 4px 6px -4px rgba(11, 30, 63, 0.12);
  --shadow-menu: 0 20px 25px -5px rgba(11, 30, 63, 0.1), 0 8px 10px -6px rgba(11, 30, 63, 0.1);
  --shadow-toast: 0 25px 50px -12px rgba(11, 30, 63, 0.16);
  --shadow-dialog: 0 25px 50px -12px rgba(11, 30, 63, 0.2);
}

:root {
  --font-sans: "Archivo", ui-sans-serif, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
  --radius-sm: 4px;
  --radius-md: 6px;
  --radius-lg: 8px;
  --radius-xl: 12px;
  --radius-2xl: 16px;
  --radius-full: 9999px;
  --size-toggle: 24px;
  --size-pill: 28px;
  --size-control-sm: 32px;
  --size-control: 40px;
  --size-control-lg: 48px;
  --size-header: 64px;
  /* spacing: Tailwind's 4px scale; space-1_5 = gap-1.5 = 6px */
  --space-0_5: 2px;
  --space-1: 4px;
  --space-1_5: 6px;
  --space-2: 8px;
  --space-2_5: 10px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-6: 24px;
  --space-8: 32px;
  --space-10: 40px;
  --space-12: 48px;
  --space-14: 56px;
  --space-24: 96px;
}
```

## TypeScript (canvas, D3, WebGL)

Canvas drawings can't read CSS variables, so the Fleet globe keeps its own palette. Use this object and redraw when the mode changes.

```ts
export type ColorMode = 'dark' | 'light';

export const AIROV_COLORS = {
  dark: {
    signature: '#00338F',
    sea: '#026BE3',
    electric: '#00CCFF',
    aqua: '#45D6C5',
    ice: '#EAF2F5',
    abyss: '#020A1C',
    trench: '#051632',
    hull: '#0A2049',
    warn: '#F5B544',
    alert: '#FF7A85',
    mist: '#8FA3BF',
    shade: '#000000',
  },
  light: {
    signature: '#00338F',
    sea: '#026BE3',
    electric: '#0079A8',
    aqua: '#00857A',
    ice: '#0B1E3F',
    abyss: '#EAF2F5',
    trench: '#FFFFFF',
    hull: '#FFFFFF',
    warn: '#875400',
    alert: '#C8323F',
    mist: '#5A6E8A',
    shade: 'rgba(11, 30, 63, 0.4)',
  },
} as const satisfies Record<ColorMode, Record<string, string>>;

// Live dots and globe markers in light mode use a brighter teal than text-safe aqua.
export const LIVE_MARK_LIGHT = '#00A08E';

export const colorsFor = (mode: ColorMode) => AIROV_COLORS[mode];
```

## Design-token JSON (W3C DTCG)

For Style Dictionary, or Tokens Studio if the team ever wants the same values in Figma. `dark` and `light` are token sets; `global` holds the values shared by both.

```json
{
  "dark": {
    "color": {
      "signature": { "$type": "color", "$value": "#00338F" },
      "sea": { "$type": "color", "$value": "#026BE3" },
      "electric": { "$type": "color", "$value": "#00CCFF" },
      "aqua": { "$type": "color", "$value": "#45D6C5" },
      "ice": { "$type": "color", "$value": "#EAF2F5" },
      "abyss": { "$type": "color", "$value": "#020A1C" },
      "trench": { "$type": "color", "$value": "#051632" },
      "hull": { "$type": "color", "$value": "#0A2049" },
      "warn": { "$type": "color", "$value": "#F5B544" },
      "alert": { "$type": "color", "$value": "#FF7A85" },
      "mist": { "$type": "color", "$value": "#8FA3BF" },
      "shade": { "$type": "color", "$value": "#000000" }
    }
  },
  "light": {
    "color": {
      "signature": { "$type": "color", "$value": "#00338F" },
      "sea": { "$type": "color", "$value": "#026BE3" },
      "electric": { "$type": "color", "$value": "#0079A8" },
      "aqua": { "$type": "color", "$value": "#00857A" },
      "ice": { "$type": "color", "$value": "#0B1E3F" },
      "abyss": { "$type": "color", "$value": "#EAF2F5" },
      "trench": { "$type": "color", "$value": "#FFFFFF" },
      "hull": { "$type": "color", "$value": "#FFFFFF" },
      "warn": { "$type": "color", "$value": "#875400" },
      "alert": { "$type": "color", "$value": "#C8323F" },
      "mist": { "$type": "color", "$value": "#5A6E8A" },
      "shade": { "$type": "color", "$value": "rgba(11, 30, 63, 0.4)" }
    }
  },
  "global": {
    "spacing": {
      "0_5": { "$type": "dimension", "$value": "2px" },
      "1": { "$type": "dimension", "$value": "4px" },
      "1_5": { "$type": "dimension", "$value": "6px" },
      "2": { "$type": "dimension", "$value": "8px" },
      "2_5": { "$type": "dimension", "$value": "10px" },
      "3": { "$type": "dimension", "$value": "12px" },
      "4": { "$type": "dimension", "$value": "16px" },
      "5": { "$type": "dimension", "$value": "20px" },
      "6": { "$type": "dimension", "$value": "24px" },
      "8": { "$type": "dimension", "$value": "32px" },
      "10": { "$type": "dimension", "$value": "40px" },
      "12": { "$type": "dimension", "$value": "48px" },
      "14": { "$type": "dimension", "$value": "56px" },
      "24": { "$type": "dimension", "$value": "96px" }
    },
    "radius": {
      "sm": { "$type": "dimension", "$value": "4px" },
      "md": { "$type": "dimension", "$value": "6px" },
      "lg": { "$type": "dimension", "$value": "8px" },
      "xl": { "$type": "dimension", "$value": "12px" },
      "2xl": { "$type": "dimension", "$value": "16px" },
      "full": { "$type": "dimension", "$value": "9999px" }
    },
    "size": {
      "toggle": { "$type": "dimension", "$value": "24px" },
      "pill": { "$type": "dimension", "$value": "28px" },
      "control-sm": { "$type": "dimension", "$value": "32px" },
      "control": { "$type": "dimension", "$value": "40px" },
      "control-lg": { "$type": "dimension", "$value": "48px" },
      "header": { "$type": "dimension", "$value": "64px" }
    },
    "font": {
      "sans": {
        "$type": "fontFamily",
        "$value": ["Archivo", "ui-sans-serif", "system-ui", "sans-serif"]
      },
      "mono": {
        "$type": "fontFamily",
        "$value": ["JetBrains Mono", "ui-monospace", "SFMono-Regular", "Menlo", "monospace"]
      }
    }
  }
}
```

## Which class uses which token

| Class | Uses |
| --- | --- |
| `.btn-primary` | `color-sea` fill, white label; hover `#0A78F2`, pressed `#0560C9` |
| `.btn-secondary` | `color-ice` at 6% fill, 10% border (light: `color-trench` fill, 15% border) |
| `.btn-ghost` | `color-ice` at 70% text (light 80%); 6% fill on hover |
| `.btn-danger` | `color-alert` text, 10% fill, 35% border |
| `.panel` | `color-trench`, `radius-2xl`, `color-ice` 7% border, `shadow-panel` |
| `.field` | `color-abyss` at 70%, `radius-lg`, `size-control`; focus `color-electric` border + 4px ring at 15% |
| `.pill-live` / `-warn` / `-alert` | that colour as text, 10% fill, 30% border |
| `.nav-link`, `.tab` | current item underline `color-electric` (dark) / `color-sea` (light) |
| `.toggle` | on: `color-aqua` fill, `color-abyss` label |
| `.menu`, toast | `color-hull`, `radius-xl`, `shadow-menu` / `shadow-toast` |
| `.dialog` | `color-trench`, `radius-2xl`, `shadow-dialog` |
| Focus (every control) | 2px solid `color-electric` outline, 2px offset |

## Colour mode

In any framework, keep the mode in your state or a small service that writes `data-color-mode` on `<html>` and saves the choice under `airov.colorMode.platform`. `js/color-mode.js` does all of it, with `data-own-mode` on `<html>`, and takes the choice along with every link. The login page always opens in dark (`data-own-mode="dark"`). Keep this in the `<head>` of `index.html` so the first paint is already in the right mode:

```html
<script>
  (function () {
    var m = null;
    try { m = localStorage.getItem('airov.colorMode.platform'); } catch (e) {}
    document.documentElement.dataset.colorMode = m === 'light' ? 'light' : 'dark';
  })();
</script>
```
