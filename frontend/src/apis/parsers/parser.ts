type Data<T> = {
  id: number;
} & T;

export abstract class Parser<I, O> {
  private data: Data<I>[] = [];

  constructor(serverData: Data<I>[]) {
    this.data = serverData;
  }

  public getAPIData(): Data<I>[] {
    return this.data;
  }
  abstract getParsedData(): Data<O>[];
}
