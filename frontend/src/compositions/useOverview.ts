import { ref } from "vue";
import { api } from "../apis/api";
import type {
  Material,
  Supplier,
  POLine,
  PurchaseOrder,
  PurchaseOrderFromServer,
  POLineFromServer,
  MaterialFromServer,
} from "../apis/parsers";
import {
  getMaterialsParsed,
  getPOLinesParsed,
  getPurchaseOrdersParsed,
} from "../apis/parsers";

export type Overview = {
  materials: Material[];
  suppliers: Supplier[];
  pOLines: POLine[];
  purchaseOrders: PurchaseOrder[];
  latest?: Date;
};

export function useOverview() {
  const isLoading = ref<boolean>(false);

  const overviewData = ref<Overview>({
    materials: [],
    suppliers: [],
    pOLines: [],
    purchaseOrders: [],
    latest: undefined,
  });

  async function fetchOverviewData() {
    try {
      isLoading.value = true;

      const { data } = await api.get("/overview");

      if ("materials" in data) {
        overviewData.value.materials = getMaterialsParsed(
          data.materials as MaterialFromServer[],
        );
      }
      if ("suppliers" in data) {
        overviewData.value.suppliers = data.suppliers as Supplier[];
      }
      if ("po_lines" in data) {
        overviewData.value.pOLines = getPOLinesParsed(
          data.po_lines as POLineFromServer[],
        );
      }
      if ("purchase_orders" in data) {
        overviewData.value.purchaseOrders = getPurchaseOrdersParsed(
          data.purchase_orders as PurchaseOrderFromServer[],
        );
      }
      if ("latest" in data) {
        overviewData.value.latest = new Date(data.latest as string);
      }
    } catch (err) {
      console.log("Error loading overview data: ", err);
    } finally {
      isLoading.value = false;
    }
  }

  return { isLoading, overviewData, fetchOverviewData };
}
