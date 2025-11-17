const API_BASE_URL = import.meta.env.VITE_API_URL;

export async function fetchSites({ page = 1, perPage = 20, search = "", city = "", province , tags = [] } = {}) {

  if (!API_BASE_URL) {
    console.error("⚠️ VITE_API_URL no está definido en .env");
    throw new Error("API base URL not configured");
  }

  const url = new URL("sites", API_BASE_URL);

  url.searchParams.set("page", page);
  url.searchParams.set("per_page", perPage);

  if (search){
    url.searchParams.set("search", search)
  }

  if (city){
    url.searchParams.set("city", city);
  }

  if (province){
    url.searchParams.set("province", province)
  }

  if (Array.isArray(tags) && tags.length > 0) {
    tags.forEach((tag) => {
      url.searchParams.append("tags", tag);
    });
  }

  const response = await fetch(url.toString());

  if (!response.ok) {
    throw new Error(`Error al obtener sitios: ${response.status}`);
  }

  return await response.json();
}
