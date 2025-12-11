import { motion, AnimatePresence } from 'framer-motion';
import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Wifi, Lock, Shield, Calendar, Globe, Server, Tv, Clock, FileType } from 'lucide-react';
import { ScanResult } from '@/lib/mockData';
import { cn } from '@/lib/utils';
import {
  Collapsible,
  CollapsibleContent,
  CollapsibleTrigger,
} from "@/components/ui/collapsible"
import { useState } from 'react';
import { Button } from '@/components/ui/button';
import { ChevronDown } from 'lucide-react';

interface ResultsGridProps {
  results: ScanResult[];
}

function ResultCard({ result }: { result: ScanResult }) {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <motion.div
      initial={{ opacity: 0, y: 20, scale: 0.95 }}
      animate={{ opacity: 1, y: 0, scale: 1 }}
      exit={{ opacity: 0, scale: 0.9 }}
      transition={{ duration: 0.2 }}
    >
      <Card className={cn(
        "border-l-4 bg-card/80 backdrop-blur-sm overflow-hidden relative group hover:box-glow transition-all duration-300",
        result.status === 'active' ? "border-l-primary border-border" : "border-l-destructive border-border"
      )}>
        {/* Background Matrix Rain Effect (Simplified) */}
        <div className="absolute inset-0 bg-gradient-to-br from-transparent via-transparent to-primary/5 opacity-0 group-hover:opacity-100 transition-opacity" />
        
        <CardContent className="p-4 space-y-4 relative z-10">
          <div className="flex justify-between items-start">
            <div className="space-y-1">
              <div className="flex items-center gap-2">
                <Wifi className={cn("w-4 h-4", result.status === 'active' ? "text-primary" : "text-destructive")} />
                <span className="font-mono font-bold text-lg tracking-tight">{result.mac}</span>
              </div>
              <div className="text-xs text-muted-foreground truncate max-w-[200px] flex items-center gap-1">
                <Server className="w-3 h-3" />
                {result.portal}
              </div>
            </div>
            <Badge 
              variant="outline" 
              className={cn(
                "uppercase text-[10px] tracking-widest",
                result.status === 'active' 
                  ? "border-primary/50 text-primary bg-primary/10" 
                  : "border-destructive/50 text-destructive bg-destructive/10"
              )}
            >
              {result.status}
            </Badge>
          </div>

          <div className="grid grid-cols-2 gap-2 text-xs font-mono">
            <div className="flex items-center gap-2 text-muted-foreground bg-black/20 p-2 rounded-sm">
              <Calendar className="w-3 h-3 text-secondary" />
              <span className={cn(result.status === 'expired' && "text-destructive")}>{result.expiry}</span>
            </div>
            <div className="flex items-center gap-2 text-muted-foreground bg-black/20 p-2 rounded-sm">
              <Globe className="w-3 h-3 text-info" />
              <span>{result.country}</span>
            </div>
          </div>

          <Collapsible open={isOpen} onOpenChange={setIsOpen} className="space-y-2">
            <CollapsibleContent className="space-y-2 text-xs font-mono">
              <div className="bg-black/40 rounded-sm p-3 space-y-2 border border-border/50">
                <div className="flex items-center justify-between text-muted-foreground">
                  <span className="flex items-center gap-2">
                    <Tv className="w-3 h-3 text-primary" /> Stalker Ver:
                  </span>
                  <span className="text-foreground">{result.stalkerDetails?.version || 'Unknown'}</span>
                </div>
                <div className="flex items-center justify-between text-muted-foreground">
                  <span className="flex items-center gap-2">
                    <Clock className="w-3 h-3 text-warning" /> Timezone:
                  </span>
                  <span className="text-foreground">{result.stalkerDetails?.timezone || 'Unknown'}</span>
                </div>
                <div className="flex items-center justify-between text-muted-foreground">
                  <span className="flex items-center gap-2">
                    <FileType className="w-3 h-3 text-info" /> Formats:
                  </span>
                  <span className="text-foreground">{result.stalkerDetails?.formats.join(', ') || 'N/A'}</span>
                </div>
              </div>
            </CollapsibleContent>
            
            <div className="flex items-center justify-between pt-2 border-t border-border/50">
              <div className="flex items-center gap-2">
                <div className={cn(
                  "flex items-center gap-1.5 px-2 py-1 rounded-full text-[10px] font-bold border",
                  result.vpn 
                    ? "border-primary/30 bg-primary/5 text-primary" 
                    : "border-warning/30 bg-warning/5 text-warning"
                )}>
                  <Lock className="w-3 h-3" />
                  {result.vpn ? "VPN LOCKED" : "NO VPN"}
                </div>
                {result.proxy && (
                  <div className={cn(
                    "flex items-center gap-1.5 px-2 py-1 rounded-full text-[10px] font-bold border",
                    result.proxyType?.includes('SOCKS') 
                      ? "border-purple-500/30 bg-purple-500/5 text-purple-400"
                      : "border-blue-500/30 bg-blue-500/5 text-blue-400"
                  )}>
                    <Shield className="w-3 h-3" />
                    {result.proxyType || 'PROXY'}
                  </div>
                )}
              </div>
              
              <CollapsibleTrigger asChild>
                <Button variant="ghost" size="sm" className="h-6 w-6 p-0 hover:bg-primary/20">
                  <ChevronDown className={cn("w-4 h-4 transition-transform", isOpen && "rotate-180")} />
                </Button>
              </CollapsibleTrigger>
            </div>
          </Collapsible>
        </CardContent>
      </Card>
    </motion.div>
  );
}

export function ResultsGrid({ results }: ResultsGridProps) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <AnimatePresence>
        {results.map((result) => (
          <ResultCard key={result.id} result={result} />
        ))}
      </AnimatePresence>
    </div>
  );
}