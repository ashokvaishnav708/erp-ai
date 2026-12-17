import { Parser } from "./parser";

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

export class POLinesParser extends Parser<POLineFromServer, POLine> {
  getParsedData(): ({ id: number } & POLine)[] {
    return this.getAPIData().map<POLine>(
      ({ id, po_number, qty, qty_invoiced, qty_received, sku, unit_price }) => {
        return {
          id,
          pONumber: po_number,
          quantity: qty,
          sku,
          quantityInvoiced: qty_invoiced,
          quantityReceived: qty_received,
          unitPrice: unit_price,
        };
      },
    );
  }
}
