/**
 * Particle Field Effect Component
 * Creates ambient particle system for the Jarvis HUD environment
 * 
 * Performance optimized using instanced geometry
 * Following B-MAD Standards: Under 500 lines with clear separation
 */

import React, { useRef, useMemo } from 'react';
import { useFrame } from '@react-three/fiber';
import * as THREE from 'three';

interface ParticleFieldProps {
  count?: number;
  spread?: number;
  speed?: number;
  color?: string;
  size?: number;
  opacity?: number;
}

const ParticleField: React.FC<ParticleFieldProps> = ({
  count = 5000,
  spread = 50,
  speed = 0.1,
  color = '#00D9FF',
  size = 0.1,
  opacity = 0.6,
}) => {
  const meshRef = useRef<THREE.InstancedMesh>(null);
  const dummy = useMemo(() => new THREE.Object3D(), []);

  // Generate initial particle positions and velocities
  const particles = useMemo(() => {
    const temp = [];
    for (let i = 0; i < count; i++) {
      temp.push({
        position: new THREE.Vector3(
          (Math.random() - 0.5) * spread,
          (Math.random() - 0.5) * spread,
          (Math.random() - 0.5) * spread
        ),
        velocity: new THREE.Vector3(
          (Math.random() - 0.5) * speed,
          (Math.random() - 0.5) * speed,
          (Math.random() - 0.5) * speed
        ),
        scale: Math.random() * 0.5 + 0.5,
      });
    }
    return temp;
  }, [count, spread, speed]);

  // Initialize instance matrices
  useMemo(() => {
    if (meshRef.current) {
      particles.forEach((particle, i) => {
        dummy.position.copy(particle.position);
        dummy.scale.setScalar(particle.scale * size);
        dummy.updateMatrix();
        meshRef.current!.setMatrixAt(i, dummy.matrix);
      });
      meshRef.current.instanceMatrix.needsUpdate = true;
    }
  }, [particles, dummy, size]);

  // Animation loop
  useFrame((state, delta) => {
    if (!meshRef.current) return;

    const time = state.clock.getElapsedTime();

    particles.forEach((particle, i) => {
      // Update position
      particle.position.x += particle.velocity.x * delta;
      particle.position.y += particle.velocity.y * delta;
      particle.position.z += particle.velocity.z * delta;

      // Wrap around boundaries
      if (Math.abs(particle.position.x) > spread / 2) {
        particle.position.x = -particle.position.x;
      }
      if (Math.abs(particle.position.y) > spread / 2) {
        particle.position.y = -particle.position.y;
      }
      if (Math.abs(particle.position.z) > spread / 2) {
        particle.position.z = -particle.position.z;
      }

      // Add some floating motion
      particle.position.y += Math.sin(time * 0.5 + i) * 0.01;

      // Update matrix
      dummy.position.copy(particle.position);
      dummy.scale.setScalar(particle.scale * size * (1 + Math.sin(time + i) * 0.1));
      dummy.updateMatrix();
      meshRef.current!.setMatrixAt(i, dummy.matrix);
    });

    meshRef.current.instanceMatrix.needsUpdate = true;
  });

  return (
    <instancedMesh ref={meshRef} args={[undefined, undefined, count]}>
      <sphereGeometry args={[1, 8, 8]} />
      <meshBasicMaterial
        color={color}
        transparent
        opacity={opacity}
        blending={THREE.AdditiveBlending}
        depthWrite={false}
      />
    </instancedMesh>
  );
};

export default ParticleField;