import { useState, useRef } from 'react';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Label } from '@/components/ui/label';
import { Switch } from '@/components/ui/switch';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Upload, Shield, Zap, Radio, Globe, FileText, CheckCircle2 } from 'lucide-react';
import { cn } from '@/lib/utils';
import { toast } from 'sonner';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@/components/ui/select";

interface ControlPanelProps {
  onStart: () => void;
  onStop: () => void;
  isScanning: boolean;
  targetUrl: string;
  onTargetUrlChange: (url: string) => void;
  geoMethod: string;
  onGeoMethodChange: (method: string) => void;
}

export function ControlPanel({ 
  onStart, 
  onStop, 
  isScanning, 
  targetUrl, 
  onTargetUrlChange,
  geoMethod,
  onGeoMethodChange
}: ControlPanelProps) {
  const [useVpn, setUseVpn] = useState(true);
  const [attackMode, setAttackMode] = useState(false);
  const [macFile, setMacFile] = useState<string | null>(null);
  const [proxyFile, setProxyFile] = useState<string | null>(null);
  
  const macInputRef = useRef<HTMLInputElement>(null);
  const proxyInputRef = useRef<HTMLInputElement>(null);

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>, type: 'mac' | 'proxy') => {
    const file = e.target.files?.[0];
    if (file) {
      if (type === 'mac') {
        setMacFile(file.name);
        toast.success(`Loaded MAC list: ${file.name}`);
      } else {
        setProxyFile(file.name);
        toast.success(`Loaded Proxy list: ${file.name}`);
      }
    }
  };

  return (
    <Card className="border-border bg-card/50 backdrop-blur-md h-full">
      <CardHeader className="border-b border-border pb-4">
        <CardTitle className="text-xl font-display uppercase tracking-wider flex items-center gap-2 text-primary">
          <Radio className="w-5 h-5 animate-pulse" />
          Papy Gogo Scanner v3
        </CardTitle>
      </CardHeader>
      <CardContent className="space-y-6 pt-6">
        <div className="space-y-2">
          <Label className="text-xs uppercase tracking-wider text-muted-foreground">Target Portal URL</Label>
          <div className="relative group">
            <Globe className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground group-focus-within:text-primary transition-colors" />
            <Input 
              value={targetUrl}
              onChange={(e) => onTargetUrlChange(e.target.value)}
              placeholder="http://portal.example.com/c/" 
              className="pl-9 bg-black/20 border-border focus:border-primary/50 transition-all font-mono"
            />
          </div>
        </div>

        <div className="space-y-2">
          <Label className="text-xs uppercase tracking-wider text-muted-foreground">GEO Method</Label>
          <Select value={geoMethod} onValueChange={onGeoMethodChange}>
            <SelectTrigger className="bg-black/20 border-border font-mono">
              <SelectValue placeholder="Select Method" />
            </SelectTrigger>
            <SelectContent className="bg-card border-border">
              <SelectItem value="0">0 - GEO Disabled</SelectItem>
              <SelectItem value="1">1 - GEO Mini (Best for all)</SelectItem>
              <SelectItem value="2">2 - GEO Cloud (95% Success)</SelectItem>
              <SelectItem value="3">3 - GEO Vless (85% Success)</SelectItem>
              <SelectItem value="4">4 - GEO Full (Aggressive)</SelectItem>
            </SelectContent>
          </Select>
          <p className="text-[10px] text-muted-foreground px-1">
            {geoMethod === '0' && "Standard scanning without GEO headers."}
            {geoMethod === '1' && "Adds basic US/Google headers."}
            {geoMethod === '2' && "Uses Cloudflare headers to bypass blocks."}
            {geoMethod === '3' && "Advanced headers for tough GEO locks."}
            {geoMethod === '4' && "Aggressive IP spoofing + SSL verify off."}
          </p>
        </div>

        <div className="grid grid-cols-2 gap-4">
          <div className="space-y-2">
            <Label className="text-xs uppercase tracking-wider text-muted-foreground">MAC List</Label>
            <input 
              type="file" 
              ref={macInputRef}
              className="hidden" 
              onChange={(e) => handleFileChange(e, 'mac')}
            />
            <div 
              onClick={() => macInputRef.current?.click()}
              className={cn(
                "border-2 border-dashed border-border hover:border-primary/50 transition-colors rounded-sm p-4 flex flex-col items-center justify-center gap-2 cursor-pointer bg-black/10 group h-24",
                macFile && "border-primary/50 bg-primary/5"
              )}
            >
              {macFile ? (
                <>
                  <CheckCircle2 className="w-6 h-6 text-primary" />
                  <span className="text-xs text-primary font-medium truncate max-w-full px-2">{macFile}</span>
                </>
              ) : (
                <>
                  <FileText className="w-6 h-6 text-muted-foreground group-hover:text-primary transition-colors" />
                  <span className="text-xs text-muted-foreground text-center">Drop MACs.txt</span>
                </>
              )}
            </div>
          </div>
          
          <div className="space-y-2">
            <Label className="text-xs uppercase tracking-wider text-muted-foreground">Proxies</Label>
            <input 
              type="file" 
              ref={proxyInputRef}
              className="hidden"
              onChange={(e) => handleFileChange(e, 'proxy')}
            />
            <div 
              onClick={() => proxyInputRef.current?.click()}
              className={cn(
                "border-2 border-dashed border-border hover:border-primary/50 transition-colors rounded-sm p-4 flex flex-col items-center justify-center gap-2 cursor-pointer bg-black/10 group h-24",
                proxyFile && "border-primary/50 bg-primary/5"
              )}
            >
              {proxyFile ? (
                <>
                  <CheckCircle2 className="w-6 h-6 text-primary" />
                  <span className="text-xs text-primary font-medium truncate max-w-full px-2">{proxyFile}</span>
                </>
              ) : (
                <>
                  <Upload className="w-6 h-6 text-muted-foreground group-hover:text-primary transition-colors" />
                  <span className="text-xs text-muted-foreground text-center">Drop Proxies.txt</span>
                </>
              )}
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
                <Globe className={cn("w-4 h-4", attackMode ? "text-secondary" : "text-muted-foreground")} />
                <Label className="text-sm font-medium">Proxy Rotation</Label>
              </div>
              <p className="text-xs text-muted-foreground pl-6">Use proxies for brute force</p>
            </div>
            <Switch />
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