import { motion, AnimatePresence } from 'framer-motion';
import { Card, CardContent } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import { Wifi, Lock, Shield, Calendar, Globe, Server } from 'lucide-react';
import { ScanResult } from '@/lib/mockData';
import { cn } from '@/lib/utils';

interface ResultsGridProps {
  results: ScanResult[];
}

export function ResultsGrid({ results }: ResultsGridProps) {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
      <AnimatePresence>
        {results.map((result) => (
          <motion.div
            key={result.id}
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
                      <div className="flex items-center gap-1.5 px-2 py-1 rounded-full text-[10px] font-bold border border-secondary/30 bg-secondary/5 text-secondary">
                        <Shield className="w-3 h-3" />
                        PROXY
                      </div>
                    )}
                  </div>
                  <span className="text-[10px] text-muted-foreground font-display uppercase">{result.type}</span>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </AnimatePresence>
    </div>
  );
}