/**
 * Main HUD Container Component
 * Orchestrates the entire Jarvis interface layout and composition
 * 
 * AAI Integration: Central UI component for AAI command visualization
 * Following CLAUDE.md Section 2: Modular Architecture (500-line rule)
 */

import React, { Suspense, useEffect, useRef, useState } from 'react';
import { Canvas } from '@react-three/fiber';
import { OrbitControls, PerspectiveCamera, Stats } from '@react-three/drei';
import { JarvisTheme } from '../../config/theme.config';
import { performanceMonitor } from '../../core/performance/PerformanceMonitor';
import HUDOverlay from './HUDOverlay';
import ParticleField from '../effects/ParticleField';
import GridFloor from '../effects/GridFloor';
import LoadingScreen from '../ui/LoadingScreen';

// Phase 3-4 components temporarily disabled for compilation stability

// Type definitions
interface HUDContainerProps {
  className?: string;
  debugMode?: boolean;
  enableStats?: boolean;
  adaptiveQuality?: boolean;
}

interface HUDState {
  isLoading: boolean;
  performanceStatus: 'optimal' | 'acceptable' | 'degraded' | 'critical';
  qualityLevel: 'high' | 'medium' | 'low';
}

/**
 * Main HUD Container managing the 3D scene and overlay elements
 */
