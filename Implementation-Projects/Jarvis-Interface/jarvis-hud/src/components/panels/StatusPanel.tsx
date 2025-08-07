/**
 * Status Panel Component
 * Displays Olympus Agents and AAI system status
 * 
 * AAI Integration: Real-time agent status monitoring
 * Following B-MAD Standards: Modular panel component
 */

import React from 'react';
import { JarvisTheme } from '../../config/theme.config';

interface StatusPanelProps {
  systemStatus: {
    olympusAgents: {
      apollo: 'active' | 'idle' | 'processing';
      athena: 'active' | 'idle' | 'processing';
      dionysus: 'active' | 'idle' | 'processing';
      hephaestus: 'active' | 'idle' | 'processing';
    };
    aaiSystem: 'online' | 'offline' | 'syncing';
    romanFramework: 'ready' | 'executing' | 'validating';
    transcendenceProgress: number;
  };
}

const StatusPanel: React.FC<StatusPanelProps> = ({ systemStatus }) => {
  const getAgentStatusColor = (status: string) => {
    switch (status) {
      case 'active': return JarvisTheme.colors.success.main;
      case 'processing': return JarvisTheme.colors.primary.main;
      case 'idle': return JarvisTheme.colors.text.secondary;
      default: return JarvisTheme.colors.text.disabled;
    }
  };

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
        OLYMPUS AGENTS
      </h3>
      
      {Object.entries(systemStatus.olympusAgents).map(([agent, status]) => (
        <div
          key={agent}
          style={{
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            padding: '8px 0',
            borderBottom: `1px solid ${JarvisTheme.colors.background.overlay}`,
          }}
        >
          <span style={{
            color: JarvisTheme.colors.text.primary,
            fontFamily: JarvisTheme.typography.fontFamily.primary,
            fontSize: JarvisTheme.typography.fontSize.sm,
            textTransform: 'capitalize',
          }}>
            {agent}
          </span>
          <span style={{
            color: getAgentStatusColor(status),
            fontFamily: JarvisTheme.typography.fontFamily.secondary,
            fontSize: JarvisTheme.typography.fontSize.xs,
            textTransform: 'uppercase',
          }}>
            {status}
          </span>
        </div>
      ))}
    </div>
  );
};

export default StatusPanel;