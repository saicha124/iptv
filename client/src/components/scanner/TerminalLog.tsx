import { useEffect, useRef } from 'react';
import { ScrollArea } from '@/components/ui/scroll-area';
import { cn } from '@/lib/utils';
import { ScanLog } from '@/lib/mockData';

interface TerminalLogProps {
  logs: ScanLog[];
}

export function TerminalLog({ logs }: TerminalLogProps) {
  const scrollRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (scrollRef.current) {
      const scrollContainer = scrollRef.current.querySelector('[data-radix-scroll-area-viewport]');
      if (scrollContainer) {
        scrollContainer.scrollTop = scrollContainer.scrollHeight;
      }
    }
  }, [logs]);

  return (
    <div className="border border-border bg-black/50 backdrop-blur-sm rounded-sm overflow-hidden h-full flex flex-col font-mono text-xs md:text-sm shadow-inner shadow-black/50">
      <div className="bg-muted/50 px-4 py-2 border-b border-border flex justify-between items-center">
        <span className="text-muted-foreground uppercase tracking-widest text-[10px]">System Log</span>
        <div className="flex gap-1.5">
          <div className="w-2 h-2 rounded-full bg-red-500/50" />
          <div className="w-2 h-2 rounded-full bg-yellow-500/50" />
          <div className="w-2 h-2 rounded-full bg-green-500/50" />
        </div>
      </div>
      <ScrollArea ref={scrollRef} className="flex-1 p-4">
        <div className="space-y-1">
          {logs.map((log) => (
            <div key={log.id} className="flex gap-3">
              <span className="text-muted-foreground/50 shrink-0 select-none">[{log.timestamp}]</span>
              <span className={cn(
                "break-all",
                log.type === 'error' && "text-red-500",
                log.type === 'warning' && "text-yellow-500",
                log.type === 'success' && "text-primary text-glow",
                log.type === 'info' && "text-blue-400",
                log.type === 'system' && "text-muted-foreground italic"
              )}>
                {log.type === 'success' && '➜ '}
                {log.type === 'error' && '✖ '}
                {log.type === 'warning' && '⚠ '}
                {log.message}
              </span>
            </div>
          ))}
          <div className="animate-pulse text-primary">_</div>
        </div>
      </ScrollArea>
    </div>
  );
}