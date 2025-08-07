/**
 * Grid Floor Effect Component
 * Creates a perspective grid for spatial reference in the HUD
 * 
 * Optimized for performance with simple geometry
 * Following B-MAD Standards: Focused single-purpose component
 */

import React from 'react';
import { Plane } from '@react-three/drei';
import * as THREE from 'three';

interface GridFloorProps {
  size?: number;
  divisions?: number;
  color1?: string;
  color2?: string;
  opacity?: number;
}

const GridFloor: React.FC<GridFloorProps> = ({
  size = 100,
  divisions = 50,
  color1 = '#0099CC',
  color2 = '#0A0A0A',
  opacity = 0.3,
}) => {
  return (
    <>
      {/* Main grid */}
      <gridHelper
        args={[size, divisions, color1, color2]}
        position={[0, 0, 0]}
        rotation={[0, 0, 0]}
      />
      
      {/* Reflective plane underneath */}
      <Plane
        args={[size, size]}
        rotation={[-Math.PI / 2, 0, 0]}
        position={[0, -0.01, 0]}
      >
        <meshBasicMaterial
          color={color2}
          transparent
          opacity={opacity * 0.5}
          side={THREE.DoubleSide}
        />
      </Plane>
    </>
  );
};

export default GridFloor;