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
  return materialsFromServer.map<Material>((material) => {
    return {
      ...material,
      leadTimeDays: material.lead_time_days,
      supplierId: material.supplier_id,
      unitCost: material.unit_cost,
    };
  });
}
