import { Parser } from "./parser";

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

export class PurchaseOrdersParser extends Parser<
  PurchaseOrderFromServer,
  PurchaseOrder
> {
  getParsedData(): ({ id: number } & PurchaseOrder)[] {
    return this.getAPIData().map(
      ({
        id,
        number,
        ordered_at,
        status,
        supplier,
        expected_at,
        note,
        received_at,
      }) => {
        return {
          id,
          number,
          supplier,
          status,
          orderedAt: ordered_at,
          expectedAt: expected_at,
          receivedAt: received_at,
          note,
        };
      },
    );
  }
}
