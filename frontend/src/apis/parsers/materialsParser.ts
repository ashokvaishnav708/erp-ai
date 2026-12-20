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

export function getMaterialsParsed(
  materialsFromServer: MaterialFromServer[],
): Material[] {
  return materialsFromServer.map<Material>(
    ({ id, name, sku, supplier_id, unit_cost, lead_time_days }) => {
      return {
        id,
        name,
        sku,
        leadTimeDays: lead_time_days,
        supplierId: supplier_id,
        unitCost: unit_cost,
      };
    },
  );
}
