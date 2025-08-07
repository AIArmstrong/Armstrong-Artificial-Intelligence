/**
 * Jarvis HUD Demo - Complete Implementation Example
 * 
 * This file demonstrates a fully functional Jarvis-style HUD interface
 * using React Three Fiber and modern web technologies.
 * 
 * Features:
 * - 3D holographic panels with WebGL rendering
 * - Real-time data visualization
 * - Particle effects and glow animations
 * - Responsive design with adaptive performance
 * - Authentic Jarvis color scheme and typography
 */

import React, { Suspense, useRef, useState, useEffect } from 'react'
import { Canvas, useFrame, useThree } from '@react-three/fiber'
import { Html, PerformanceMonitor, Text3D, Float } from '@react-three/drei'
import { motion, AnimatePresence } from 'framer-motion'
import * as THREE from 'three'
import styled from '@emotion/styled'

// =============================================================================
// STYLED COMPONENTS
// =============================================================================

const HUDContainer = styled.div`
  position: fixed;
  top: 0;
  left: 0;
  width: 100vw;
  height: 100vh;
  background: linear-gradient(
    135deg,
    #0B1426 0%,
    #1A2332 50%,
    #0B1426 100%
  );
  overflow: hidden;
  font-family: 'Inter', sans-serif;
`

const HUDOverlay = styled.div`
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 10;
  
  /* Scanline effect */
  &::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: linear-gradient(
      transparent 50%,
      rgba(0, 229, 255, 0.03) 50%
    );
    background-size: 100% 4px;
    animation: scanlines 2s linear infinite;
    pointer-events: none;
  }
  
  @keyframes scanlines {
    0% { transform: translateY(-4px); }
    100% { transform: translateY(4px); }
  }
`

const PanelContent = styled(motion.div)`
  background: linear-gradient(
    135deg,
    rgba(0, 229, 255, 0.1) 0%,
    rgba(11, 20, 38, 0.95) 50%,
    rgba(0, 229, 255, 0.05) 100%
  );
  border: 1px solid rgba(0, 229, 255, 0.4);
  border-radius: 8px;
  padding: 20px;
  backdrop-filter: blur(10px);
  box-shadow: 
    0 0 20px rgba(0, 229, 255, 0.3),
    inset 0 0 20px rgba(0, 229, 255, 0.1);
  
  .panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 16px;
    padding-bottom: 8px;
    border-bottom: 1px solid rgba(0, 229, 255, 0.2);
  }
  
  .panel-title {
    font-family: 'Orbitron', monospace;
    font-size: 14px;
    font-weight: 700;
    color: #00E5FF;
    text-transform: uppercase;
    letter-spacing: 2px;
    margin: 0;
    text-shadow: 0 0 10px rgba(0, 229, 255, 0.5);
  }
  
  .status-indicator {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #00FF41;
    box-shadow: 0 0 8px #00FF41;
    animation: pulse 2s ease-in-out infinite;
  }
  
  .data-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 12px;
    margin-top: 12px;
  }
  
  .data-item {
    display: flex;
    flex-direction: column;
    gap: 4px;
  }
  
  .data-label {
    font-size: 10px;
    color: #B0BEC5;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 500;
  }
  
  .data-value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 16px;
    color: #E8F4FD;
    font-weight: 600;
  }
  
  .progress-bar {
    width: 100%;
    height: 6px;
    background: rgba(0, 229, 255, 0.2);
    border-radius: 3px;
    overflow: hidden;
    margin-top: 8px;
  }
  
  .progress-fill {
    height: 100%;
    background: linear-gradient(90deg, #00E5FF, #00FF41);
    border-radius: 3px;
    box-shadow: 0 0 8px rgba(0, 229, 255, 0.6);
    transition: width 0.3s ease;
  }
  
  @keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.4; }
  }
`

// =============================================================================
// PARTICLE SYSTEM COMPONENT
// =============================================================================

