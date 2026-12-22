export type PurchaseOrderFromServer = {
  id: number;
  number: string;
  supplier: string;
  status: string;
  ordered_at: string;
  expected_at?: string;
  received_at?: string;
  note?: string;
};

export type PurchaseOrder = {
  id: number;
  number: string;
  supplier: string;
  status: string;
  orderedAt: string;
  expectedAt?: string;
  receivedAt?: string;
  note?: string;
};

export function getPurchaseOrdersParsed(
  purchaseOrdersFromServer: PurchaseOrderFromServer[],
): PurchaseOrder[] {
  return purchaseOrdersFromServer.map(
    ({
      id,
      number,
      supplier,
      status,
      ordered_at,
      expected_at,
      received_at,
      note,
    }) => {
      return {
        id,
        number,
        supplier,
        status,
        note,
        orderedAt: ordered_at,
        expectedAt: expected_at,
        receivedAt: received_at,
      };
    },
  );
}
