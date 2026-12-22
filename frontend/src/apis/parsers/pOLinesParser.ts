export type POLineFromServer = {
  id: number;
  po_number: string;
  sku: string;
  qty: number;
  qty_received: number;
  qty_invoiced: number;
  unit_price: number;
};

export type POLine = {
  id: number;
  pONumber: string;
  sku: string;
  quantity: number;
  quantityReceived: number;
  quantityInvoiced: number;
  unitPrice: number;
};

export function getPOLinesParsed(
  pOLineFromServer: POLineFromServer[],
): POLine[] {
  return pOLineFromServer.map<POLine>(
    ({ id, po_number, sku, qty, qty_invoiced, qty_received, unit_price }) => {
      return {
        id,
        sku,
        pONumber: po_number,
        quantity: qty,
        quantityInvoiced: qty_invoiced,
        quantityReceived: qty_received,
        unitPrice: unit_price,
      };
    },
  );
}
