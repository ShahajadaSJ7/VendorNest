export function getToken() {
  return localStorage.getItem("vendornest_token") || "";
}

export function setSession(token, user) {
  localStorage.setItem("vendornest_token", token);
  localStorage.setItem("vendornest_user", JSON.stringify(user));
}

export function clearSession() {
  localStorage.removeItem("vendornest_token");
  localStorage.removeItem("vendornest_user");
}

export function storedUser() {
  try {
    return JSON.parse(localStorage.getItem("vendornest_user") || "null");
  } catch {
    return null;
  }
}

export async function api(path, options = {}) {
  const headers = {};
  if (options.body !== undefined) headers["Content-Type"] = "application/json";
  const token = getToken();
  if (token) headers.Authorization = `Token ${token}`;
  const response = await fetch(path, {
    method: options.method || "GET",
    headers,
    body: options.body !== undefined ? JSON.stringify(options.body) : undefined,
  });
  const text = await response.text();
  let data = null;
  if (text) {
    try {
      data = JSON.parse(text);
    } catch {
      data = { message: text };
    }
  }
  if (!response.ok) {
    const error = new Error(data?.message || "Something went wrong.");
    error.status = response.status;
    error.data = data;
    throw error;
  }
  return data;
}

export async function download(path, filename) {
  const response = await fetch(path, {
    headers: { Authorization: `Token ${getToken()}` },
  });
  if (!response.ok) throw new Error("Could not download the file.");
  const blob = await response.blob();
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  URL.revokeObjectURL(url);
}
