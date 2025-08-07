/**
 * Jarvis HUD Theme Configuration
 * Defines the visual identity and aesthetic parameters for the interface
 * 
 * AAI Integration: Theme aligns with AAI's Jarvis-inspired intelligence framework
 * Following CLAUDE.md Section 8: Design & Aesthetic Integration
 */

export const JarvisTheme = {
  // Core color palette inspired by Iron Man's Jarvis
  colors: {
    primary: {
      main: '#00D9FF',      // Cyan blue - main HUD color
      light: '#5CE1FF',     // Lighter variant for highlights
      dark: '#0099CC',      // Darker variant for depth
      glow: 'rgba(0, 217, 255, 0.4)', // Glow effect
    },
    secondary: {
      main: '#FF6B35',      // Orange accent
      light: '#FF8C5C',
      dark: '#CC5329',
      glow: 'rgba(255, 107, 53, 0.4)',
    },
    warning: {
      main: '#FFD700',      // Gold warning
      light: '#FFE74C',
      dark: '#CC9900',
      glow: 'rgba(255, 215, 0, 0.4)',
    },
    error: {
      main: '#FF0040',      // Red alert
      light: '#FF4073',
      dark: '#CC0033',
      glow: 'rgba(255, 0, 64, 0.4)',
    },
    success: {
      main: '#00FF88',      // Green success
      light: '#33FFA3',
      dark: '#00CC6B',
      glow: 'rgba(0, 255, 136, 0.4)',
    },
    background: {
      primary: '#000000',   // Pure black background
      secondary: '#0A0A0A', // Near black
      overlay: 'rgba(0, 0, 0, 0.85)', // Semi-transparent overlay
      glass: 'rgba(0, 217, 255, 0.05)', // Glass effect
    },
    text: {
      primary: '#FFFFFF',
      secondary: '#B0B0B0',
      accent: '#00D9FF',
      disabled: '#666666',
    },
  },

  // Typography configuration
  typography: {
    fontFamily: {
      primary: '"Rajdhani", "Roboto Mono", monospace',
      secondary: '"Orbitron", "Share Tech Mono", monospace',
      display: '"Exo 2", "Bebas Neue", sans-serif',
    },
    fontSize: {
      xs: '0.75rem',    // 12px
      sm: '0.875rem',   // 14px
      base: '1rem',     // 16px
      md: '1.125rem',   // 18px
      lg: '1.25rem',    // 20px
      xl: '1.5rem',     // 24px
      '2xl': '2rem',    // 32px
      '3xl': '2.5rem',  // 40px
      '4xl': '3rem',    // 48px
    },
    fontWeight: {
      light: 300,
      regular: 400,
      medium: 500,
      semibold: 600,
      bold: 700,
    },
    lineHeight: {
      tight: 1.1,
      normal: 1.5,
      relaxed: 1.75,
    },
  },

  // Animation configuration
  animation: {
    duration: {
      instant: '0ms',
      fast: '200ms',
      normal: '400ms',
      slow: '600ms',
      slower: '1000ms',
    },
    easing: {
      linear: 'linear',
      easeIn: 'cubic-bezier(0.4, 0, 1, 1)',
      easeOut: 'cubic-bezier(0, 0, 0.2, 1)',
      easeInOut: 'cubic-bezier(0.4, 0, 0.2, 1)',
      bounce: 'cubic-bezier(0.68, -0.55, 0.265, 1.55)',
      glitch: 'steps(5, end)',
    },
    keyframes: {
      pulse: `
        @keyframes pulse {
          0%, 100% { opacity: 1; }
          50% { opacity: 0.5; }
        }
      `,
      glow: `
        @keyframes glow {
          0%, 100% { 
            box-shadow: 0 0 20px rgba(0, 217, 255, 0.8),
                        0 0 40px rgba(0, 217, 255, 0.6),
                        0 0 60px rgba(0, 217, 255, 0.4);
          }
          50% { 
            box-shadow: 0 0 30px rgba(0, 217, 255, 1),
                        0 0 60px rgba(0, 217, 255, 0.8),
                        0 0 90px rgba(0, 217, 255, 0.6);
          }
        }
      `,
      flicker: `
        @keyframes flicker {
          0%, 100% { opacity: 1; }
          10% { opacity: 0.9; }
          20% { opacity: 1; }
          30% { opacity: 0.3; }
          40% { opacity: 1; }
          50% { opacity: 0.8; }
          60% { opacity: 1; }
          70% { opacity: 0.4; }
          80% { opacity: 1; }
          90% { opacity: 0.9; }
        }
      `,
    },
  },

  // Spacing system
  spacing: {
    xs: '0.25rem',   // 4px
    sm: '0.5rem',    // 8px
    md: '1rem',      // 16px
    lg: '1.5rem',    // 24px
    xl: '2rem',      // 32px
    '2xl': '3rem',   // 48px
    '3xl': '4rem',   // 64px
    '4xl': '6rem',   // 96px
  },

  // Border configuration
  borders: {
    width: {
      thin: '1px',
      medium: '2px',
      thick: '3px',
    },
    radius: {
      none: '0',
      sm: '2px',
      md: '4px',
      lg: '8px',
      xl: '12px',
      full: '9999px',
    },
    style: {
      solid: 'solid',
      dashed: 'dashed',
      dotted: 'dotted',
    },
  },

  // Shadow configuration
  shadows: {
    sm: '0 1px 3px rgba(0, 0, 0, 0.12)',
    md: '0 4px 6px rgba(0, 0, 0, 0.16)',
    lg: '0 10px 20px rgba(0, 0, 0, 0.2)',
    xl: '0 15px 35px rgba(0, 0, 0, 0.25)',
    glow: {
      sm: '0 0 10px rgba(0, 217, 255, 0.5)',
      md: '0 0 20px rgba(0, 217, 255, 0.6)',
      lg: '0 0 30px rgba(0, 217, 255, 0.7)',
      xl: '0 0 40px rgba(0, 217, 255, 0.8)',
    },
    inner: 'inset 0 2px 4px rgba(0, 0, 0, 0.2)',
  },

  // Breakpoints for responsive design
  breakpoints: {
    xs: '320px',
    sm: '640px',
    md: '768px',
    lg: '1024px',
    xl: '1280px',
    '2xl': '1536px',
    '3xl': '1920px',
    '4xl': '2560px',
  },

  // Z-index layers
  zIndex: {
    base: 0,
    dropdown: 1000,
    sticky: 1020,
    modal: 1030,
    popover: 1040,
    tooltip: 1050,
    notification: 1060,
    debug: 9999,
  },

  // Special effects
  effects: {
    glitch: {
      animation: 'glitch 0.3s infinite',
      filter: 'hue-rotate(90deg) saturate(1.5)',
    },
    hologram: {
      opacity: 0.9,
      background: 'linear-gradient(135deg, rgba(0, 217, 255, 0.1) 0%, rgba(0, 217, 255, 0.05) 100%)',
      backdropFilter: 'blur(10px)',
    },
    scanline: {
      background: `repeating-linear-gradient(
        0deg,
        rgba(0, 0, 0, 0.15),
        rgba(0, 0, 0, 0.15) 1px,
        transparent 1px,
        transparent 2px
      )`,
    },
    noise: {
      opacity: 0.02,
      background: 'url(data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==)',
    },
  },
};

// Type exports for TypeScript support
export type ThemeType = typeof JarvisTheme;
export type ColorScheme = keyof typeof JarvisTheme.colors;
export type AnimationDuration = keyof typeof JarvisTheme.animation.duration;
export type Breakpoint = keyof typeof JarvisTheme.breakpoints;

// Utility function to get CSS variables from theme
export const getCSSVariables = () => {
  const cssVars: Record<string, string> = {};
  
  // Convert theme to CSS variables
  Object.entries(JarvisTheme.colors).forEach(([category, colors]) => {
    Object.entries(colors).forEach(([key, value]) => {
      cssVars[`--jarvis-${category}-${key}`] = value as string;
    });
  });

  return cssVars;
};

// Export default for convenience
export default JarvisTheme;