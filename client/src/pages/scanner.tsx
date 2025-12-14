import { useState } from "react";
import { useQuery, useMutation } from "@tanstack/react-query";
import { queryClient, apiRequest } from "@/lib/queryClient";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Textarea } from "@/components/ui/textarea";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { Badge } from "@/components/ui/badge";
import { useToast } from "@/hooks/use-toast";
import { Play, Trash2, FileText, Settings } from "lucide-react";
import type { ScanConfig, ScanResult } from "@shared/schema";

export default function ScannerPage() {
  const { toast } = useToast();
  const [activeTab, setActiveTab] = useState<"config" | "results">("config");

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
    mutationFn: async ({ configId, comboData }: { configId: string; comboData: string }) => {
      return apiRequest("/api/scan/start", "POST", { configId, comboData });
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

  const handleSaveConfig = () => {
    if (!formData.name || !formData.panel || !formData.comboFile) {
      toast({ title: "Please fill in all required fields", variant: "destructive" });
      return;
    }
    createConfigMutation.mutate(formData);
  };

  const handleStartScan = (config: ScanConfig) => {
    if (!comboData.trim()) {
      toast({ title: "Please enter MAC addresses", variant: "destructive" });
      return;
    }
    startScanMutation.mutate({ configId: config.id, comboData });
  };

  const portalTypes = [
    "portal.php",
    "stalker_portal/server/load.php",
    "player_api.php",
    "server/load.php",
  ];

  const proxyTypes = [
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
                  <Label htmlFor="portalType">Portal Type</Label>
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
                      {proxyTypes.map((type) => (
                        <SelectItem key={type.value} value={type.value}>
                          {type.label}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>

                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <Label htmlFor="expirationDays">Expiration Days</Label>
                    <Input
                      id="expirationDays"
                      type="number"
                      value={formData.expirationDays}
                      onChange={(e) => setFormData({ ...formData, expirationDays: e.target.value })}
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

                <div>
                  <Label htmlFor="comboFile">Combo File Name *</Label>
                  <Input
                    id="comboFile"
                    value={formData.comboFile}
                    onChange={(e) => setFormData({ ...formData, comboFile: e.target.value })}
                    placeholder="combo.txt"
                    data-testid="input-combo-file"
                  />
                </div>

                <div>
                  <Label htmlFor="proxyFile">Proxy File Name (Optional)</Label>
                  <Input
                    id="proxyFile"
                    value={formData.proxyFile}
                    onChange={(e) => setFormData({ ...formData, proxyFile: e.target.value })}
                    placeholder="proxy.txt"
                    data-testid="input-proxy-file"
                  />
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
                            <span>•</span>
                            <span>Exp: {config.expirationDays}d</span>
                          </div>
                        </div>
                      </Card>
                    ))
                  )}
                </CardContent>
              </Card>

              <Card data-testid="card-mac-input">
                <CardHeader>
                  <CardTitle>MAC Addresses</CardTitle>
                  <CardDescription>Enter MAC addresses (one per line)</CardDescription>
                </CardHeader>
                <CardContent>
                  <Textarea
                    value={comboData}
                    onChange={(e) => setComboData(e.target.value)}
                    placeholder="00:1A:79:XX:XX:XX&#10;00:1B:79:XX:XX:XX&#10;00:1C:19:XX:XX:XX"
                    className="min-h-[200px] font-mono text-sm"
                    data-testid="textarea-mac-addresses"
                  />
                  <div className="mt-4 flex gap-2 flex-wrap">
                    {configs.map((config) => (
                      <Button
                        key={config.id}
                        onClick={() => handleStartScan(config)}
                        disabled={startScanMutation.isPending}
                        size="sm"
                        data-testid={`button-start-scan-${config.id}`}
                      >
                        <Play className="w-3 h-3 mr-1" />
                        Scan with {config.name}
                      </Button>
                    ))}
                  </div>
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
