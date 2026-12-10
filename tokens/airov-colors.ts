// AIROV colours for canvas, D3 and WebGL code, which can't read CSS variables.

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
