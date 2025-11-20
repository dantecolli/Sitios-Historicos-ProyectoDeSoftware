<template>
  <main class="p-4 w-full">

    <!-- TÍTULO -->
    <h1 class="text-2xl font-bold mb-6">Sitios históricos</h1>

    <!-- Botón para abrir filtros en mobile -->
    <button
      v-if="!isDesktop"
      @click="showFilters = true"
      class="mobile-filters-btn p-2 bg-gray-200 rounded mb-4"
    >
      🔍 Filtros
    </button>

    <!-- Panel de filtros en mobile -->
    <div
      v-if="showFilters && !isDesktop"
      class="fixed inset-0 bg-white z-50 p-4 overflow-y-auto"
    >
      <button
        @click="showFilters = false"
        class="mb-4 p-2 bg-gray-300 rounded"
      >
        ✖ Cerrar filtros
      </button>

      <div class="flex flex-col gap-4">

        <!-- Buscar -->
        <input
          v-model="search"
          @input="onSearchInput"
          type="text"
          maxlength="100"
          placeholder="Buscar por nombre o descripción..."
          class="p-2 border rounded bg-white text-black"
        />

        <!-- Ciudad -->
        <input
          v-model="city"
          @input="onSearchInput"
          type="text"
          maxlength="50"
          placeholder="Filtrar por ciudad..."
          class="p-2 border rounded bg-white text-black"
        />

        <!-- Provincia -->
        <select
          v-model="province"
          @change="onSearchInput"
          class="p-2 border rounded bg-white text-black"
        >
          <option value="">Todas las provincias</option>
          <option v-for="prov in provincesList" :key="prov" :value="prov">
            {{ prov }}
          </option>
        </select>

        <!-- TAGS MULTISELECT -->
        <Multiselect
          v-model="tags"
          :options="tagsList"
          :multiple="true"
          placeholder="Todos los tags"
          label="nombre"
          track-by="slug"
          class="mb-3"
          @update:model-value="onSearchInput"
        />

        <!-- MAPA (placeholder para búsqueda visual) -->
        <div class="border rounded p-3">
          <p class="text-sm font-semibold mb-2">Búsqueda en mapa</p>
          <div
            id="map-mobile"
            class="h-48 bg-gray-200 mb-2 flex items-center justify-center text-xs text-gray-700"
          >
            Mapa aquí (integrar Leaflet/Mapbox y llamar a
            <code>setMapPoint(lat, lng)</code>)
          </div>
          <div class="flex gap-2 text-xs text-gray-600 items-center">
            <span v-if="mapLat !== null && mapLng !== null">
              Punto seleccionado: {{ mapLat.toFixed(3) }},
              {{ mapLng.toFixed(3) }}
            </span>
            <button
              v-if="mapLat !== null && mapLng !== null"
              @click="clearMapPoint"
              class="ml-auto px-2 py-1 border rounded"
            >
              Quitar punto
            </button>
          </div>
        </div>

        <!-- ORDENAR -->
        <select
          v-model="orderBy"
          @change="onSearchInput"
          class="p-2 border rounded bg-white text-black"
        >
          <option value="">Ordenar por...</option>
          <option value="fecha_asc">Fecha ↑</option>
          <option value="fecha_desc">Fecha ↓</option>
          <option value="nombre_asc">Nombre A→Z</option>
          <option value="nombre_desc">Nombre Z→A</option>
          <option value="rating_desc">Mejor rankeados</option>
          <option value="rating_asc">Peor rankeados</option>
        </select>

        <!-- BOTÓN LIMPIAR FILTROS -->
        <button
          @click="resetFilters"
          class="px-4 py-2 bg-red-500 text-white rounded-lg shadow hover:bg-red-600 transition h-fit"
        >
          🔄 Limpiar filtros
        </button>
      </div>
    </div>

    <!-- CONTENIDO DESKTOP: filtros laterales + listado -->
    <div class="md:flex md:gap-6">
      <!-- FILTROS LATERALES DESKTOP (solo se renderiza en escritorio) -->
      <aside
        v-if="isDesktop"
        class="flex flex-col w-1/3 lg:w-1/4 shrink-0 gap-4 mb-0 border-r pr-4"
      >
        <!-- Buscar -->
        <input
          v-model="search"
          @input="onSearchInput"
          type="text"
          maxlength="100"
          placeholder="Buscar por nombre o descripción..."
          class="mb-3 p-2 border rounded bg-white text-black w-full"
        />

        <!-- Ciudad -->
        <input
          v-model="city"
          @input="onSearchInput"
          type="text"
          maxlength="50"
          placeholder="Filtrar por ciudad..."
          class="mb-3 p-2 border rounded bg-white text-black w-full"
        />

        <!-- Provincia -->
        <select
          v-model="province"
          @change="onSearchInput"
          class="mb-3 p-2 border rounded bg-white text-black w-full"
        >
          <option value="">Todas las provincias</option>
          <option v-for="prov in provincesList" :key="prov" :value="prov">
            {{ prov }}
          </option>
        </select>

        <!-- TAGS MULTISELECT -->
        <Multiselect
          v-model="tags"
          :options="tagsList"
          :multiple="true"
          :close-on-select="false"
          :clear-on-select="false"
          :preserve-search="true"
          placeholder="Todos los tags"
          label="nombre"
          track-by="slug"
          class="mb-3"
          @update:model-value="onSearchInput"
        />

        <!-- MAPA (placeholder búsqueda visual) -->
        <div class="border rounded p-3 mb-3">
          <p class="text-sm font-semibold mb-2">Búsqueda en mapa</p>
          <div
            id="map-desktop"
            class="h-48 bg-gray-200 mb-2 flex items-center justify-center text-xs text-gray-700"
          >
            Mapa aquí (integrar Leaflet/Mapbox y llamar a
            <code>setMapPoint(lat, lng)</code>)
          </div>
          <div class="flex gap-2 text-xs text-gray-600 items-center">
            <span v-if="mapLat !== null && mapLng !== null">
              Punto seleccionado: {{ mapLat.toFixed(3) }},
              {{ mapLng.toFixed(3) }}
            </span>
            <button
              v-if="mapLat !== null && mapLng !== null"
              @click="clearMapPoint"
              class="ml-auto px-2 py-1 border rounded"
            >
              Quitar punto
            </button>
          </div>
        </div>

        <!-- ORDENAR -->
        <select
          v-model="orderBy"
          @change="onSearchInput"
          class="mb-3 p-2 border rounded bg-white text-black w-full"
        >
          <option value="">Ordenar por...</option>
          <option value="fecha_asc">Fecha ↑</option>
          <option value="fecha_desc">Fecha ↓</option>
          <option value="nombre_asc">Nombre A→Z</option>
          <option value="nombre_desc">Nombre Z→A</option>
          <option value="rating_desc">Mejor rankeados</option>
          <option value="rating_asc">Peor rankeados</option>
        </select>

        <!-- BOTÓN LIMPIAR FILTROS -->
        <button
          @click="resetFilters"
          class="px-4 py-2 bg-red-500 text-white rounded-lg shadow hover:bg-red-600 transition h-fit"
        >
          🔄 Limpiar filtros
        </button>
      </aside>

      <!-- LISTADO + PAGINACIÓN -->
      <section class="flex-1">
        <!-- Mensajes -->
        <p v-if="loading">Cargando sitios...</p>
        <p v-else-if="error" class="text-red-600">Error: {{ error }}</p>

        <!-- LISTADO -->
        <div v-else>
          <div
            class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-4"
          >
            <SiteCard
              v-for="site in sites"
              :key="site.id"
              :site="site"
            />
          </div>

          <!-- PAGINACIÓN -->
          <div
            v-if="totalPages > 1"
            class="flex items-center justify-center gap-4 mt-6"
          >
            <button
              @click="changePage(page - 1)"
              :disabled="page <= 1"
              class="px-3 py-1 border rounded disabled:opacity-50"
            >
              ← Anterior
            </button>

            <span class="text-sm">
              Página {{ page }} de {{ totalPages }}
            </span>

            <button
              @click="changePage(page + 1)"
              :disabled="page >= totalPages"
              class="px-3 py-1 border rounded disabled:opacity-50"
            >
              Siguiente →
            </button>
          </div>
        </div>
      </section>
    </div>
  </main>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch } from "vue";
