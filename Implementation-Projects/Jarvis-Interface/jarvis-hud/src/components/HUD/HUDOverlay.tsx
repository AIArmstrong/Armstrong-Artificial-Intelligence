/**
 * HUD Overlay Component
 * Provides 2D interface elements overlaid on the 3D scene
 * 
 * AAI Integration: Displays AAI system status and command interfaces
 * Following B-MAD Standards: Modular component under 500 lines
 */

import React, { useEffect, useState } from 'react';
import { JarvisTheme } from '../../config/theme.config';
import StatusPanel from '../panels/StatusPanel';
import CommandPanel from '../panels/CommandPanel';
import MetricsPanel from '../panels/MetricsPanel';
import NotificationPanel from '../panels/NotificationPanel';

interface HUDOverlayProps {
  performanceStatus: 'optimal' | 'acceptable' | 'degraded' | 'critical';
  qualityLevel: 'high' | 'medium' | 'low';
  debugMode?: boolean;
}

interface SystemStatus {
  olympusAgents: {
    apollo: 'active' | 'idle' | 'processing';
    athena: 'active' | 'idle' | 'processing';
    dionysus: 'active' | 'idle' | 'processing';
    hephaestus: 'active' | 'idle' | 'processing';
  };
  aaiSystem: 'online' | 'offline' | 'syncing';
  romanFramework: 'ready' | 'executing' | 'validating';
  transcendenceProgress: number; // 0-100
}

const HUDOverlay: React.FC<HUDOverlayProps> = ({
  performanceStatus,
  qualityLevel,
  // debugMode = false, // Available for debugging but not used in current render
}) => {
  const [currentTime, setCurrentTime] = useState(new Date());
  const [systemStatus, setSystemStatus] = useState<SystemStatus>({
    olympusAgents: {
      apollo: 'idle',
      athena: 'active',
      dionysus: 'idle',
      hephaestus: 'processing',
    },
    aaiSystem: 'online',
    romanFramework: 'ready',
    transcendenceProgress: 67,
  });

  // Update time every second
  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentTime(new Date());
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  // Simulate system status changes
  useEffect(() => {
    const statusTimer = setInterval(() => {
      setSystemStatus(prev => ({
        ...prev,
        transcendenceProgress: Math.min(100, prev.transcendenceProgress + Math.random() * 2),
        olympusAgents: {
          ...prev.olympusAgents,
          apollo: Math.random() > 0.7 ? 'processing' : Math.random() > 0.3 ? 'active' : 'idle',
          athena: Math.random() > 0.8 ? 'processing' : 'active',
          dionysus: Math.random() > 0.6 ? 'active' : 'idle',
          hephaestus: Math.random() > 0.5 ? 'processing' : Math.random() > 0.3 ? 'active' : 'idle',
        },
      }));
    }, 3000);

    return () => clearInterval(statusTimer);
  }, []);

  return (
    <div
      className="hud-overlay"
      style={{
        position: 'absolute',
        top: 0,
        left: 0,
        width: '100%',
        height: '100%',
        pointerEvents: 'none',
        zIndex: JarvisTheme.zIndex.sticky,
      }}
    >
      {/* Top Bar */}
      <div
        style={{
          position: 'absolute',
          top: 0,
          left: 0,
          right: 0,
          height: '60px',
          background: `linear-gradient(180deg, ${JarvisTheme.colors.background.overlay} 0%, transparent 100%)`,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'space-between',
          padding: '0 30px',
        }}
      >
        {/* AAI Logo/Title */}
        <div style={{ display: 'flex', alignItems: 'center', gap: '15px' }}>
          <div
            style={{
              width: '40px',
              height: '40px',
              border: `2px solid ${JarvisTheme.colors.primary.main}`,
              borderRadius: '50%',
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              background: JarvisTheme.colors.background.glass,
              boxShadow: JarvisTheme.shadows.glow.sm,
            }}
          >
            <span style={{ 
              color: JarvisTheme.colors.primary.main,
              fontFamily: JarvisTheme.typography.fontFamily.display,
              fontSize: JarvisTheme.typography.fontSize.lg,
              fontWeight: JarvisTheme.typography.fontWeight.bold,
            }}>
              AAI
            </span>
          </div>
          <div>
            <h1 style={{
              margin: 0,
              color: JarvisTheme.colors.text.primary,
              fontFamily: JarvisTheme.typography.fontFamily.display,
              fontSize: JarvisTheme.typography.fontSize.xl,
              fontWeight: JarvisTheme.typography.fontWeight.semibold,
              letterSpacing: '2px',
            }}>
              JARVIS INTERFACE
            </h1>
            <p style={{
              margin: 0,
              color: JarvisTheme.colors.text.secondary,
              fontFamily: JarvisTheme.typography.fontFamily.secondary,
              fontSize: JarvisTheme.typography.fontSize.xs,
              letterSpacing: '1px',
            }}>
              UNIFIED INTELLIGENCE FRAMEWORK
            </p>
          </div>
        </div>

        {/* System Status Indicators */}
        <div style={{ display: 'flex', gap: '20px', alignItems: 'center' }}>
          <StatusIndicator 
            label="AAI SYSTEM" 
            status={systemStatus.aaiSystem === 'online' ? 'active' : 'warning'} 
          />
          <StatusIndicator 
            label="ROMAN FRAMEWORK" 
            status={systemStatus.romanFramework === 'executing' ? 'processing' : 'active'} 
          />
          <StatusIndicator 
            label="PERFORMANCE" 
            status={
              performanceStatus === 'optimal' ? 'active' :
              performanceStatus === 'acceptable' ? 'active' :
              performanceStatus === 'degraded' ? 'warning' : 'error'
            } 
          />
        </div>

        {/* Time Display */}
        <div style={{
          textAlign: 'right',
          color: JarvisTheme.colors.text.primary,
          fontFamily: JarvisTheme.typography.fontFamily.secondary,
        }}>
          <div style={{ fontSize: JarvisTheme.typography.fontSize.lg }}>
            {currentTime.toLocaleTimeString('en-US', { 
              hour12: false, 
              hour: '2-digit', 
              minute: '2-digit', 
              second: '2-digit' 
            })}
          </div>
          <div style={{ 
            fontSize: JarvisTheme.typography.fontSize.xs,
            color: JarvisTheme.colors.text.secondary,
          }}>
            {currentTime.toLocaleDateString('en-US', { 
              weekday: 'short', 
              month: 'short', 
              day: 'numeric', 
              year: 'numeric' 
            })}
          </div>
        </div>
      </div>

      {/* Left Panel - Status */}
      <div
        style={{
          position: 'absolute',
          left: '30px',
          top: '100px',
          width: '350px',
          pointerEvents: 'auto',
        }}
      >
        <StatusPanel systemStatus={systemStatus} />
      </div>

      {/* Right Panel - Metrics */}
      <div
        style={{
          position: 'absolute',
          right: '30px',
          top: '100px',
          width: '350px',
          pointerEvents: 'auto',
        }}
      >
        <MetricsPanel 
          transcendenceProgress={systemStatus.transcendenceProgress}
          performanceStatus={performanceStatus}
          qualityLevel={qualityLevel}
        />
      </div>

      {/* Bottom Panel - Commands */}
      <div
        style={{
          position: 'absolute',
          bottom: '30px',
          left: '50%',
          transform: 'translateX(-50%)',
          width: '600px',
          pointerEvents: 'auto',
        }}
      >
        <CommandPanel />
      </div>

      {/* Notification Area */}
      <div
        style={{
          position: 'absolute',
          top: '100px',
          right: '400px',
          width: '300px',
          pointerEvents: 'auto',
        }}
      >
        <NotificationPanel />
      </div>

      {/* Corner Decorations */}
      <CornerDecoration position="top-left" />
      <CornerDecoration position="top-right" />
      <CornerDecoration position="bottom-left" />
      <CornerDecoration position="bottom-right" />
    </div>
  );
};

