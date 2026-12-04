export type Security = {
  symbol: string;
  bid: number;
  ask: number;
  quantity: number;
  sector: string;
};
 
export type SectorSummary = {
  sector: string;
  totalQuantity: number;
  totalNotional: number;
};