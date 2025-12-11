import { useState, useEffect } from 'react';
import { ControlPanel } from '@/components/scanner/ControlPanel';
import { TerminalLog } from '@/components/scanner/TerminalLog';
import { ResultsGrid } from '@/components/scanner/ResultsGrid';
import { MOCK_LOGS, MOCK_RESULTS, ScanLog, ScanResult } from '@/lib/mockData';
import { Terminal } from 'lucide-react';
import bgImage from '@assets/generated_images/cyberpunk_digital_security_background_with_data_flow.png';

export default function ScannerPage() {
  const [logs, setLogs] = useState<ScanLog[]>(MOCK_LOGS);
  const [results, setResults] = useState<ScanResult[]>(MOCK_RESULTS);
  const [isScanning, setIsScanning] = useState(false);

  const handleStart = () => {
    setIsScanning(true);
    addLog('Initiating new scan sequence...', 'system');
    
    // Simulate finding things
    setTimeout(() => {
      addLog('Connecting to target portal...', 'info');
    }, 800);
    
    setTimeout(() => {
      addLog('Bypassing firewall rules...', 'warning');
    }, 1500);

    setTimeout(() => {
      addLog('FOUND: 00:1A:79:XX:XX:XX [Active]', 'success');
      const newResult: ScanResult = {
        id: Math.random().toString(),
        portal: 'http://new-portal.com/c/',
        mac: `00:1A:79:${Math.floor(Math.random()*99)}:${Math.floor(Math.random()*99)}:${Math.floor(Math.random()*99)}`,
        expiry: '2025-11-20',
        country: 'France',
        vpn: true,
        proxy: '10.20.30.40',
        proxyType: 'SOCKS5',
        status: 'active',
        type: 'Premium',
        stalkerDetails: {
          version: '5.6.1',
          timezone: 'Europe/Paris',
          formats: ['m3u8'],
          serverTime: '2025-12-11 14:45:00'
        }
      };
      setResults(prev => [newResult, ...prev]);
    }, 2500);

    setTimeout(() => {
        setIsScanning(false);
        addLog('Scan sequence complete.', 'system');
    }, 3000);
  };

  const handleStop = () => {
    setIsScanning(false);
    addLog('Scan aborted by user.', 'error');
  };

  const addLog = (message: string, type: ScanLog['type']) => {
    const newLog: ScanLog = {
      id: Math.random().toString(),
      timestamp: new Date().toLocaleTimeString('en-US', { hour12: false }),
      message,
      type
    };
    setLogs(prev => [...prev, newLog]);
  };

  return (
    <div className="min-h-screen bg-background text-foreground font-mono relative overflow-hidden flex flex-col">
      {/* Background Image with Overlay */}
      <div 
        className="fixed inset-0 z-0 opacity-20 pointer-events-none"
        style={{ 
          backgroundImage: `url(${bgImage})`,
          backgroundSize: 'cover',
          backgroundPosition: 'center'
        }}
      />
      
      {/* Scan Line Effect */}
      <div className="fixed inset-0 z-50 pointer-events-none scan-line opacity-10 mix-blend-overlay"></div>

      {/* Header */}
      <header className="border-b border-border bg-black/40 backdrop-blur-md sticky top-0 z-40">
        <div className="container mx-auto p-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-primary/10 border border-primary/50 rounded-sm">
              <Terminal className="w-6 h-6 text-primary" />
            </div>
            <div>
              <h1 className="text-xl md:text-2xl font-display font-bold uppercase tracking-widest text-white glitch-text" data-text="MAC☆ScAn Pro">
                MAC☆ScAn <span className="text-primary">Pro</span>
              </h1>
              <div className="flex items-center gap-2 text-[10px] text-muted-foreground uppercase tracking-widest">
                <span>v2.0.1</span>
                <span className="w-1 h-1 rounded-full bg-muted-foreground"></span>
                <span className="text-green-500">System Online</span>
              </div>
            </div>
          </div>
          <div className="hidden md:flex items-center gap-4 text-xs font-mono text-muted-foreground">
             <div>IP: <span className="text-primary">192.168.1.X</span> (Protected)</div>
             <div>PROXY: <span className="text-secondary">ACTIVE</span></div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1 container mx-auto p-4 z-10 grid grid-cols-1 lg:grid-cols-12 gap-6">
        
        {/* Left Column: Controls & Log */}
        <div className="lg:col-span-4 space-y-6 flex flex-col h-[calc(100vh-100px)] sticky top-[80px]">
          <div className="shrink-0">
            <ControlPanel onStart={handleStart} onStop={handleStop} isScanning={isScanning} />
          </div>
          <div className="flex-1 min-h-0">
            <TerminalLog logs={logs} />
          </div>
        </div>

        {/* Right Column: Results */}
        <div className="lg:col-span-8 space-y-6 overflow-y-auto">
          <div className="flex items-center justify-between mb-2">
            <h2 className="text-lg font-display uppercase tracking-wider flex items-center gap-2">
              <span className="text-primary">Detected Targets</span>
              <span className="px-2 py-0.5 bg-primary/20 text-primary text-xs rounded-full border border-primary/30">
                {results.length}
              </span>
            </h2>
            <div className="text-xs text-muted-foreground">
              Last update: {new Date().toLocaleTimeString()}
            </div>
          </div>
          
          <ResultsGrid results={results} />
        </div>

      </main>
    </div>
  );
}