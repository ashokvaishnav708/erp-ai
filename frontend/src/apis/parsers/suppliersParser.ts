import { Parser } from "./parser";

export type Supplier = {
  id: number;
  name: string;
  iban?: string;
  vat?: string;
};

export class SuppliersParser extends Parser<Supplier, Supplier> {
  getParsedData(): ({ id: number } & Supplier)[] {
    return this.getAPIData().map(({ id, name, iban, vat }) => {
      return {
        id,
        name,
        iban,
        vat,
      };
    });
  }
}
