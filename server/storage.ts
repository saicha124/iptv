import { 
  type ScanConfig, 
  type InsertScanConfig,
  type ScanResult,
  type InsertScanResult 
} from "@shared/schema";
import { randomUUID } from "crypto";

export interface IStorage {
  getScanConfig(id: string): Promise<ScanConfig | undefined>;
  getAllScanConfigs(): Promise<ScanConfig[]>;
  createScanConfig(config: InsertScanConfig): Promise<ScanConfig>;
  deleteScanConfig(id: string): Promise<boolean>;
  
  getScanResult(id: string): Promise<ScanResult | undefined>;
  getScanResultsByConfigId(configId: string): Promise<ScanResult[]>;
  getAllScanResults(): Promise<ScanResult[]>;
  createScanResult(result: InsertScanResult): Promise<ScanResult>;
  deleteScanResult(id: string): Promise<boolean>;
  clearScanResults(): Promise<void>;
}

export class MemStorage implements IStorage {
  private scanConfigs: Map<string, ScanConfig>;
  private scanResults: Map<string, ScanResult>;

  constructor() {
    this.scanConfigs = new Map();
    this.scanResults = new Map();
  }

  async getScanConfig(id: string): Promise<ScanConfig | undefined> {
    return this.scanConfigs.get(id);
  }

  async getAllScanConfigs(): Promise<ScanConfig[]> {
    return Array.from(this.scanConfigs.values());
  }

  async createScanConfig(insertConfig: InsertScanConfig): Promise<ScanConfig> {
    const id = randomUUID();
    const config: ScanConfig = { 
      ...insertConfig, 
      id,
      createdAt: new Date()
    };
    this.scanConfigs.set(id, config);
    return config;
  }

  async deleteScanConfig(id: string): Promise<boolean> {
    return this.scanConfigs.delete(id);
  }

  async getScanResult(id: string): Promise<ScanResult | undefined> {
    return this.scanResults.get(id);
  }

  async getScanResultsByConfigId(configId: string): Promise<ScanResult[]> {
    return Array.from(this.scanResults.values()).filter(
      (result) => result.configId === configId
    );
  }

  async getAllScanResults(): Promise<ScanResult[]> {
    return Array.from(this.scanResults.values());
  }

  async createScanResult(insertResult: InsertScanResult): Promise<ScanResult> {
    const id = randomUUID();
    const result: ScanResult = { 
      ...insertResult, 
      id,
      createdAt: new Date()
    };
    this.scanResults.set(id, result);
    return result;
  }

  async deleteScanResult(id: string): Promise<boolean> {
    return this.scanResults.delete(id);
  }

  async clearScanResults(): Promise<void> {
    this.scanResults.clear();
  }
}

export const storage = new MemStorage();