// Status Indicator Component
const StatusIndicator: React.FC<{
  label: string;
  status: 'active' | 'processing' | 'warning' | 'error';
}> = ({ label, status }) => {
  const getStatusColor = () => {
    switch (status) {
      case 'active': return JarvisTheme.colors.success.main;
      case 'processing': return JarvisTheme.colors.primary.main;
      case 'warning': return JarvisTheme.colors.warning.main;
      case 'error': return JarvisTheme.colors.error.main;
      default: return JarvisTheme.colors.text.secondary;
    }
  };

  return (
    <div style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
      <div
        style={{
          width: '8px',
          height: '8px',
          borderRadius: '50%',
          backgroundColor: getStatusColor(),
          boxShadow: `0 0 10px ${getStatusColor()}`,
          animation: status === 'processing' ? 'pulse 1.5s infinite' : undefined,
        }}
      />
      <span style={{
        color: JarvisTheme.colors.text.secondary,
        fontFamily: JarvisTheme.typography.fontFamily.primary,
        fontSize: JarvisTheme.typography.fontSize.xs,
        letterSpacing: '1px',
        textTransform: 'uppercase',
      }}>
        {label}
      </span>
    </div>
  );
};

// Corner Decoration Component
const CornerDecoration: React.FC<{
  position: 'top-left' | 'top-right' | 'bottom-left' | 'bottom-right';
}> = ({ position }) => {
  const size = 50;
  const offset = 20;
  
  const getPositionStyles = () => {
    switch (position) {
      case 'top-left':
        return { top: offset, left: offset };
      case 'top-right':
        return { top: offset, right: offset };
      case 'bottom-left':
        return { bottom: offset, left: offset };
      case 'bottom-right':
        return { bottom: offset, right: offset };
    }
  };

  const getRotation = () => {
    switch (position) {
      case 'top-left': return '0deg';
      case 'top-right': return '90deg';
      case 'bottom-left': return '270deg';
      case 'bottom-right': return '180deg';
    }
  };

  return (
    <div
      style={{
        position: 'absolute',
        ...getPositionStyles(),
        width: `${size}px`,
        height: `${size}px`,
        transform: `rotate(${getRotation()})`,
        opacity: 0.3,
      }}
    >
      <svg
        width={size}
        height={size}
        viewBox={`0 0 ${size} ${size}`}
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
      >
        <path
          d={`M 0 0 L ${size} 0 L ${size} 5 L 5 5 L 5 ${size} L 0 ${size} Z`}
          fill={JarvisTheme.colors.primary.main}
        />
      </svg>
    </div>
  );
};

export default HUDOverlay;