/**
 * Loading Screen Component
 * Displays during initial system initialization
 * 
 * Features animated AAI logo and system boot sequence
 * Following B-MAD Standards: Clean, focused component
 */

import React, { useState, useEffect } from 'react';
import { JarvisTheme } from '../../config/theme.config';

const LoadingScreen: React.FC = () => {
  const [progress, setProgress] = useState(0);
  const [statusText, setStatusText] = useState('INITIALIZING SYSTEM...');

  useEffect(() => {
    // Simulate loading progress
    const interval = setInterval(() => {
      setProgress(prev => {
        if (prev >= 100) {
          clearInterval(interval);
          return 100;
        }
        return prev + 2;
      });
    }, 20);

    return () => clearInterval(interval);
  }, []);

  useEffect(() => {
    // Update status text based on progress
    if (progress < 20) {
      setStatusText('INITIALIZING SYSTEM...');
    } else if (progress < 40) {
      setStatusText('LOADING NEURAL NETWORKS...');
    } else if (progress < 60) {
      setStatusText('ESTABLISHING AAI CONNECTION...');
    } else if (progress < 80) {
      setStatusText('CALIBRATING INTERFACE...');
    } else if (progress < 100) {
      setStatusText('FINALIZING BOOT SEQUENCE...');
    } else {
      setStatusText('SYSTEM READY');
    }
  }, [progress]);

  return (
    <div
      style={{
        position: 'fixed',
        top: 0,
        left: 0,
        width: '100%',
        height: '100%',
        backgroundColor: JarvisTheme.colors.background.primary,
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'center',
        justifyContent: 'center',
        zIndex: 10000,
        fontFamily: JarvisTheme.typography.fontFamily.secondary,
      }}
    >
      {/* AAI Logo */}
      <div
        style={{
          width: '120px',
          height: '120px',
          border: `3px solid ${JarvisTheme.colors.primary.main}`,
          borderRadius: '50%',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          marginBottom: '40px',
          position: 'relative',
          animation: 'rotate 2s linear infinite',
          boxShadow: JarvisTheme.shadows.glow.lg,
        }}
      >
        <div
          style={{
            width: '100px',
            height: '100px',
            border: `2px solid ${JarvisTheme.colors.primary.light}`,
            borderRadius: '50%',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            animation: 'rotate-reverse 3s linear infinite',
          }}
        >
          <span
            style={{
              fontSize: JarvisTheme.typography.fontSize['3xl'],
              fontWeight: JarvisTheme.typography.fontWeight.bold,
              color: JarvisTheme.colors.primary.main,
              fontFamily: JarvisTheme.typography.fontFamily.display,
              animation: 'pulse 1.5s ease-in-out infinite',
            }}
          >
            AAI
          </span>
        </div>
      </div>

      {/* Loading Text */}
      <h2
        style={{
          color: JarvisTheme.colors.text.primary,
          fontSize: JarvisTheme.typography.fontSize['2xl'],
          fontWeight: JarvisTheme.typography.fontWeight.light,
          marginBottom: '10px',
          letterSpacing: '4px',
        }}
      >
        JARVIS INTERFACE
      </h2>

      {/* Status Text */}
      <p
        style={{
          color: JarvisTheme.colors.text.secondary,
          fontSize: JarvisTheme.typography.fontSize.sm,
          marginBottom: '30px',
          letterSpacing: '2px',
          height: '20px',
        }}
      >
        {statusText}
      </p>

      {/* Progress Bar Container */}
      <div
        style={{
          width: '400px',
          height: '4px',
          backgroundColor: JarvisTheme.colors.background.secondary,
          borderRadius: JarvisTheme.borders.radius.full,
          overflow: 'hidden',
          position: 'relative',
        }}
      >
        {/* Progress Bar Fill */}
        <div
          style={{
            width: `${progress}%`,
            height: '100%',
            backgroundColor: JarvisTheme.colors.primary.main,
            transition: 'width 0.2s ease-out',
            boxShadow: `0 0 10px ${JarvisTheme.colors.primary.glow}`,
          }}
        />
        
        {/* Animated Glow */}
        <div
          style={{
            position: 'absolute',
            top: 0,
            left: 0,
            width: '100%',
            height: '100%',
            background: `linear-gradient(90deg, transparent, ${JarvisTheme.colors.primary.glow}, transparent)`,
            animation: 'slide 2s linear infinite',
          }}
        />
      </div>

      {/* Progress Percentage */}
      <div
        style={{
          marginTop: '20px',
          color: JarvisTheme.colors.primary.main,
          fontSize: JarvisTheme.typography.fontSize.xl,
          fontWeight: JarvisTheme.typography.fontWeight.medium,
          fontFamily: JarvisTheme.typography.fontFamily.primary,
        }}
      >
        {progress}%
      </div>

      {/* Boot Sequence Info */}
      <div
        style={{
          position: 'absolute',
          bottom: '40px',
          color: JarvisTheme.colors.text.secondary,
          fontSize: JarvisTheme.typography.fontSize.xs,
          fontFamily: JarvisTheme.typography.fontFamily.primary,
          opacity: 0.5,
          textAlign: 'center',
        }}
      >
        <div>UNIFIED INTELLIGENCE FRAMEWORK v3.0</div>
        <div>© 2025 Armstrong Artificial Intelligence</div>
      </div>

      {/* Animation Styles */}
      <style>{`
        @keyframes rotate {
          from { transform: rotate(0deg); }
          to { transform: rotate(360deg); }
        }
        
        @keyframes rotate-reverse {
          from { transform: rotate(360deg); }
          to { transform: rotate(0deg); }
        }
        
        @keyframes pulse {
          0%, 100% { opacity: 1; transform: scale(1); }
          50% { opacity: 0.8; transform: scale(0.95); }
        }
        
        @keyframes slide {
          from { transform: translateX(-100%); }
          to { transform: translateX(100%); }
        }
      `}</style>
    </div>
  );
};

export default LoadingScreen;