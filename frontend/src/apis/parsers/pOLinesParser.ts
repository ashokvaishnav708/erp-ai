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
  return pOLineFromServer.map<POLine>((pOLine) => {
    return {
      ...pOLine,
      pONumber: pOLine.po_number,
      quantity: pOLine.qty,
      quantityInvoiced: pOLine.qty_invoiced,
      quantityReceived: pOLine.qty_received,
      unitPrice: pOLine.unit_price,
    };
  });
}