import { useRoute, useRouter } from "vue-router";
import Multiselect from "vue-multiselect";
import "vue-multiselect/dist/vue-multiselect.min.css";
import SiteCard from "../components/SiteCard.vue";
import { getSitios, getTags, getProvincias } from "../api/api";

console.log("MONTANDO SitesListView...");

const sites = ref([]);
const loading = ref(false);
const error = ref("");

const search = ref("");
const city = ref("");
const province = ref("");
const tags = ref([]);
const tagsList = ref([]);
const provincesList = ref([]);
const orderBy = ref("");

// mapa
const mapLat = ref(null);
const mapLng = ref(null);
const mapRadiusKm = ref(5); // valor por defecto

// paginación
const page = ref(1);
const perPage = 10;
const totalPages = ref(1);

// mobile / desktop
const isDesktop = ref(false);
const showFilters = ref(false);

const route = useRoute();
const router = useRouter();

let debounceTimer = null;

function updateIsDesktop() {
  // 768px = breakpoint md típico
  isDesktop.value = window.innerWidth >= 768;
  // si paso a desktop cierro panel mobile
  if (isDesktop.value) {
    showFilters.value = false;
  }
}

// Cargar filtros desde URL
function loadFiltersFromURL() {
  search.value = route.query.text || "";
  city.value = route.query.city || "";
  province.value = route.query.province || "";
  orderBy.value = route.query.ordenar_por || "";

  page.value = route.query.page ? parseInt(route.query.page) || 1 : 1;

  // mapa
  mapLat.value =
    route.query.lat !== undefined ? parseFloat(route.query.lat) : null;
  mapLng.value =
    route.query.lng !== undefined ? parseFloat(route.query.lng) : null;
  mapRadiusKm.value =
    route.query.radius !== undefined
      ? parseFloat(route.query.radius)
      : mapRadiusKm.value;

  // Reconstruir tags DESPUÉS de cargar tagsList
  if (route.query.tags && tagsList.value.length > 0) {
    const slugs = route.query.tags.split(",");
    tags.value = tagsList.value.filter((t) => slugs.includes(t.slug));
  }
}

