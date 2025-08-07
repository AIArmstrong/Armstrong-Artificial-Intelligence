/**
 * Metrics Panel Component
 * Displays performance metrics and transcendence progress
 * 
 * AAI Integration: Transcendence goal tracking
 * Following B-MAD Standards: Performance visualization
 */

import React from 'react';
import { JarvisTheme } from '../../config/theme.config';

interface MetricsPanelProps {
  transcendenceProgress: number;
  performanceStatus: string;
  qualityLevel: string;
}

const MetricsPanel: React.FC<MetricsPanelProps> = ({
  transcendenceProgress,
  performanceStatus,
  qualityLevel,
}) => {
  return (
    <div
      style={{
        background: JarvisTheme.colors.background.glass,
        border: `1px solid ${JarvisTheme.colors.primary.main}`,
        borderRadius: JarvisTheme.borders.radius.lg,
        padding: '20px',
        backdropFilter: 'blur(10px)',
      }}
    >
      <h3 style={{
        margin: '0 0 15px 0',
        color: JarvisTheme.colors.primary.main,
        fontFamily: JarvisTheme.typography.fontFamily.display,
        fontSize: JarvisTheme.typography.fontSize.lg,
        letterSpacing: '2px',
      }}>
        SYSTEM METRICS
      </h3>
      
      {/* Transcendence Progress */}
      <div style={{ marginBottom: '20px' }}>
        <div style={{
          display: 'flex',
          justifyContent: 'space-between',
          marginBottom: '5px',
        }}>
          <span style={{
            color: JarvisTheme.colors.text.secondary,
            fontSize: JarvisTheme.typography.fontSize.xs,
          }}>
            TRANSCENDENCE
          </span>
          <span style={{
            color: JarvisTheme.colors.primary.main,
            fontSize: JarvisTheme.typography.fontSize.sm,
          }}>
            {transcendenceProgress.toFixed(1)}%
          </span>
        </div>
        <div style={{
          width: '100%',
          height: '4px',
          background: JarvisTheme.colors.background.secondary,
          borderRadius: JarvisTheme.borders.radius.full,
          overflow: 'hidden',
        }}>
          <div style={{
            width: `${transcendenceProgress}%`,
            height: '100%',
            background: `linear-gradient(90deg, ${JarvisTheme.colors.primary.main}, ${JarvisTheme.colors.primary.light})`,
            boxShadow: JarvisTheme.shadows.glow.sm,
            transition: 'width 0.5s ease',
          }} />
        </div>
      </div>
      
      {/* Performance Status */}
      <div style={{
        display: 'flex',
        justifyContent: 'space-between',
        padding: '8px 0',
        borderTop: `1px solid ${JarvisTheme.colors.background.overlay}`,
      }}>
        <span style={{
          color: JarvisTheme.colors.text.secondary,
          fontSize: JarvisTheme.typography.fontSize.sm,
        }}>
          Performance
        </span>
        <span style={{
          color: performanceStatus === 'optimal' ? JarvisTheme.colors.success.main : JarvisTheme.colors.warning.main,
          fontSize: JarvisTheme.typography.fontSize.sm,
          textTransform: 'uppercase',
        }}>
          {performanceStatus}
        </span>
      </div>
      
      {/* Quality Level */}
      <div style={{
        display: 'flex',
        justifyContent: 'space-between',
        padding: '8px 0',
      }}>
        <span style={{
          color: JarvisTheme.colors.text.secondary,
          fontSize: JarvisTheme.typography.fontSize.sm,
        }}>
          Quality
        </span>
        <span style={{
          color: JarvisTheme.colors.text.primary,
          fontSize: JarvisTheme.typography.fontSize.sm,
          textTransform: 'uppercase',
        }}>
          {qualityLevel}
        </span>
      </div>
    </div>
  );
};

export default MetricsPanel;