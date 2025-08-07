/**
 * Notification Panel Component
 * Displays system notifications and alerts
 * 
 * AAI Integration: Real-time system event notifications
 * Following B-MAD Standards: Event notification system
 */

import React, { useState, useEffect } from 'react';
import { JarvisTheme } from '../../config/theme.config';

interface Notification {
  id: string;
  type: 'info' | 'success' | 'warning' | 'error';
  message: string;
  timestamp: Date;
}

const NotificationPanel: React.FC = () => {
  const [notifications, setNotifications] = useState<Notification[]>([]);

  useEffect(() => {
    // Simulate notifications
    const interval = setInterval(() => {
      const types: Notification['type'][] = ['info', 'success', 'warning', 'error'];
      const messages = [
        'System optimization complete',
        'Apollo agent activated',
        'Transcendence milestone reached',
        'Performance threshold adjusted',
        'Roman Framework validated',
      ];

      if (Math.random() > 0.7) {
        const newNotification: Notification = {
          id: Date.now().toString(),
          type: types[Math.floor(Math.random() * types.length)],
          message: messages[Math.floor(Math.random() * messages.length)],
          timestamp: new Date(),
        };

        setNotifications(prev => [newNotification, ...prev].slice(0, 3));
      }
    }, 5000);

    return () => clearInterval(interval);
  }, []);

  const getNotificationColor = (type: Notification['type']) => {
    switch (type) {
      case 'info': return JarvisTheme.colors.primary.main;
      case 'success': return JarvisTheme.colors.success.main;
      case 'warning': return JarvisTheme.colors.warning.main;
      case 'error': return JarvisTheme.colors.error.main;
    }
  };

  if (notifications.length === 0) return null;

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
      {notifications.map((notification) => (
        <div
          key={notification.id}
          style={{
            background: JarvisTheme.colors.background.glass,
            border: `1px solid ${getNotificationColor(notification.type)}`,
            borderRadius: JarvisTheme.borders.radius.md,
            padding: '12px',
            backdropFilter: 'blur(10px)',
            animation: 'slideIn 0.3s ease',
            boxShadow: `0 0 20px ${getNotificationColor(notification.type)}40`,
          }}
        >
          <div style={{
            display: 'flex',
            alignItems: 'center',
            gap: '8px',
            marginBottom: '4px',
          }}>
            <div style={{
              width: '6px',
              height: '6px',
              borderRadius: '50%',
              background: getNotificationColor(notification.type),
              boxShadow: `0 0 10px ${getNotificationColor(notification.type)}`,
            }} />
            <span style={{
              color: getNotificationColor(notification.type),
              fontSize: JarvisTheme.typography.fontSize.xs,
              fontFamily: JarvisTheme.typography.fontFamily.secondary,
              textTransform: 'uppercase',
            }}>
              {notification.type}
            </span>
          </div>
          <p style={{
            margin: 0,
            color: JarvisTheme.colors.text.primary,
            fontSize: JarvisTheme.typography.fontSize.sm,
            fontFamily: JarvisTheme.typography.fontFamily.primary,
          }}>
            {notification.message}
          </p>
        </div>
      ))}
      
      <style>{`
        @keyframes slideIn {
          from {
            opacity: 0;
            transform: translateX(20px);
          }
          to {
            opacity: 1;
            transform: translateX(0);
          }
        }
      `}</style>
    </div>
  );
};

export default NotificationPanel;