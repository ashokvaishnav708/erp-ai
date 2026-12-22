export * from "./materialsParser";
export * from "./pOLinesParser";
export * from "./purchaseOrdersParser";

export type Supplier = {
  id: number;
  name: string;
  iban?: string;
  vat?: string;
};
