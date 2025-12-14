import { useState, useRef } from "react";
import { useQuery, useMutation } from "@tanstack/react-query";
import { queryClient, apiRequest } from "@/lib/queryClient";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import { Switch } from "@/components/ui/switch";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Badge } from "@/components/ui/badge";
import { useToast } from "@/hooks/use-toast";
import { Play, Trash2, FileText, Settings, Upload, Download } from "lucide-react";
import type { ScanConfig, ScanResult } from "@shared/schema";

export default function ScannerPage() {
  const { toast } = useToast();
  const [activeTab, setActiveTab] = useState<"config" | "results">("config");
  const comboFileRef = useRef<HTMLInputElement>(null);
  const proxyFileRef = useRef<HTMLInputElement>(null);

  const [formData, setFormData] = useState({
    name: "",
    panel: "",
    portalType: "portal.php",
    proxyType: "4",
    expirationDays: "0",
    delay: "0.5",
    hitFileDetails: "2",
    comboFile: "",
    proxyFile: "",
  });

  const [comboData, setComboData] = useState("");
  const [proxyData, setProxyData] = useState("");
  const [useProxy, setUseProxy] = useState(false);

  const { data: configs = [] } = useQuery<ScanConfig[]>({
    queryKey: ["/api/configs"],
  });

  const { data: results = [] } = useQuery<ScanResult[]>({
    queryKey: ["/api/results"],
    refetchInterval: 2000,
  });

  const createConfigMutation = useMutation({
    mutationFn: async (data: typeof formData) => {
      return apiRequest("/api/configs", "POST", data);
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["/api/configs"] });
      toast({ title: "Configuration saved" });
      setFormData({
        name: "",
        panel: "",
        portalType: "portal.php",
        proxyType: "4",
        expirationDays: "0",
        delay: "0.5",
        hitFileDetails: "2",
        comboFile: "",
        proxyFile: "",
      });
    },
  });

  const startScanMutation = useMutation({
    mutationFn: async ({ configId, comboData, proxyData, useProxy }: { configId: string; comboData: string; proxyData: string; useProxy: boolean }) => {
      return apiRequest("/api/scan/start", "POST", { configId, comboData, proxyData, useProxy });
    },
    onSuccess: () => {
      toast({ title: "Scan started" });
      setActiveTab("results");
      queryClient.invalidateQueries({ queryKey: ["/api/results"] });
    },
  });

  const clearResultsMutation = useMutation({
    mutationFn: async () => {
      return apiRequest("/api/results", "DELETE");
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["/api/results"] });
      toast({ title: "Results cleared" });
    },
  });

  const handleComboFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (event) => {
        const text = event.target?.result as string;
        setComboData(text);
        setFormData({ ...formData, comboFile: file.name });
        toast({ title: `Loaded ${text.split('\n').filter(l => l.trim()).length} MAC addresses from ${file.name}` });
      };
      reader.readAsText(file);
    }
  };

  const handleProxyFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (event) => {
        const text = event.target?.result as string;
        setProxyData(text);
        setFormData({ ...formData, proxyFile: file.name });
        toast({ title: `Loaded ${text.split('\n').filter(l => l.trim()).length} proxies from ${file.name}` });
      };
      reader.readAsText(file);
    }
  };

  const handleSaveConfig = () => {
    if (!formData.name || !formData.panel) {
      toast({ title: "Please fill in name and panel URL", variant: "destructive" });
      return;
    }
    createConfigMutation.mutate(formData);
  };

  const handleStartScan = (config: ScanConfig) => {
    if (!comboData.trim()) {
      toast({ title: "Please load or enter MAC addresses", variant: "destructive" });
      return;
    }
    if (useProxy && !proxyData.trim()) {
      toast({ title: "Proxies enabled but no proxy file loaded", variant: "destructive" });
      return;
    }
    startScanMutation.mutate({ configId: config.id, comboData, proxyData, useProxy });
  };

  const exportResults = () => {
    if (results.length === 0) {
      toast({ title: "No results to export", variant: "destructive" });
      return;
    }

    const hitFileDetails = formData.hitFileDetails;
    let content = "";

    results.forEach((result) => {
      content += `\n╭─Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3\n`;
      content += `├⍟Portal: http://${result.panel}/c/\n`;
      content += `├⍟MAC: ${result.mac}\n`;
      content += `├⍟Status: ${result.macStatus}\n`;
      content += `├⍟Exp: ${result.expirationDate || 'N/A'}\n`;
      content += `├⍟Region: ${result.region || 'N/A'} ${result.countryCode || ''}\n`;
      content += `├⍟VPN: ${result.vpnStatus || 'N/A'}\n`;

      if (hitFileDetails === "1" || hitFileDetails === "2") {
        content += `├⍟Channels: ${result.channelsCount || '0'}\n`;
        content += `├⍟Films: ${result.filmsCount || '0'}\n`;
        content += `├⍟Series: ${result.seriesCount || '0'}\n`;
      }

      if (hitFileDetails === "2") {
        content += `├⍟M3U: ${result.m3uUrl || 'N/A'}\n`;
        content += `├⍟Player API: ${result.playerApiUrl || 'N/A'}\n`;
        if (result.fullDetails && typeof result.fullDetails === 'object') {
          const details = result.fullDetails as Record<string, string>;
          content += `├⍟Login: ${details.login || 'N/A'}\n`;
          content += `├⍟Password: ${details.password || 'N/A'}\n`;
          content += `├⍟Tariff: ${details.tariffPlan || 'N/A'}\n`;
        }
      }

      content += `╰─⍟Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3\n`;
      content += `\n${'='.repeat(50)}\n`;
    });

    const blob = new Blob([content], { type: 'text/plain' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `hits_${new Date().toISOString().split('T')[0]}.txt`;
    a.click();
    URL.revokeObjectURL(url);
    toast({ title: `Exported ${results.length} results` });
  };

  const portalTypes = [
    "portal.php",
    "stalker_portal/server/load.php",
    "stalker_portal/server/load.php - old",
    "stalker_portal/server/load.php - httpS",
    "player_api.php",
    "server/load.php",
    "server/load.php - Real Blue",
    "portal.php - No Ban",
    "portal.php - Real Blue",
    "portalstb",
  ];

  const proxyTypes = [
    { value: "0", label: "No Proxy" },
    { value: "1", label: "ipVanish" },
    { value: "2", label: "Socks4" },
    { value: "3", label: "Socks5" },
    { value: "4", label: "Http/Https" },
  ];

  const hitFileDetailsOptions = [
    { value: "0", label: "Connection Only" },
    { value: "1", label: "Connection and Channels" },
    { value: "2", label: "All Details" },
  ];

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900 p-4">
      <div className="max-w-7xl mx-auto space-y-4">
        <div className="text-center py-6">
          <h1 className="text-4xl font-bold text-white mb-2">
            Papy Gogo GEO METHOD💫Ultima ᴾᴿᴱᴹᴵᵁᴹ v3
          </h1>
          <p className="text-purple-200">IPTV Scanner & Checker</p>
        </div>

        <div className="flex gap-2 mb-4 flex-wrap">
          <Button
            variant={activeTab === "config" ? "default" : "outline"}
            onClick={() => setActiveTab("config")}
            data-testid="button-config-tab"
          >
            <Settings className="w-4 h-4 mr-2" />
            Configuration
          </Button>
          <Button
            variant={activeTab === "results" ? "default" : "outline"}
            onClick={() => setActiveTab("results")}
            data-testid="button-results-tab"
          >
            <FileText className="w-4 h-4 mr-2" />
            Results ({results.length})
          </Button>
        </div>

        {activeTab === "config" && (
          <div className="grid md:grid-cols-2 gap-4">
            <Card data-testid="card-new-config">
              <CardHeader>
                <CardTitle>New Scan Configuration</CardTitle>
                <CardDescription>Set up your IPTV scanning parameters</CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div>
                  <Label htmlFor="name">Configuration Name *</Label>
                  <Input
                    id="name"
                    value={formData.name}
                    onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                    placeholder="My Scan Config"
                    data-testid="input-config-name"
                  />
                </div>

                <div>
                  <Label htmlFor="panel">Panel URL *</Label>
                  <Input
                    id="panel"
                    value={formData.panel}
                    onChange={(e) => setFormData({ ...formData, panel: e.target.value })}
                    placeholder="example.com or 192.168.1.1:8080"
                    data-testid="input-panel-url"
                  />
                </div>

                <div>
                  <Label htmlFor="portalType">Portal Type (Scan Type)</Label>
                  <Select
                    value={formData.portalType}
                    onValueChange={(value) => setFormData({ ...formData, portalType: value })}
                  >
                    <SelectTrigger data-testid="select-portal-type">
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      {portalTypes.map((type) => (
                        <SelectItem key={type} value={type}>
                          {type}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>

                <div className="flex items-center justify-between p-3 bg-muted/50 rounded-md">
                  <div>
                    <Label>Use Proxies</Label>
                    <p className="text-xs text-muted-foreground">Enable to use proxy servers</p>
                  </div>
                  <Switch
                    checked={useProxy}
                    onCheckedChange={setUseProxy}
                    data-testid="switch-use-proxy"
                  />
                </div>

                {useProxy && (
                  <div>
                    <Label htmlFor="proxyType">Proxy Type</Label>
                    <Select
                      value={formData.proxyType}
                      onValueChange={(value) => setFormData({ ...formData, proxyType: value })}
                    >
                      <SelectTrigger data-testid="select-proxy-type">
                        <SelectValue />
                      </SelectTrigger>
                      <SelectContent>
                        {proxyTypes.filter(t => t.value !== "0").map((type) => (
                          <SelectItem key={type.value} value={type.value}>
                            {type.label}
                          </SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                  </div>
                )}

                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <Label htmlFor="expirationDays">Expiration (days)</Label>
                    <Input
                      id="expirationDays"
                      type="number"
                      value={formData.expirationDays}
                      onChange={(e) => setFormData({ ...formData, expirationDays: e.target.value })}
                      placeholder="0 = all"
                      data-testid="input-expiration-days"
                    />
                  </div>

                  <div>
                    <Label htmlFor="delay">Delay (seconds)</Label>
                    <Input
                      id="delay"
                      value={formData.delay}
                      onChange={(e) => setFormData({ ...formData, delay: e.target.value })}
                      placeholder="0.5"
                      data-testid="input-delay"
                    />
                  </div>
                </div>

                <div>
                  <Label htmlFor="hitFileDetails">Hit File Details</Label>
                  <Select
                    value={formData.hitFileDetails}
                    onValueChange={(value) => setFormData({ ...formData, hitFileDetails: value })}
                  >
                    <SelectTrigger data-testid="select-hit-details">
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      {hitFileDetailsOptions.map((option) => (
                        <SelectItem key={option.value} value={option.value}>
                          {option.label}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>

                <Button 
                  onClick={handleSaveConfig} 
                  className="w-full"
                  disabled={createConfigMutation.isPending}
                  data-testid="button-save-config"
                >
                  {createConfigMutation.isPending ? "Saving..." : "Save Configuration"}
                </Button>
              </CardContent>
            </Card>

            <div className="space-y-4">
              <Card data-testid="card-file-upload">
                <CardHeader>
                  <CardTitle>File Upload</CardTitle>
                  <CardDescription>Upload combo and proxy files</CardDescription>
                </CardHeader>
                <CardContent className="space-y-4">
                  <div>
                    <Label>Combo File (MAC Addresses)</Label>
                    <input
                      type="file"
                      ref={comboFileRef}
                      onChange={handleComboFileUpload}
                      accept=".txt,.csv"
                      className="hidden"
                      data-testid="input-combo-file-upload"
                    />
                    <div className="flex gap-2 mt-1">
                      <Button
                        variant="outline"
                        onClick={() => comboFileRef.current?.click()}
                        className="flex-1"
                        data-testid="button-upload-combo"
                      >
                        <Upload className="w-4 h-4 mr-2" />
                        {formData.comboFile || "Upload Combo File"}
                      </Button>
                    </div>
                    {comboData && (
                      <p className="text-xs text-muted-foreground mt-1">
                        {comboData.split('\n').filter(l => l.trim()).length} MAC addresses loaded
                      </p>
                    )}
                  </div>

                  {useProxy && (
                    <div>
                      <Label>Proxy File</Label>
                      <input
                        type="file"
                        ref={proxyFileRef}
                        onChange={handleProxyFileUpload}
                        accept=".txt,.csv"
                        className="hidden"
                        data-testid="input-proxy-file-upload"
                      />
                      <div className="flex gap-2 mt-1">
                        <Button
                          variant="outline"
                          onClick={() => proxyFileRef.current?.click()}
                          className="flex-1"
                          data-testid="button-upload-proxy"
                        >
                          <Upload className="w-4 h-4 mr-2" />
                          {formData.proxyFile || "Upload Proxy File"}
                        </Button>
                      </div>
                      {proxyData && (
                        <p className="text-xs text-muted-foreground mt-1">
                          {proxyData.split('\n').filter(l => l.trim()).length} proxies loaded
                        </p>
                      )}
                    </div>
                  )}

                  <div>
                    <Label>Or Paste MAC Addresses</Label>
                    <Textarea
                      value={comboData}
                      onChange={(e) => setComboData(e.target.value)}
                      placeholder="00:1A:79:XX:XX:XX&#10;00:1B:79:XX:XX:XX&#10;00:1C:19:XX:XX:XX"
                      className="min-h-[120px] font-mono text-sm mt-1"
                      data-testid="textarea-mac-addresses"
                    />
                  </div>
                </CardContent>
              </Card>

              <Card data-testid="card-saved-configs">
                <CardHeader>
                  <CardTitle>Saved Configurations</CardTitle>
                  <CardDescription>Select a config to start scanning</CardDescription>
                </CardHeader>
                <CardContent className="space-y-3">
                  {configs.length === 0 ? (
                    <p className="text-sm text-muted-foreground text-center py-4">
                      No configurations saved yet
                    </p>
                  ) : (
                    configs.map((config) => (
                      <Card key={config.id} className="p-4" data-testid={`card-config-${config.id}`}>
                        <div className="space-y-2">
                          <div className="flex items-center justify-between flex-wrap gap-2">
                            <h3 className="font-semibold">{config.name}</h3>
                            <Badge variant="outline">{config.portalType}</Badge>
                          </div>
                          <p className="text-sm text-muted-foreground">{config.panel}</p>
                          <div className="flex gap-2 text-xs text-muted-foreground flex-wrap">
                            <span>Delay: {config.delay}s</span>
                            <span>Exp: {config.expirationDays}d</span>
                          </div>
                          <Button
                            onClick={() => handleStartScan(config)}
                            disabled={startScanMutation.isPending}
                            size="sm"
                            className="w-full mt-2"
                            data-testid={`button-start-scan-${config.id}`}
                          >
                            <Play className="w-3 h-3 mr-1" />
                            Start Scan
                          </Button>
                        </div>
                      </Card>
                    ))
                  )}
                </CardContent>
              </Card>
            </div>
          </div>
        )}

        {activeTab === "results" && (
          <Card data-testid="card-results">
            <CardHeader>
              <div className="flex items-center justify-between flex-wrap gap-2">
                <div>
                  <CardTitle>Scan Results</CardTitle>
                  <CardDescription>Total: {results.length} results</CardDescription>
                </div>
                <div className="flex gap-2 flex-wrap">
                  <Button
                    variant="outline"
                    size="sm"
                    onClick={exportResults}
                    data-testid="button-export-results"
                  >
                    <Download className="w-4 h-4 mr-2" />
                    Export to File
                  </Button>
                  <Button
                    variant="destructive"
                    size="sm"
                    onClick={() => clearResultsMutation.mutate()}
                    disabled={clearResultsMutation.isPending}
                    data-testid="button-clear-results"
                  >
                    <Trash2 className="w-4 h-4 mr-2" />
                    Clear All
                  </Button>
                </div>
              </div>
            </CardHeader>
            <CardContent>
              <div className="space-y-3 max-h-[600px] overflow-y-auto">
                {results.length === 0 ? (
                  <p className="text-sm text-muted-foreground text-center py-8">
                    No results yet. Start a scan to see results here.
                  </p>
                ) : (
                  results.map((result) => (
                    <Card key={result.id} className="p-4" data-testid={`card-result-${result.id}`}>
                      <div className="space-y-2">
                        <div className="flex items-center justify-between flex-wrap gap-2">
                          <code className="text-sm font-mono font-semibold">{result.mac}</code>
                          <div className="flex gap-2 flex-wrap">
                            <Badge 
                              variant={result.macStatus === "ACTIVE" ? "default" : "destructive"}
                              data-testid={`badge-status-${result.id}`}
                            >
                              {result.macStatus}
                            </Badge>
                            {result.region && (
                              <Badge variant="outline" data-testid={`badge-region-${result.id}`}>
                                {result.region}
                              </Badge>
                            )}
                            {result.vpnStatus && (
                              <Badge 
                                variant={result.vpnStatus.includes("NO") ? "default" : "secondary"}
                                data-testid={`badge-vpn-${result.id}`}
                              >
                                {result.vpnStatus}
                              </Badge>
                            )}
                          </div>
                        </div>

                        <div className="grid grid-cols-2 md:grid-cols-4 gap-2 text-xs text-muted-foreground">
                          <div>
                            <span className="font-semibold">Panel:</span> {result.panel}
                          </div>
                          <div>
                            <span className="font-semibold">Portal:</span> {result.portalType}
                          </div>
                          {result.channelsCount && (
                            <div>
                              <span className="font-semibold">Channels:</span> {result.channelsCount}
                            </div>
                          )}
                          {result.filmsCount && (
                            <div>
                              <span className="font-semibold">Films:</span> {result.filmsCount}
                            </div>
                          )}
                          {result.seriesCount && (
                            <div>
                              <span className="font-semibold">Series:</span> {result.seriesCount}
                            </div>
                          )}
                          {result.expirationDate && (
                            <div>
                              <span className="font-semibold">Expires:</span>{" "}
                              {new Date(result.expirationDate).toLocaleDateString()}
                            </div>
                          )}
                        </div>

                        {result.m3uUrl && (
                          <div className="text-xs break-all">
                            <span className="font-semibold">M3U:</span>{" "}
                            <code className="bg-muted px-1 rounded">{result.m3uUrl}</code>
                          </div>
                        )}
                      </div>
                    </Card>
                  ))
                )}
              </div>
            </CardContent>
          </Card>
        )}
      </div>
    </div>
  );
}