function ParticleField({ count = 2000 }) {
  const pointsRef = useRef<THREE.Points>(null)
  const positionsRef = useRef<Float32Array>()
  
  // Generate particle positions
  React.useMemo(() => {
    const positions = new Float32Array(count * 3)
    
    for (let i = 0; i < count; i++) {
      positions[i * 3] = (Math.random() - 0.5) * 50      // x
      positions[i * 3 + 1] = (Math.random() - 0.5) * 30  // y  
      positions[i * 3 + 2] = (Math.random() - 0.5) * 40  // z
    }
    
    positionsRef.current = positions
  }, [count])
  
  // Animate particles
  useFrame((state) => {
    if (pointsRef.current && positionsRef.current) {
      const positions = positionsRef.current
      
      for (let i = 0; i < count; i++) {
        // Gentle floating motion
        positions[i * 3 + 1] += Math.sin(state.clock.elapsedTime + i * 0.01) * 0.001
        
        // Wrap around screen
        if (positions[i * 3 + 1] > 15) positions[i * 3 + 1] = -15
        if (positions[i * 3 + 1] < -15) positions[i * 3 + 1] = 15
      }
      
      pointsRef.current.geometry.attributes.position.needsUpdate = true
      pointsRef.current.rotation.y = state.clock.elapsedTime * 0.02
    }
  })
  
  return (
    <points ref={pointsRef}>
      <bufferGeometry>
        <bufferAttribute
          attach="attributes-position"
          count={count}
          array={positionsRef.current}
          itemSize={3}
        />
      </bufferGeometry>
      <pointsMaterial
        size={0.05}
        color="#00E5FF"
        transparent
        opacity={0.6}
        sizeAttenuation={true}
      />
    </points>
  )
}

// =============================================================================
// 3D HUD PANEL COMPONENT
// =============================================================================

function HUDPanel3D({ 
  position, 
  size = [4, 3],
  title,
  children,
  status = 'active'
}: {
  position: [number, number, number]
  size?: [number, number]
  title: string
  children: React.ReactNode
  status?: 'idle' | 'active' | 'alert'
}) {
  const meshRef = useRef<THREE.Mesh>(null)
  const materialRef = useRef<THREE.MeshBasicMaterial>(null)
  
  const statusColors = {
    idle: new THREE.Color(0x546E7A),
    active: new THREE.Color(0x00E5FF),
    alert: new THREE.Color(0xFFA726)
  }
  
  const targetOpacity = status === 'alert' ? 0.9 : status === 'active' ? 0.7 : 0.4
  
  useFrame((state, delta) => {
    if (materialRef.current) {
      // Smooth color and opacity transitions
      materialRef.current.color.lerp(statusColors[status], delta * 2)
      materialRef.current.opacity = THREE.MathUtils.lerp(
        materialRef.current.opacity,
        targetOpacity,
        delta * 3
      )
    }
    
    if (meshRef.current) {
      // Subtle hover animation
      const hover = Math.sin(state.clock.elapsedTime * 1.5) * 0.02
      meshRef.current.position.z = position[2] + hover
    }
  })
  
  return (
    <group position={position}>
      {/* Panel background */}
      <mesh ref={meshRef}>
        <planeGeometry args={size} />
        <meshBasicMaterial
          ref={materialRef}
          transparent
          opacity={0.7}
          color={0x00E5FF}
        />
      </mesh>
      
      {/* Panel border */}
      <lineSegments>
        <edgesGeometry args={[new THREE.PlaneGeometry(...size)]} />
        <lineBasicMaterial color="#00E5FF" opacity={0.8} transparent />
      </lineSegments>
      
      {/* HTML content overlay */}
      <Html
        transform
        occlude
        distanceFactor={8}
        position={[0, 0, 0.01]}
      >
        <PanelContent
          initial={{ opacity: 0, scale: 0.8 }}
          animate={{ opacity: 1, scale: 1 }}
          transition={{ duration: 0.5, ease: "easeOut" }}
          style={{
            width: `${size[0] * 60}px`,
            height: `${size[1] * 60}px`
          }}
        >
          <div className="panel-header">
            <h3 className="panel-title">{title}</h3>
            <div className="status-indicator" />
          </div>
          {children}
        </PanelContent>
      </Html>
    </group>
  )
}

