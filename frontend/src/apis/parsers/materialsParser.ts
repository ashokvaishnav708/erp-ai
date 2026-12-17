import { Parser } from "./parser";

export type MaterialFromServer = {
  id: number;
  lead_time_days: number;
  name: string;
  sku: string;
  supplier_id: number;
  unit_cost: number;
};

export type Material = {
  id: number;
  leadTimeDays: number;
  name: string;
  sku: string;
  supplierId: number;
  unitCost: number;
};

export class MaterialsParser extends Parser<MaterialFromServer, Material> {
  getParsedData(): ({ id: number } & Material)[] {
    return this.getAPIData().map<Material>(
      ({ id, lead_time_days, name, sku, supplier_id, unit_cost }) => {
        return {
          id,
          leadTimeDays: lead_time_days,
          name,
          sku,
          supplierId: supplier_id,
          unitCost: unit_cost,
        };
      },
    );
  }
}
