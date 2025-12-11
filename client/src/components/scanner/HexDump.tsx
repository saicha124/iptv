import { useEffect, useState } from 'react';

export function HexDump() {
  const [lines, setLines] = useState<string[]>([]);

  useEffect(() => {
    const generateLine = () => {
      const offset = Math.floor(Math.random() * 65535).toString(16).padStart(4, '0').toUpperCase();
      const bytes = Array.from({ length: 8 }, () => 
        Math.floor(Math.random() * 255).toString(16).padStart(2, '0').toUpperCase()
      ).join(' ');
      const ascii = Array.from({ length: 8 }, () => {
        const char = Math.floor(Math.random() * 94) + 32; // Printable ASCII
        return String.fromCharCode(char);
      }).join('').replace(/</g, '&lt;');
      return `<span class="text-muted-foreground">${offset}</span>  <span class="text-primary/70">${bytes}</span>  <span class="text-secondary/70">${ascii}</span>`;
    };

    const interval = setInterval(() => {
      setLines(prev => {
        const newLines = [...prev, generateLine()];
        if (newLines.length > 15) newLines.shift();
        return newLines;
      });
    }, 150);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="font-mono text-[10px] leading-4 opacity-50 select-none overflow-hidden h-full pointer-events-none">
      {lines.map((line, i) => (
        <div key={i} dangerouslySetInnerHTML={{ __html: line }} />
      ))}
    </div>
  );
}