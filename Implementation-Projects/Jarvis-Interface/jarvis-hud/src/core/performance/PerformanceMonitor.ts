/**
 * Performance Monitoring System
 * Ensures 60fps performance targets and adaptive quality scaling
 * 
 * AAI Integration: Critical for maintaining Jarvis-level responsiveness
 * Following CLAUDE.md Section 10: Performance & Optimization
 */

// Browser-compatible EventEmitter implementation
class EventEmitter {
  private events: { [key: string]: Function[] } = {};

  on(event: string, listener: Function) {
    if (!this.events[event]) {
      this.events[event] = [];
    }
    this.events[event].push(listener);
  }

  off(event: string, listener: Function) {
    if (!this.events[event]) return;
    this.events[event] = this.events[event].filter(l => l !== listener);
  }

  emit(event: string, ...args: any[]) {
    if (!this.events[event]) return;
    this.events[event].forEach(listener => listener(...args));
  }

  removeAllListeners(event?: string) {
    if (event) {
      delete this.events[event];
    } else {
      this.events = {};
    }
  }
}

export interface PerformanceMetrics {
  fps: number;
  frameTime: number;
  memoryUsage: number;
  drawCalls: number;
  triangles: number;
  particles: number;
  timestamp: number;
}

export interface QualitySettings {
  particleCount: number;
  shadowQuality: 'high' | 'medium' | 'low' | 'off';
  postProcessing: boolean;
  antialiasing: boolean;
  reflections: boolean;
  bloomEffect: boolean;
  motionBlur: boolean;
  resolution: number; // 0.5 to 1.0
}

export class PerformanceMonitor extends EventEmitter {
  private metrics: PerformanceMetrics;
  private qualitySettings: QualitySettings;
  private frameHistory: number[] = [];
  private readonly TARGET_FPS = 60;
  private readonly MIN_FPS = 30;
  private readonly HISTORY_SIZE = 60;
  private lastFrameTime: number = 0;
  private adaptiveQualityEnabled: boolean = true;
  private qualityCheckInterval: number = 1000; // Check every second
  private lastQualityCheck: number = 0;

  constructor() {
    super();
    
    // Initialize with default metrics
    this.metrics = {
      fps: 60,
      frameTime: 16.67,
      memoryUsage: 0,
      drawCalls: 0,
      triangles: 0,
      particles: 0,
      timestamp: Date.now(),
    };

    // Initialize with high quality settings
    this.qualitySettings = {
      particleCount: 100000,
      shadowQuality: 'high',
      postProcessing: true,
      antialiasing: true,
      reflections: true,
      bloomEffect: true,
      motionBlur: true,
      resolution: 1.0,
    };

    // Start monitoring
    this.startMonitoring();
  }

  /**
   * Start the performance monitoring loop
   */
  private startMonitoring(): void {
    const monitor = (currentTime: number) => {
      // Calculate frame time and FPS
      if (this.lastFrameTime > 0) {
        const deltaTime = currentTime - this.lastFrameTime;
        const fps = 1000 / deltaTime;
        
        // Update frame history
        this.frameHistory.push(fps);
        if (this.frameHistory.length > this.HISTORY_SIZE) {
          this.frameHistory.shift();
        }

        // Calculate average FPS
        const avgFps = this.frameHistory.reduce((a, b) => a + b, 0) / this.frameHistory.length;

        // Update metrics
        this.metrics = {
          ...this.metrics,
          fps: Math.round(avgFps),
          frameTime: deltaTime,
          timestamp: currentTime,
        };

        // Check if we need to adjust quality
        if (this.adaptiveQualityEnabled && currentTime - this.lastQualityCheck > this.qualityCheckInterval) {
          this.adjustQualityBasedOnPerformance();
          this.lastQualityCheck = currentTime;
        }

        // Emit metrics update
        this.emit('metrics-update', this.metrics);
      }

      this.lastFrameTime = currentTime;
      requestAnimationFrame(monitor);
    };

    requestAnimationFrame(monitor);
  }

  /**
   * Automatically adjust quality settings based on performance
   */
  private adjustQualityBasedOnPerformance(): void {
    const currentFps = this.metrics.fps;
    const qualityChanged = { ...this.qualitySettings };
    let hasChanged = false;

    // Progressive quality degradation
    if (currentFps < this.MIN_FPS) {
      // Critical performance - aggressive optimization
      if (this.qualitySettings.motionBlur) {
        qualityChanged.motionBlur = false;
        hasChanged = true;
      } else if (this.qualitySettings.bloomEffect) {
        qualityChanged.bloomEffect = false;
        hasChanged = true;
      } else if (this.qualitySettings.reflections) {
        qualityChanged.reflections = false;
        hasChanged = true;
      } else if (this.qualitySettings.postProcessing) {
        qualityChanged.postProcessing = false;
        hasChanged = true;
      } else if (this.qualitySettings.shadowQuality !== 'off') {
        qualityChanged.shadowQuality = this.getNextLowerShadowQuality();
        hasChanged = true;
      } else if (this.qualitySettings.particleCount > 10000) {
        qualityChanged.particleCount = Math.floor(this.qualitySettings.particleCount * 0.75);
        hasChanged = true;
      } else if (this.qualitySettings.resolution > 0.5) {
        qualityChanged.resolution = Math.max(0.5, this.qualitySettings.resolution - 0.1);
        hasChanged = true;
      }
    } else if (currentFps < this.TARGET_FPS - 5) {
      // Below target - moderate optimization
      if (this.qualitySettings.motionBlur) {
        qualityChanged.motionBlur = false;
        hasChanged = true;
      } else if (this.qualitySettings.particleCount > 50000) {
        qualityChanged.particleCount = Math.floor(this.qualitySettings.particleCount * 0.9);
        hasChanged = true;
      }
    } else if (currentFps >= this.TARGET_FPS) {
      // Performance is good - try to increase quality
      if (!this.qualitySettings.postProcessing) {
        qualityChanged.postProcessing = true;
        hasChanged = true;
      } else if (!this.qualitySettings.antialiasing) {
        qualityChanged.antialiasing = true;
        hasChanged = true;
      } else if (this.qualitySettings.shadowQuality !== 'high') {
        qualityChanged.shadowQuality = this.getNextHigherShadowQuality();
        hasChanged = true;
      } else if (this.qualitySettings.particleCount < 100000) {
        qualityChanged.particleCount = Math.min(100000, Math.floor(this.qualitySettings.particleCount * 1.1));
        hasChanged = true;
      } else if (this.qualitySettings.resolution < 1.0) {
        qualityChanged.resolution = Math.min(1.0, this.qualitySettings.resolution + 0.1);
        hasChanged = true;
      }
    }

    // Apply changes if any
    if (hasChanged) {
      this.qualitySettings = qualityChanged;
      this.emit('quality-changed', this.qualitySettings);
      console.log(`[PerformanceMonitor] Quality adjusted - FPS: ${currentFps}`, this.qualitySettings);
    }
  }

