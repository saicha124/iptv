import { useState, useEffect, useRef } from 'react';
import { ControlPanel } from '@/components/scanner/ControlPanel';
import { TerminalLog } from '@/components/scanner/TerminalLog';
import { ResultsGrid } from '@/components/scanner/ResultsGrid';
import { StatsChart } from '@/components/scanner/StatsChart';
import { HexDump } from '@/components/scanner/HexDump';
import { MOCK_LOGS, MOCK_RESULTS, ScanLog, ScanResult } from '@/lib/mockData';
import { Terminal, Activity, Zap, Target, Cpu, Layers } from 'lucide-react';
import bgImage from '@assets/generated_images/cyberpunk_digital_security_background_with_data_flow.png';
import { cn } from '@/lib/utils';
import { Badge } from '@/components/ui/badge';

export default function ScannerPage() {
  const [logs, setLogs] = useState<ScanLog[]>(MOCK_LOGS);
  const [results, setResults] = useState<ScanResult[]>(MOCK_RESULTS);
  const [isScanning, setIsScanning] = useState(false);
  const [targetUrl, setTargetUrl] = useState('');
  const [geoMethod, setGeoMethod] = useState('0');
  
  // Stats State
  const [attempts, setAttempts] = useState(14205);
  const [hits, setHits] = useState(results.length);
  const [cpm, setCpm] = useState(0);

  const timerRef = useRef<NodeJS.Timeout | null>(null);

  const addLog = (message: string, type: ScanLog['type']) => {
    const newLog: ScanLog = {
      id: Math.random().toString(),
      timestamp: new Date().toLocaleTimeString('en-US', { hour12: false }),
      message,
      type
    };
    setLogs(prev => [...prev.slice(-100), newLog]); // Keep last 100 logs
  };

  const getGeoDescription = (method: string) => {
    switch(method) {
      case '0': return 'GEO Disabled';
      case '1': return 'GEO Mini - Best for all GEO Serv';
      case '2': return 'GEO Cloud - Works on 95% GEO Serv';
      case '3': return 'GEO Vless - Works on 85% GEO Serv';
      case '4': return 'GEO Full - Works on specific Serv';
      default: return 'GEO Disabled';
    }
  };

  const handleStart = () => {
    if (isScanning) return;
    
    if (!targetUrl) {
      addLog('Error: No Target URL specified.', 'error');
      return;
    }

    setIsScanning(true);
    addLog(`\x1b[1;32m    
╔═════════════════════                
║  Android Scanner w/Portal Checker
║  PY  :  Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3
║  Build  : Papy_Gogo_GEO_METHOD_Ultima_ᴾᴿᴱᴹᴵᵁᴹ_v3.py        
║  Sound-On, Exp+Delay Option    
╚═════════════════════\x1b[0m`, 'system');
    
    addLog(`\x1b[0;94m Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3 \x1b[1;32m`, 'info');
    
    setTimeout(() => {
        addLog(`\x1b[92m[+] GEO Method Activated: ${getGeoDescription(geoMethod)}\x1b[0m`, 'success');
    }, 500);

    setTimeout(() => {
        addLog(`Target: ${targetUrl}`, 'info');
    }, 1000);
    
    let speed = 0;
    
    timerRef.current = setInterval(() => {
      // Update stats
      setAttempts(prev => prev + Math.floor(Math.random() * 15) + 5);
      
      // Calculate fake CPM
      speed = Math.min(speed + 10, 850); // Ramp up speed
      setCpm(speed + Math.floor(Math.random() * 50));

      // Randomly log things matching the python script style
      const rand = Math.random();
      if (rand > 0.96) {
         // Simulate checking different endpoints as per script
         const endpoint = ['/portal.php', '/server/load.php', '/c/portal.php'][Math.floor(Math.random() * 3)];
         addLog(`\x1b[95m [ 401 ]\x1b[0m ${endpoint}`, 'warning');
      } else if (rand > 0.98) {
         const endpoint = '/portalstb/';
         addLog(`\x1b[91m [ 403 ]\x1b[0m ${endpoint}`, 'error');
      }

      // Randomly find a "Hit"
      if (Math.random() > 0.992) {
        const newMac = `00:1A:79:${Math.floor(Math.random()*99)}:${Math.floor(Math.random()*99)}:${Math.floor(Math.random()*99)}`;
        addLog(`\x1b[92m [ 200 ]\x1b[0m /c/portal.php`, 'success');
        addLog(`[SUCCESS] HIT FOUND: ${newMac}`, 'success');
        
        const newResult: ScanResult = {
          id: Math.random().toString(),
          portal: targetUrl,
          mac: newMac,
          expiry: '2025-11-20',
          country: ['Italy', 'Germany', 'France', 'UK'][Math.floor(Math.random() * 4)],
          vpn: Math.random() > 0.5,
          proxy: '10.20.30.40',
          proxyType: Math.random() > 0.5 ? 'SOCKS5' : 'HTTP',
          status: 'active',
          type: Math.random() > 0.7 ? 'Premium' : 'Unlimited',
          stalkerDetails: {
            version: '5.6.1',
            timezone: 'Europe/Rome',
            formats: ['m3u8', 'ts'],
            serverTime: new Date().toISOString()
          }
        };
        
        setResults(prev => [newResult, ...prev]);
        setHits(prev => prev + 1);
      }
    }, 100);
  };

  const handleStop = () => {
    setIsScanning(false);
    if (timerRef.current) clearInterval(timerRef.current);
    addLog('Scan aborted by user.', 'error');
    setCpm(0);
  };

  useEffect(() => {
    return () => {
      if (timerRef.current) clearInterval(timerRef.current);
    };
  }, []);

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
                <span>v3.0.0</span>
                <span className="w-1 h-1 rounded-full bg-muted-foreground"></span>
                <span className="text-green-500">Papy Gogo Ed.</span>
              </div>
            </div>
          </div>
          
          {/* Live Stats Header */}
          <div className="hidden md:flex items-center gap-8">
             <div className="flex flex-col items-end">
               <span className="text-[10px] text-muted-foreground uppercase tracking-wider">Attempts</span>
               <div className="flex items-center gap-2 text-xl font-bold font-display text-foreground">
                 <Activity className="w-4 h-4 text-muted-foreground" />
                 {attempts.toLocaleString()}
               </div>
             </div>
             <div className="flex flex-col items-end">
               <span className="text-[10px] text-muted-foreground uppercase tracking-wider">CPM</span>
               <div className="flex items-center gap-2 text-xl font-bold font-display text-secondary">
                 <Zap className="w-4 h-4" />
                 {cpm}
               </div>
             </div>
             <div className="flex flex-col items-end">
               <span className="text-[10px] text-muted-foreground uppercase tracking-wider">Hits</span>
               <div className="flex items-center gap-2 text-xl font-bold font-display text-primary text-glow">
                 <Target className="w-4 h-4" />
                 {hits}
               </div>
             </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="flex-1 container mx-auto p-4 z-10 grid grid-cols-1 lg:grid-cols-12 gap-6">
        
        {/* Left Column: Controls & Log */}
        <div className="lg:col-span-4 space-y-6 flex flex-col h-[calc(100vh-100px)] sticky top-[80px]">
          <div className="shrink-0">
            <ControlPanel 
              onStart={handleStart} 
              onStop={handleStop} 
              isScanning={isScanning}
              targetUrl={targetUrl}
              onTargetUrlChange={setTargetUrl}
              geoMethod={geoMethod}
              onGeoMethodChange={setGeoMethod}
            />
          </div>
          
          {/* Stats Chart */}
          <div className="shrink-0">
            <StatsChart />
          </div>

          <div className="flex-1 min-h-0 relative">
            <TerminalLog logs={logs} />
          </div>
        </div>

        {/* Right Column: Results */}
        <div className="lg:col-span-8 space-y-6 overflow-y-auto flex flex-col">
          <div className="flex items-center justify-between mb-2 shrink-0">
            <h2 className="text-lg font-display uppercase tracking-wider flex items-center gap-2">
              <Layers className="w-5 h-5 text-primary" />
              <span className="text-primary">Detected Targets</span>
              <Badge variant="outline" className="border-primary/50 text-primary bg-primary/10">
                {results.length}
              </Badge>
            </h2>
            <div className="flex items-center gap-2">
              <Cpu className="w-4 h-4 text-muted-foreground animate-pulse" />
              <div className="text-xs text-muted-foreground font-mono">
                MEM: 24% | CPU: 12%
              </div>
            </div>
          </div>
          
          <div className="flex-1 space-y-6">
             <ResultsGrid results={results} />
          </div>
          
          {/* Hex Dump Footer Effect */}
          <div className="h-32 mt-auto border-t border-border pt-4 relative hidden lg:block">
            <div className="absolute top-0 left-0 bg-primary/20 text-primary text-[10px] px-2 py-0.5 font-mono uppercase">
              Memory Dump
            </div>
            <HexDump />
          </div>
        </div>

      </main>
    </div>
  );
}