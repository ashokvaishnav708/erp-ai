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
  return purchaseOrdersFromServer.map((purchaseOrder) => {
    return {
      ...purchaseOrder,
      orderedAt: purchaseOrder.ordered_at,
      expectedAt: purchaseOrder.expected_at,
      receivedAt: purchaseOrder.received_at,
    };
  });
}
