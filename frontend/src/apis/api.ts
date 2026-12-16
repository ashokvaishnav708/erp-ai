export async function request<T>(path: RequestInfo, options?: RequestInit) {
    const response = await fetch('api' + path, options);
    if (!response.ok) {
        const body = await response.json().catch(() => {});
        throw Error(`Error fetching URL: ${body.details} || ${response.statusText}`);
    }
    return response.json() as unknown as T;
}

export const api = {
    get: <T>(path: RequestInfo) => request<T>(path),
    post: <T>(path: RequestInfo, body =  {}) => request<T>(path, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) }),
}