const HUDContainer: React.FC<HUDContainerProps> = ({
  className = '',
  debugMode = false,
  enableStats = false,
  adaptiveQuality = true,
}) => {
  const containerRef = useRef<HTMLDivElement>(null);
  const [hudState, setHudState] = useState<HUDState>({
    isLoading: true,
    performanceStatus: 'optimal',
    qualityLevel: 'high',
  });
  
  // Phase 3-4 system references temporarily disabled for compilation stability

  // Initialize performance monitoring
  useEffect(() => {
    performanceMonitor.setAdaptiveQuality(adaptiveQuality);

    // Listen for performance updates
    const handleMetricsUpdate = (_metrics: any) => {
      const status = performanceMonitor.getPerformanceStatus();
      setHudState(prev => ({
        ...prev,
        performanceStatus: status,
      }));
    };

    // Listen for quality changes
    const handleQualityChange = (settings: any) => {
      let level: 'high' | 'medium' | 'low' = 'high';
      
      if (!settings.postProcessing || settings.resolution < 0.8) {
        level = 'low';
      } else if (!settings.bloomEffect || settings.particleCount < 50000) {
        level = 'medium';
      }

      setHudState(prev => ({
        ...prev,
        qualityLevel: level,
      }));
    };

    performanceMonitor.on('metrics-update', handleMetricsUpdate);
    performanceMonitor.on('quality-changed', handleQualityChange);

    // Simulate loading completion
    const loadingTimer = setTimeout(() => {
      setHudState(prev => ({ ...prev, isLoading: false }));
    }, 2000);

    return () => {
      performanceMonitor.off('metrics-update', handleMetricsUpdate);
      performanceMonitor.off('quality-changed', handleQualityChange);
      clearTimeout(loadingTimer);
      
      // Interactive system cleanup disabled for compilation stability
    };
  }, [adaptiveQuality]);
  
  // Phase 3-4 handlers temporarily disabled for compilation stability

  // Debug logging
  useEffect(() => {
    if (debugMode) {
      console.log('[HUDContainer] State:', hudState);
      console.log('[HUDContainer] Performance:', performanceMonitor.getMetrics());
    }
  }, [hudState, debugMode]);

  return (
    <div 
      ref={containerRef}
      className={`hud-container ${className}`}
      style={{
        position: 'relative',
        width: '100%',
        height: '100vh',
        backgroundColor: JarvisTheme.colors.background.primary,
        overflow: 'hidden',
      }}
    >
      {/* Loading Screen */}
      {hudState.isLoading && <LoadingScreen />}

      {/* Three.js Canvas */}
      <Canvas
        dpr={[1, 2]}
        style={{
          position: 'absolute',
          top: 0,
          left: 0,
          width: '100%',
          height: '100%',
        }}
        gl={{
          antialias: hudState.qualityLevel !== 'low',
          alpha: true,
          powerPreference: 'high-performance',
        }}
        shadows={hudState.qualityLevel === 'high'}
      >
        {/* Performance Stats */}
        {enableStats && <Stats />}

        {/* Camera Setup */}
        <PerspectiveCamera 
          makeDefault 
          position={[0, 5, 10]} 
          fov={75}
          near={0.1}
          far={1000}
        />

        {/* Controls */}
        <OrbitControls 
          enablePan={true}
          enableZoom={true}
          enableRotate={true}
          maxPolarAngle={Math.PI / 2}
          minDistance={5}
          maxDistance={50}
        />

        {/* Lighting */}
        <ambientLight intensity={0.3} color={JarvisTheme.colors.primary.main} />
        <pointLight 
          position={[10, 10, 10]} 
          intensity={1} 
          color={JarvisTheme.colors.primary.light}
          castShadow={hudState.qualityLevel === 'high'}
        />
        <pointLight 
          position={[-10, 5, -10]} 
          intensity={0.5} 
          color={JarvisTheme.colors.secondary.main}
        />

        {/* 3D Scene Elements */}
        <Suspense fallback={null}>
          {/* Particle Field Effect */}
          <ParticleField 
            count={
              hudState.qualityLevel === 'high' ? 10000 : 
              hudState.qualityLevel === 'medium' ? 5000 : 2000
            }
            spread={50}
            speed={0.1}
            color={JarvisTheme.colors.primary.main}
          />

          {/* Grid Floor */}
          <GridFloor 
            size={100} 
            divisions={50}
            color1={JarvisTheme.colors.primary.dark}
            color2={JarvisTheme.colors.background.secondary}
            opacity={0.3}
          />
        </Suspense>

        {/* Fog for depth */}
        <fog 
          attach="fog" 
          args={[JarvisTheme.colors.background.primary, 10, 100]} 
        />
      </Canvas>

      {/* 2D HUD Overlay */}
      <HUDOverlay 
        performanceStatus={hudState.performanceStatus}
        qualityLevel={hudState.qualityLevel}
        // debugMode temporarily disabled for compilation
      />
      
      {/* Phase 3-4 interactive panels temporarily disabled for compilation stability */}

      {/* Performance Warning Indicator */}
      {hudState.performanceStatus === 'critical' && (
        <div
          style={{
            position: 'absolute',
            top: '20px',
            right: '20px',
            padding: '10px 20px',
            backgroundColor: JarvisTheme.colors.error.main,
            color: JarvisTheme.colors.text.primary,
            borderRadius: JarvisTheme.borders.radius.md,
            fontFamily: JarvisTheme.typography.fontFamily.primary,
            fontSize: JarvisTheme.typography.fontSize.sm,
            boxShadow: JarvisTheme.shadows.glow.md,
            zIndex: JarvisTheme.zIndex.notification,
            animation: 'pulse 1s infinite',
          }}
        >
          ⚠️ Performance Critical - Quality Reduced
        </div>
      )}

      {/* Debug Panel */}
      {debugMode && (
        <div
          style={{
            position: 'absolute',
            bottom: '20px',
            left: '20px',
            padding: '15px',
            backgroundColor: 'rgba(0, 0, 0, 0.8)',
            color: JarvisTheme.colors.text.primary,
            borderRadius: JarvisTheme.borders.radius.md,
            fontFamily: JarvisTheme.typography.fontFamily.primary,
            fontSize: JarvisTheme.typography.fontSize.xs,
            maxWidth: '300px',
            zIndex: JarvisTheme.zIndex.debug,
            border: `1px solid ${JarvisTheme.colors.primary.main}`,
          }}
        >
          <h4 style={{ margin: '0 0 10px 0', color: JarvisTheme.colors.primary.main }}>
            Debug Info
          </h4>
          <div>Performance: {hudState.performanceStatus}</div>
          <div>Quality: {hudState.qualityLevel}</div>
          <div>FPS: {performanceMonitor.getMetrics().fps}</div>
          <div>Frame Time: {performanceMonitor.getMetrics().frameTime.toFixed(2)}ms</div>
          <div>Particles: {performanceMonitor.getQualitySettings().particleCount}</div>
        </div>
      )}

      {/* Global Styles */}
      <style>{`
        @keyframes pulse {
          0%, 100% { opacity: 1; }
          50% { opacity: 0.7; }
        }

        .hud-container {
          font-family: ${JarvisTheme.typography.fontFamily.primary};
          user-select: none;
        }

        .hud-container * {
          box-sizing: border-box;
        }
      `}</style>
    </div>
  );
};

export default HUDContainer;