  /**
   * Get next lower shadow quality level
   */
  private getNextLowerShadowQuality(): 'high' | 'medium' | 'low' | 'off' {
    switch (this.qualitySettings.shadowQuality) {
      case 'high': return 'medium';
      case 'medium': return 'low';
      case 'low': return 'off';
      default: return 'off';
    }
  }

  /**
   * Get next higher shadow quality level
   */
  private getNextHigherShadowQuality(): 'high' | 'medium' | 'low' | 'off' {
    switch (this.qualitySettings.shadowQuality) {
      case 'off': return 'low';
      case 'low': return 'medium';
      case 'medium': return 'high';
      default: return 'high';
    }
  }

  /**
   * Update performance metrics from Three.js renderer
   */
  public updateRendererMetrics(info: {
    drawCalls?: number;
    triangles?: number;
    particles?: number;
    memory?: number;
  }): void {
    this.metrics = {
      ...this.metrics,
      drawCalls: info.drawCalls ?? this.metrics.drawCalls,
      triangles: info.triangles ?? this.metrics.triangles,
      particles: info.particles ?? this.metrics.particles,
      memoryUsage: info.memory ?? this.metrics.memoryUsage,
    };
  }

  /**
   * Get current performance metrics
   */
  public getMetrics(): PerformanceMetrics {
    return { ...this.metrics };
  }

  /**
   * Get current quality settings
   */
  public getQualitySettings(): QualitySettings {
    return { ...this.qualitySettings };
  }

  /**
   * Manually set quality settings
   */
  public setQualitySettings(settings: Partial<QualitySettings>): void {
    this.qualitySettings = {
      ...this.qualitySettings,
      ...settings,
    };
    this.emit('quality-changed', this.qualitySettings);
  }

  /**
   * Enable or disable adaptive quality
   */
  public setAdaptiveQuality(enabled: boolean): void {
    this.adaptiveQualityEnabled = enabled;
    console.log(`[PerformanceMonitor] Adaptive quality ${enabled ? 'enabled' : 'disabled'}`);
  }

  /**
   * Check if performance is within acceptable range
   */
  public isPerformanceAcceptable(): boolean {
    return this.metrics.fps >= this.MIN_FPS;
  }

  /**
   * Check if performance is optimal
   */
  public isPerformanceOptimal(): boolean {
    return this.metrics.fps >= this.TARGET_FPS - 5;
  }

  /**
   * Get performance status
   */
  public getPerformanceStatus(): 'optimal' | 'acceptable' | 'degraded' | 'critical' {
    const fps = this.metrics.fps;
    
    if (fps >= this.TARGET_FPS - 5) return 'optimal';
    if (fps >= this.TARGET_FPS - 15) return 'acceptable';
    if (fps >= this.MIN_FPS) return 'degraded';
    return 'critical';
  }

  /**
   * Generate performance report
   */
  public generateReport(): string {
    const status = this.getPerformanceStatus();
    const report = `
Performance Report
==================
Status: ${status.toUpperCase()}
FPS: ${this.metrics.fps} / ${this.TARGET_FPS}
Frame Time: ${this.metrics.frameTime.toFixed(2)}ms
Memory: ${(this.metrics.memoryUsage / 1024 / 1024).toFixed(2)}MB
Draw Calls: ${this.metrics.drawCalls}
Triangles: ${this.metrics.triangles.toLocaleString()}
Particles: ${this.metrics.particles.toLocaleString()}

Quality Settings
================
Particle Count: ${this.qualitySettings.particleCount.toLocaleString()}
Shadow Quality: ${this.qualitySettings.shadowQuality}
Post Processing: ${this.qualitySettings.postProcessing ? 'ON' : 'OFF'}
Antialiasing: ${this.qualitySettings.antialiasing ? 'ON' : 'OFF'}
Reflections: ${this.qualitySettings.reflections ? 'ON' : 'OFF'}
Bloom Effect: ${this.qualitySettings.bloomEffect ? 'ON' : 'OFF'}
Motion Blur: ${this.qualitySettings.motionBlur ? 'ON' : 'OFF'}
Resolution: ${(this.qualitySettings.resolution * 100).toFixed(0)}%
    `;
    
    return report.trim();
  }

  /**
   * Cleanup and destroy monitor
   */
  public destroy(): void {
    this.removeAllListeners();
    this.frameHistory = [];
  }
}

// Export singleton instance
export const performanceMonitor = new PerformanceMonitor();

// Export default
export default PerformanceMonitor;