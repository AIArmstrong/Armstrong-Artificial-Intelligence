/**
 * Jarvis HUD Interface - Main Application Component
 * 
 * AAI Integration: Entry point for the Jarvis-inspired interface
 * Following CLAUDE.md standards for systematic development
 */

// import { Suspense } from 'react' // Available for future use
import HUDContainer from './components/HUD/HUDContainer'
import './App.css'

function App() {
  return (
    <HUDContainer 
      debugMode={true}
      enableStats={true}
      adaptiveQuality={true}
    />
  )
}

export default App
