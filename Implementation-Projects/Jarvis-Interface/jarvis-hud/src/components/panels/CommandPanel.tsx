/**
 * Command Panel Component
 * Interface for Roman Command Framework execution
 * 
 * AAI Integration: Direct command execution interface
 * Following B-MAD Standards: Command input and execution
 */

import React, { useState } from 'react';
import { JarvisTheme } from '../../config/theme.config';

const CommandPanel: React.FC = () => {
  const [command, setCommand] = useState('');
  const [isActive, setIsActive] = useState(false);

  const handleExecute = () => {
    if (command.trim()) {
      console.log('[CommandPanel] Executing:', command);
      // TODO: Integrate with Roman Command Framework
      setCommand('');
    }
  };

  return (
    <div
      style={{
        background: JarvisTheme.colors.background.glass,
        border: `1px solid ${isActive ? JarvisTheme.colors.primary.main : JarvisTheme.colors.primary.dark}`,
        borderRadius: JarvisTheme.borders.radius.lg,
        padding: '15px',
        backdropFilter: 'blur(10px)',
        boxShadow: isActive ? JarvisTheme.shadows.glow.md : 'none',
        transition: 'all 0.3s ease',
      }}
    >
      <div style={{ display: 'flex', gap: '10px' }}>
        <input
          type="text"
          value={command}
          onChange={(e) => setCommand(e.target.value)}
          onFocus={() => setIsActive(true)}
          onBlur={() => setIsActive(false)}
          onKeyPress={(e) => e.key === 'Enter' && handleExecute()}
          placeholder="Enter command..."
          style={{
            flex: 1,
            background: 'transparent',
            border: 'none',
            outline: 'none',
            color: JarvisTheme.colors.text.primary,
            fontFamily: JarvisTheme.typography.fontFamily.primary,
            fontSize: JarvisTheme.typography.fontSize.md,
            padding: '10px',
          }}
        />
        <button
          onClick={handleExecute}
          style={{
            background: JarvisTheme.colors.primary.main,
            border: 'none',
            borderRadius: JarvisTheme.borders.radius.md,
            padding: '10px 20px',
            color: JarvisTheme.colors.background.primary,
            fontFamily: JarvisTheme.typography.fontFamily.secondary,
            fontSize: JarvisTheme.typography.fontSize.sm,
            fontWeight: JarvisTheme.typography.fontWeight.semibold,
            cursor: 'pointer',
            textTransform: 'uppercase',
            letterSpacing: '1px',
            transition: 'all 0.3s ease',
          }}
          onMouseEnter={(e) => {
            e.currentTarget.style.background = JarvisTheme.colors.primary.light;
            e.currentTarget.style.boxShadow = JarvisTheme.shadows.glow.sm;
          }}
          onMouseLeave={(e) => {
            e.currentTarget.style.background = JarvisTheme.colors.primary.main;
            e.currentTarget.style.boxShadow = 'none';
          }}
        >
          Execute
        </button>
      </div>
    </div>
  );
};

export default CommandPanel;