// =============================================================================
// SYSTEM STATUS PANEL
// =============================================================================

function SystemStatusPanel() {
  const [systemData, setSystemData] = useState({
    cpuUsage: 45,
    memoryUsage: 62,
    networkLatency: 23,
    uptime: '14:32:18'
  })
  
  // Simulate real-time data updates
  useEffect(() => {
    const interval = setInterval(() => {
      setSystemData(prev => ({
        cpuUsage: Math.max(20, Math.min(90, prev.cpuUsage + (Math.random() - 0.5) * 10)),
        memoryUsage: Math.max(30, Math.min(95, prev.memoryUsage + (Math.random() - 0.5) * 8)),
        networkLatency: Math.max(10, Math.min(100, prev.networkLatency + (Math.random() - 0.5) * 15)),
        uptime: new Date().toLocaleTimeString()
      }))
    }, 2000)
    
    return () => clearInterval(interval)
  }, [])
  
  return (
    <div className="data-grid">
      <div className="data-item">
        <div className="data-label">CPU Usage</div>
        <div className="data-value">{systemData.cpuUsage.toFixed(1)}%</div>
        <div className="progress-bar">
          <div 
            className="progress-fill" 
            style={{ width: `${systemData.cpuUsage}%` }}
          />
        </div>
      </div>
      
      <div className="data-item">
        <div className="data-label">Memory</div>
        <div className="data-value">{systemData.memoryUsage.toFixed(1)}%</div>
        <div className="progress-bar">
          <div 
            className="progress-fill" 
            style={{ width: `${systemData.memoryUsage}%` }}
          />
        </div>
      </div>
      
      <div className="data-item">
        <div className="data-label">Network</div>
        <div className="data-value">{systemData.networkLatency}ms</div>
      </div>
      
      <div className="data-item">
        <div className="data-label">Uptime</div>
        <div className="data-value">{systemData.uptime}</div>
      </div>
    </div>
  )
}

// =============================================================================
// MISSION TRACKER PANEL
// =============================================================================

function MissionTrackerPanel() {
  const [missionData, setMissionData] = useState({
    objective: 'Data Analysis',
    progress: 73,
    status: 'In Progress',
    eta: '00:14:32'
  })
  
  useEffect(() => {
    const interval = setInterval(() => {
      setMissionData(prev => ({
        ...prev,
        progress: Math.min(100, prev.progress + Math.random() * 2),
        eta: new Date(Date.now() + Math.random() * 1000000).toLocaleString().split(', ')[1]
      }))
    }, 3000)
    
    return () => clearInterval(interval)
  }, [])
  
  return (
    <div>
      <div className="data-item">
        <div className="data-label">Current Objective</div>
        <div className="data-value">{missionData.objective}</div>
      </div>
      
      <div className="data-item" style={{ marginTop: '16px' }}>
        <div className="data-label">Progress</div>
        <div className="data-value">{missionData.progress.toFixed(1)}%</div>
        <div className="progress-bar">
          <div 
            className="progress-fill" 
            style={{ width: `${missionData.progress}%` }}
          />
        </div>
      </div>
      
      <div className="data-grid" style={{ marginTop: '16px' }}>
        <div className="data-item">
          <div className="data-label">Status</div>
          <div className="data-value">{missionData.status}</div>
        </div>
        
        <div className="data-item">
          <div className="data-label">ETA</div>
          <div className="data-value">{missionData.eta}</div>
        </div>
      </div>
    </div>
  )
}