// Actualizar URL
function updateURL() {
  router.replace({
    query: {
      text: search.value || undefined,
      city: city.value || undefined,
      province: province.value || undefined,
      ordenar_por: orderBy.value || undefined,
      tags: tags.value.length
        ? tags.value.map((t) => t.slug).join(",")
        : undefined,
      page: page.value || 1,
      lat: mapLat.value !== null ? mapLat.value : undefined,
      lng: mapLng.value !== null ? mapLng.value : undefined,
      radius: mapLat.value !== null ? mapRadiusKm.value : undefined,
    },
  });
}

// Cuando cambia algún filtro
function onSearchInput() {
  // cada vez que cambio filtros, vuelvo a página 1
  page.value = 1;

  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(() => {
    updateURL();
  }, 400);
}

// Resetear filtros
function resetFilters() {
  search.value = "";
  city.value = "";
  province.value = "";
  orderBy.value = "";
  tags.value = [];
  mapLat.value = null;
  mapLng.value = null;

  page.value = 1;

  router.replace({ query: {} });

  // en mobile también cierro panel
  showFilters.value = false;
}

// cambio de página
function changePage(newPage) {
  if (newPage < 1 || newPage === page.value) return;
  page.value = newPage;
  updateURL();
}

// Para integración con mapa: elegir punto
function setMapPoint(lat, lng) {
  mapLat.value = lat;
  mapLng.value = lng;
  onSearchInput();
}

// Limpiar punto de mapa
function clearMapPoint() {
  mapLat.value = null;
  mapLng.value = null;
  onSearchInput();
}

// Traer datos
async function fetchTags() {
  try {
    const result = await getTags();
    tagsList.value = result.data ?? [];
    loadFiltersFromURL();
  } catch (err) {
    console.error("Error fetching tags:", err);
  }
}

async function fetchProvinces() {
  try {
    const result = await getProvincias();
    provincesList.value = result.data ?? [];
  } catch (err) {
    console.error("Error fetching provinces:", err);
  }
}

async function loadSites() {
  console.log("loadSites() llamado!");
  loading.value = true;
  error.value = "";

  try {
    const params = {
      page: page.value,
      per_page: perPage,
      text: search.value.trim(), // back: nombre + descripción
      city: city.value.trim(),
      province: province.value,
      tags: tags.value.map((t) => t.slug).join(","),
      ordenar_por: orderBy.value || "",
      lat: mapLat.value,
      lng: mapLng.value,
      radius_km: mapLat.value !== null ? mapRadiusKm.value : undefined,
    };

    const result = await getSitios(params);
    const data = result.data;

    sites.value = data.data ?? data.results ?? [];

    // distintos posibles formatos de paginación
    if (data.meta) {
      totalPages.value =
        data.meta.last_page || data.meta.total_pages || totalPages.value;
    } else if (data.last_page) {
      totalPages.value = data.last_page;
    } else if (data.total_pages) {
      totalPages.value = data.total_pages;
    } else {
      // fallback: asumimos al menos una página
      totalPages.value = Math.max(page.value, 1);
    }
  } catch (err) {
    error.value = err.message;
  } finally {
    loading.value = false;
  }
}

// Orden correcto al iniciar
onMounted(async () => {
  updateIsDesktop();
  window.addEventListener("resize", updateIsDesktop);

  await fetchTags();
  await fetchProvinces();
  loadFiltersFromURL();
  await loadSites();
});

onUnmounted(() => {
  window.removeEventListener("resize", updateIsDesktop);
});

// Si cambia la URL (back/forward, compartir link, etc.) recargo filtros y sitios
watch(
  () => route.query,
  () => {
    loadFiltersFromURL();
    loadSites();
  }
);

// Exponer setMapPoint por si se usa desde un script externo del mapa
window.setMapPoint = setMapPoint;
</script>
