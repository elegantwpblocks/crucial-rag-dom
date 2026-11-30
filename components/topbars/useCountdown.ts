'use client';
import { useEffect, useState } from 'react';

export interface CountdownParts {
  days: number;
  hours: number;
  minutes: number;
  seconds: number;
  expired: boolean;
}

/** Ticks every second toward an ISO end date. Starts at zero until mounted (SSR-safe). */
export function useCountdown(endsAt: string): CountdownParts {
  const [parts, setParts] = useState<CountdownParts>({ days: 0, hours: 0, minutes: 0, seconds: 0, expired: false });

  useEffect(() => {
    const target = new Date(endsAt).getTime();
    const tick = () => {
      const ms = Math.max(0, target - Date.now());
      setParts({
        days: Math.floor(ms / 86_400_000),
        hours: Math.floor(ms / 3_600_000) % 24,
        minutes: Math.floor(ms / 60_000) % 60,
        seconds: Math.floor(ms / 1_000) % 60,
        expired: ms === 0,
      });
    };
    tick();
    const id = setInterval(tick, 1000);
    return () => clearInterval(id);
  }, [endsAt]);

  return parts;
}
