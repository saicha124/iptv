import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Switch } from '@/components/ui/switch';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Upload, Shield, Zap, Radio, Globe, FileText } from 'lucide-react';
import { cn } from '@/lib/utils';

interface ControlPanelProps {
  onStart: () => void;
  onStop: () => void;
  isScanning: boolean;
}

export function ControlPanel({ onStart, onStop, isScanning }: ControlPanelProps) {
  const [useVpn, setUseVpn] = useState(true);
  const [attackMode, setAttackMode] = useState(false);

  return (
    <Card className="border-border bg-card/50 backdrop-blur-md h-full">
      <CardHeader className="border-b border-border pb-4">
        <CardTitle className="text-xl font-display uppercase tracking-wider flex items-center gap-2 text-primary">
          <Radio className="w-5 h-5 animate-pulse" />
          Scanner Configuration
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-6 pt-6">
        <div className="space-y-2">
          <Label className="text-xs uppercase tracking-wider text-muted-foreground">Target Portal URL</Label>
          <div className="relative group">
            <Globe className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground group-focus-within:text-primary transition-colors" />
            <Input 
              placeholder="http://portal.example.com/c/" 
              className="pl-9 bg-black/20 border-border focus:border-primary/50 transition-all font-mono"
            />
          </div>
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div className="space-y-2">
            <Label className="text-xs uppercase tracking-wider text-muted-foreground">MAC List</Label>
            <div className="border-2 border-dashed border-border hover:border-primary/50 transition-colors rounded-sm p-4 flex flex-col items-center justify-center gap-2 cursor-pointer bg-black/10 group">
              <FileText className="w-6 h-6 text-muted-foreground group-hover:text-primary transition-colors" />
              <span className="text-xs text-muted-foreground text-center">Drop MACs.txt</span>
            </div>
          </div>
          <div className="space-y-2">
            <Label className="text-xs uppercase tracking-wider text-muted-foreground">Proxies</Label>
            <div className="border-2 border-dashed border-border hover:border-primary/50 transition-colors rounded-sm p-4 flex flex-col items-center justify-center gap-2 cursor-pointer bg-black/10 group">
              <Upload className="w-6 h-6 text-muted-foreground group-hover:text-primary transition-colors" />
              <span className="text-xs text-muted-foreground text-center">Drop Proxies.txt</span>
            </div>
          </div>
        </div>

        <div className="space-y-4 pt-2 border-t border-border">
          <div className="flex items-center justify-between">
            <div className="space-y-0.5">
              <div className="flex items-center gap-2">
                <Shield className={cn("w-4 h-4", useVpn ? "text-primary" : "text-muted-foreground")} />
                <Label className="text-sm font-medium">VPN Protection</Label>
              </div>
              <p className="text-xs text-muted-foreground pl-6">Route traffic through secure tunnel</p>
            </div>
            <Switch checked={useVpn} onCheckedChange={setUseVpn} />
          </div>

          <div className="flex items-center justify-between">
            <div className="space-y-0.5">
              <div className="flex items-center gap-2">
                <Zap className={cn("w-4 h-4", attackMode ? "text-red-500" : "text-muted-foreground")} />
                <Label className="text-sm font-medium">Attack Mode</Label>
              </div>
              <p className="text-xs text-muted-foreground pl-6">Aggressive connection retries</p>
            </div>
            <Switch checked={attackMode} onCheckedChange={setAttackMode} />
          </div>
        </div>

        <Button 
          className={cn(
            "w-full font-display uppercase tracking-widest text-lg h-12 relative overflow-hidden transition-all",
            isScanning 
              ? "bg-red-900/50 hover:bg-red-900/70 text-red-100 border-red-500/50" 
              : "bg-primary/20 hover:bg-primary/30 text-primary border-primary/50 hover:box-glow"
          )}
          variant="outline"
          onClick={isScanning ? onStop : onStart}
        >
          {isScanning ? (
            <span className="flex items-center gap-2">
              <span className="animate-spin">⟳</span> Abort Scan
            </span>
          ) : (
            <span className="flex items-center gap-2">
              <span className="animate-pulse">▶</span> Initiate Scan
            </span>
          )}
        </Button>
      </CardContent>
    </Card>
  );
}