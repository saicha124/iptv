import { sql } from "drizzle-orm";
import { pgTable, text, varchar, timestamp, integer, jsonb } from "drizzle-orm/pg-core";
import { createInsertSchema } from "drizzle-zod";
import { z } from "zod";

export const scanConfigs = pgTable("scan_configs", {
  id: varchar("id").primaryKey().default(sql`gen_random_uuid()`),
  name: text("name").notNull(),
  panel: text("panel").notNull(),
  portalType: text("portal_type").notNull(),
  proxyType: text("proxy_type").notNull(),
  expirationDays: integer("expiration_days").notNull().default(0),
  delay: text("delay").notNull().default("0.5"),
  hitFileDetails: text("hit_file_details").notNull().default("2"),
  comboFile: text("combo_file").notNull(),
  proxyFile: text("proxy_file"),
  createdAt: timestamp("created_at").notNull().defaultNow(),
});

export const scanResults = pgTable("scan_results", {
  id: varchar("id").primaryKey().default(sql`gen_random_uuid()`),
  configId: varchar("config_id").references(() => scanConfigs.id),
  mac: text("mac").notNull(),
  panel: text("panel").notNull(),
  portalType: text("portal_type").notNull(),
  expirationDate: text("expiration_date"),
  macStatus: text("mac_status").notNull(),
  vpnStatus: text("vpn_status"),
  region: text("region"),
  countryCode: text("country_code"),
  channelsCount: text("channels_count"),
  filmsCount: text("films_count"),
  seriesCount: text("series_count"),
  m3uUrl: text("m3u_url"),
  playerApiUrl: text("player_api_url"),
  fullDetails: jsonb("full_details"),
  createdAt: timestamp("created_at").notNull().defaultNow(),
});

export const insertScanConfigSchema = createInsertSchema(scanConfigs).omit({
  id: true,
  createdAt: true,
});

export const insertScanResultSchema = createInsertSchema(scanResults).omit({
  id: true,
  createdAt: true,
});

export type InsertScanConfig = z.infer<typeof insertScanConfigSchema>;
export type ScanConfig = typeof scanConfigs.$inferSelect;
export type InsertScanResult = z.infer<typeof insertScanResultSchema>;
export type ScanResult = typeof scanResults.$inferSelect;
