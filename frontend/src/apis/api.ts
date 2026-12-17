type Response = {
  status: string;
  data: { [x: string]: unknown };
};

export async function request(path: RequestInfo, options?: RequestInit) {
  const response = await fetch("api" + path, options);
  if (!response.ok) {
    const body = await response.json().catch(() => {});
    throw Error(
      `Error fetching URL: ${body.details} || ${response.statusText}`,
    );
  }
  return response.json() as unknown as Response;
}

export const api = {
  get: (path: RequestInfo) => request(path),
  post: (path: RequestInfo, body = {}) =>
    request(path, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
    }),
};