// =============================================================================
// ENVIRONMENTAL SCANNER PANEL
// =============================================================================

function EnvironmentalPanel() {
  const [envData, setEnvData] = useState({
    temperature: 23.4,
    humidity: 45,
    pressure: 1013.2,
    radiation: 0.12
  })
  
  useEffect(() => {
    const interval = setInterval(() => {
      setEnvData(prev => ({
        temperature: prev.temperature + (Math.random() - 0.5) * 2,
        humidity: Math.max(20, Math.min(80, prev.humidity + (Math.random() - 0.5) * 5)),
        pressure: prev.pressure + (Math.random() - 0.5) * 3,
        radiation: Math.max(0, prev.radiation + (Math.random() - 0.5) * 0.05)
      }))
    }, 2500)
    
    return () => clearInterval(interval)
  }, [])
  
  return (
    <div className="data-grid">
      <div className="data-item">
        <div className="data-label">Temperature</div>
        <div className="data-value">{envData.temperature.toFixed(1)}°C</div>
      </div>
      
      <div className="data-item">
        <div className="data-label">Humidity</div>
        <div className="data-value">{envData.humidity.toFixed(0)}%</div>
      </div>
      
      <div className="data-item">
        <div className="data-label">Pressure</div>
        <div className="data-value">{envData.pressure.toFixed(1)} hPa</div>
      </div>
      
      <div className="data-item">
        <div className="data-label">Radiation</div>
        <div className="data-value">{envData.radiation.toFixed(3)} μSv/h</div>
      </div>
    </div>
  )
}

// =============================================================================
// ADAPTIVE PIXEL RATIO COMPONENT
// =============================================================================

function AdaptivePixelRatio() {
  const current = useThree((state) => state.performance.current)
  const setPixelRatio = useThree((state) => state.setDpr)
  
  React.useEffect(() => {
    setPixelRatio(window.devicePixelRatio * current)
  }, [current, setPixelRatio])
  
  return null
}

// =============================================================================
// CAMERA CONTROLLER
// =============================================================================

function CameraController() {
  const { camera } = useThree()
  
  useFrame((state) => {
    // Subtle camera movement for immersion
    const time = state.clock.elapsedTime
    camera.position.x = Math.sin(time * 0.1) * 0.5
    camera.position.y = Math.cos(time * 0.15) * 0.3
    camera.lookAt(0, 0, 0)
  })
  
  return null
}

// =============================================================================
// MAIN HUD SCENE
// =============================================================================

function HUDScene() {
  return (
    <>
      {/* Lighting */}
      <ambientLight intensity={0.4} />
      <pointLight position={[10, 10, 10]} intensity={0.8} color="#00E5FF" />
      <pointLight position={[-10, -10, 10]} intensity={0.6} color="#0066CC" />
      
      {/* Camera controller */}
      <CameraController />
      
      {/* Particle background */}
      <ParticleField count={1500} />
      
      {/* HUD Panels arranged in 3D space */}
      <HUDPanel3D
        position={[-6, 2, 0]}
        size={[4.5, 3]}
        title="System Status"
        status="active"
      >
        <SystemStatusPanel />
      </HUDPanel3D>
      
      <HUDPanel3D
        position={[6, 2, 0]}
        size={[4.5, 3]}
        title="Mission Tracker"
        status="active"
      >
        <MissionTrackerPanel />
      </HUDPanel3D>
      
      <HUDPanel3D
        position={[0, -2, 0]}
        size={[5, 2.5]}
        title="Environmental Scanner"
        status="idle"
      >
        <EnvironmentalPanel />
      </HUDPanel3D>
      
      {/* Floating 3D text */}
      <Float
        speed={2}
        rotationIntensity={0.1}
        floatIntensity={0.2}
      >
        <Text3D
          font="/fonts/orbitron.json"
          size={0.8}
          height={0.1}
          position={[0, 5, -2]}
        >
          J.A.R.V.I.S.
          <meshBasicMaterial color="#00E5FF" />
        </Text3D>
      </Float>
    </>
  )
}

