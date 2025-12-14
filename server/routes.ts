import type { Express } from "express";
import { createServer, type Server } from "http";
import { storage } from "./storage";
import { insertScanConfigSchema, insertScanResultSchema } from "@shared/schema";
import { z } from "zod";

export async function registerRoutes(
  httpServer: Server,
  app: Express
): Promise<Server> {
  
  app.get("/api/configs", async (req, res) => {
    try {
      const configs = await storage.getAllScanConfigs();
      res.json(configs);
    } catch (error) {
      res.status(500).json({ error: "Failed to fetch configs" });
    }
  });

  app.get("/api/configs/:id", async (req, res) => {
    try {
      const config = await storage.getScanConfig(req.params.id);
      if (!config) {
        return res.status(404).json({ error: "Config not found" });
      }
      res.json(config);
    } catch (error) {
      res.status(500).json({ error: "Failed to fetch config" });
    }
  });

  app.post("/api/configs", async (req, res) => {
    try {
      const validated = insertScanConfigSchema.parse(req.body);
      const config = await storage.createScanConfig(validated);
      res.json(config);
    } catch (error) {
      if (error instanceof z.ZodError) {
        return res.status(400).json({ error: error.errors });
      }
      res.status(500).json({ error: "Failed to create config" });
    }
  });

  app.delete("/api/configs/:id", async (req, res) => {
    try {
      const success = await storage.deleteScanConfig(req.params.id);
      if (!success) {
        return res.status(404).json({ error: "Config not found" });
      }
      res.json({ success: true });
    } catch (error) {
      res.status(500).json({ error: "Failed to delete config" });
    }
  });

  app.get("/api/results", async (req, res) => {
    try {
      const configId = req.query.configId as string | undefined;
      const results = configId 
        ? await storage.getScanResultsByConfigId(configId)
        : await storage.getAllScanResults();
      res.json(results);
    } catch (error) {
      res.status(500).json({ error: "Failed to fetch results" });
    }
  });

  app.post("/api/results", async (req, res) => {
    try {
      const validated = insertScanResultSchema.parse(req.body);
      const result = await storage.createScanResult(validated);
      res.json(result);
    } catch (error) {
      if (error instanceof z.ZodError) {
        return res.status(400).json({ error: error.errors });
      }
      res.status(500).json({ error: "Failed to create result" });
    }
  });

  app.delete("/api/results", async (req, res) => {
    try {
      await storage.clearScanResults();
      res.json({ success: true });
    } catch (error) {
      res.status(500).json({ error: "Failed to clear results" });
    }
  });

  app.post("/api/scan/start", async (req, res) => {
    try {
      const { configId, comboData } = req.body;
      
      if (!configId || !comboData) {
        return res.status(400).json({ error: "Missing configId or comboData" });
      }

      const config = await storage.getScanConfig(configId);
      if (!config) {
        return res.status(404).json({ error: "Config not found" });
      }

      const macs = comboData.split('\n').filter((line: string) => line.trim());
      
      res.json({ 
        success: true, 
        message: `Scan started for ${macs.length} MACs`,
        totalMacs: macs.length
      });

      macs.forEach(async (mac: string, index: number) => {
        setTimeout(async () => {
          try {
            const mockResult = {
              configId: config.id,
              mac: mac.trim(),
              panel: config.panel,
              portalType: config.portalType,
              expirationDate: new Date(Date.now() + 30 * 24 * 60 * 60 * 1000).toISOString(),
              macStatus: Math.random() > 0.3 ? "ACTIVE" : "EXPIRED",
              vpnStatus: Math.random() > 0.5 ? "NO VPN" : "VPN DETECTED",
              region: ["US", "UK", "FR", "DE", "CA"][Math.floor(Math.random() * 5)],
              countryCode: ["US", "GB", "FR", "DE", "CA"][Math.floor(Math.random() * 5)],
              channelsCount: String(Math.floor(Math.random() * 500) + 100),
              filmsCount: String(Math.floor(Math.random() * 1000) + 200),
              seriesCount: String(Math.floor(Math.random() * 300) + 50),
              m3uUrl: `http://${config.panel}/get.php?username=user&password=pass&type=m3u_plus`,
              playerApiUrl: `http://${config.panel}/player_api.php`,
              fullDetails: {
                login: "user",
                password: "pass",
                tariffPlan: "Premium",
                maxOnline: "1"
              }
            };

            await storage.createScanResult(mockResult);
          } catch (error) {
            console.error(`Failed to create result for MAC ${mac}:`, error);
          }
        }, index * parseFloat(config.delay) * 1000);
      });

    } catch (error) {
      res.status(500).json({ error: "Failed to start scan" });
    }
  });

  return httpServer;
}
