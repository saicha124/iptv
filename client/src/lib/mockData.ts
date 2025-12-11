export interface ScanLog {
  id: string;
  timestamp: string;
  message: string;
  type: 'info' | 'success' | 'warning' | 'error' | 'system';
}

export interface ScanResult {
  id: string;
  portal: string;
  mac: string;
  expiry: string;
  country: string;
  vpn: boolean;
  proxy: string | null;
  proxyType?: 'HTTP' | 'HTTPS' | 'SOCKS4' | 'SOCKS5';
  status: 'active' | 'expired' | 'banned';
  type: 'Unlimited' | 'Free' | 'Premium';
  stalkerDetails?: {
    version: string;
    timezone: string;
    formats: string[];
    serverTime: string;
  };
}

export const MOCK_LOGS: ScanLog[] = [
  { id: '1', timestamp: '10:42:01', message: 'Initializing MAC☆ScAn v2.0...', type: 'system' },
  { id: '2', timestamp: '10:42:02', message: 'Loading modules: requests, colorama, cloudscraper', type: 'info' },
  { id: '3', timestamp: '10:42:03', message: 'Modules loaded successfully', type: 'success' },
  { id: '4', timestamp: '10:42:03', message: 'Checking internet connection...', type: 'info' },
  { id: '5', timestamp: '10:42:04', message: 'Connection established: 45ms latency', type: 'success' },
  { id: '6', timestamp: '10:42:05', message: 'Proxy list loaded: 1,420 proxies active', type: 'warning' },
  { id: '7', timestamp: '10:42:06', message: 'Target: http://portal.example.com/c/', type: 'info' },
  { id: '8', timestamp: '10:42:08', message: 'Starting brute force attack...', type: 'warning' },
];

export const MOCK_RESULTS: ScanResult[] = [
  {
    id: '0',
    portal: 'http://417572845946.cdn-fug.com:80/c/',
    mac: '00:1A:79:00:1E:B8',
    expiry: '2026-06-15',
    country: 'United Kingdom',
    vpn: true,
    proxy: '45.12.34.56:8080',
    proxyType: 'SOCKS5',
    status: 'active',
    type: 'Unlimited',
    stalkerDetails: {
      version: '5.6.1',
      timezone: 'Europe/London',
      formats: ['m3u8', 'ts'],
      serverTime: '2025-12-11 14:42:00'
    }
  },
  {
    id: '1',
    portal: 'http://portal.stream-extreme.com/c/',
    mac: '00:1A:79:45:23:12',
    expiry: '2025-12-31',
    country: 'United States',
    vpn: true,
    proxy: '192.168.1.1:8080',
    proxyType: 'HTTP',
    status: 'active',
    type: 'Unlimited',
    stalkerDetails: {
      version: '5.6.1',
      timezone: 'Europe/Paris',
      formats: ['m3u', 'm3u8', 'ts'],
      serverTime: '2025-12-11 14:30:00'
    }
  },
  {
    id: '2',
    portal: 'http://iptv.global-server.net/c/',
    mac: '00:1A:79:88:99:00',
    expiry: '2024-05-15',
    country: 'Netherlands',
    vpn: false,
    proxy: null,
    status: 'expired',
    type: 'Free',
    stalkerDetails: {
      version: '5.2.0',
      timezone: 'Europe/Amsterdam',
      formats: ['m3u8'],
      serverTime: '2024-05-15 09:00:00'
    }
  },
  {
    id: '3',
    portal: 'http://secure-view.tv/c/',
    mac: '00:1A:79:11:22:33',
    expiry: '2026-01-01',
    country: 'Germany',
    vpn: true,
    proxy: '10.0.0.5:3128',
    proxyType: 'SOCKS4',
    status: 'active',
    type: 'Premium',
    stalkerDetails: {
      version: '5.7.0',
      timezone: 'Europe/Berlin',
      formats: ['m3u', 'ts', 'mp4'],
      serverTime: '2025-12-11 14:35:00'
    }
  },
];