// =============================================================================
// LOADING COMPONENT
// =============================================================================

function HUDLoading() {
  return (
    <div style={{
      position: 'absolute',
      top: '50%',
      left: '50%',
      transform: 'translate(-50%, -50%)',
      color: '#00E5FF',
      fontFamily: 'Orbitron, monospace',
      fontSize: '18px',
      textAlign: 'center'
    }}>
      <div style={{ marginBottom: '20px' }}>
        INITIALIZING J.A.R.V.I.S. INTERFACE...
      </div>
      <div style={{
        width: '200px',
        height: '4px',
        background: 'rgba(0, 229, 255, 0.2)',
        borderRadius: '2px',
        overflow: 'hidden'
      }}>
        <div style={{
          width: '60%',
          height: '100%',
          background: 'linear-gradient(90deg, #00E5FF, #00FF41)',
          borderRadius: '2px',
          animation: 'loading 2s ease-in-out infinite'
        }} />
      </div>
    </div>
  )
}

// =============================================================================
// MAIN JARVIS HUD COMPONENT
// =============================================================================

export default function JarvisHUDDemo() {
  const [isLoading, setIsLoading] = useState(true)
  
  useEffect(() => {
    // Simulate loading time
    const timer = setTimeout(() => setIsLoading(false), 3000)
    return () => clearTimeout(timer)
  }, [])
  
  return (
    <HUDContainer>
      <AnimatePresence>
        {isLoading ? (
          <motion.div
            key="loading"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            transition={{ duration: 0.5 }}
            style={{ position: 'relative', width: '100%', height: '100%' }}
          >
            <HUDLoading />
          </motion.div>
        ) : (
          <motion.div
            key="hud"
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            transition={{ duration: 1, ease: "easeOut" }}
            style={{ width: '100%', height: '100%' }}
          >
            <Canvas
              camera={{ position: [0, 0, 12], fov: 60 }}
              gl={{
                antialias: true,
                alpha: true,
                powerPreference: "high-performance"
              }}
              frameloop="demand"
              dpr={[1, 2]}
            >
              <Suspense fallback={null}>
                <PerformanceMonitor
                  onIncline={() => console.log('Performance improved')}
                  onDecline={() => console.log('Performance declined')}
                >
                  <AdaptivePixelRatio />
                  <HUDScene />
                </PerformanceMonitor>
              </Suspense>
            </Canvas>
            
            <HUDOverlay />
          </motion.div>
        )}
      </AnimatePresence>
      
      {/* Global styles */}
      <style jsx global>{`
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;600;700&display=swap');
        
        * {
          margin: 0;
          padding: 0;
          box-sizing: border-box;
        }
        
        body {
          background: #000;
          overflow: hidden;
        }
        
        @keyframes loading {
          0% { transform: translateX(-100%); }
          50% { transform: translateX(0%); }
          100% { transform: translateX(100%); }
        }
      `}</style>
    </HUDContainer>
  )
}

// =============================================================================
// USAGE EXAMPLE
// =============================================================================

/*
To use this component in your React application:

import JarvisHUDDemo from './components/JarvisHUDDemo'

function App() {
  return (
    <div>
      <JarvisHUDDemo />
    </div>
  )
}

Required dependencies:
- npm install react react-dom
- npm install @react-three/fiber @react-three/drei three
- npm install @emotion/react @emotion/styled
- npm install framer-motion

Optional for enhanced functionality:
- npm install @react-three/postprocessing (for advanced visual effects)
- npm install zustand (for state management)
- npm install gsap (for complex animations)

Performance optimization notes:
- Uses frameloop="demand" for better performance
- Implements adaptive pixel ratio based on device capabilities
- Includes performance monitoring for quality scaling
- Optimized particle system with efficient buffer geometry
- Proper cleanup and memory management for all animated elements
*/