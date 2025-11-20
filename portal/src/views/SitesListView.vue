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
<<<<<<< HEAD
          class="mb-3"
          @update:model-value="onSearchInput"
        />

  

        <!-- MAPA (búsqueda visual) -->
        <div class="border rounded p-3">
          <p class="text-sm font-semibold mb-2">Búsqueda en mapa</p>

          <div id="map-mobile" class="mb-2 rounded overflow-hidden border border-red-500" style="height: 260px; background: lightgray;">
            <!-- Si ves este texto es que Leaflet no se está montando -->
            Mapa (debug)
          </div>

          <div class="flex flex-col gap-2 text-xs text-gray-600">
            <div class="flex items-center gap-2">
              <span v-if="mapLat !== null && mapLng !== null">
                Punto: {{ mapLat.toFixed(3) }}, {{ mapLng.toFixed(3) }}
              </span>
              <button
                v-if="mapLat !== null && mapLng !== null"
                @click="clearMapPoint"
                class="ml-auto px-2 py-1 border rounded"
              >
                Quitar punto
              </button>
            </div>

            <!-- Radio de búsqueda -->
            <div class="flex flex-col gap-1">
              <label class="text-xs font-semibold">
                Radio de búsqueda: {{ mapRadiusKm }} km
              </label>
              <input
                type="range"
                min="1"
                max="100"
                step="1"
                v-model.number="mapRadiusKm"
                @change="onSearchInput"
              />
            </div>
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
=======
          @update:model-value= "onSearchInput"
        />
        <!-- FAVORITOS  -->
        <button
          @click="toggleFavoritos"
          class="favoritos-btn"
          :class="{ active: favoritos === 'true' }"
        >
          ⭐ Favoritos
>>>>>>> 191e31edc3cc31031dc500d8cabdf769f52fb2e9
        </button>
      </div>
    </div>

<<<<<<< HEAD
    <!-- CONTENIDO DESKTOP: filtros laterales + listado -->
    <div class="md:flex md:gap-6">
      <!-- FILTROS LATERALES DESKTOP -->
      <aside
        v-show="isDesktop"
        class="flex flex-col w-full md:w-1/3 lg:w-1/4 shrink-0 gap-4 mb-0 border-r pr-4"
      >
=======

    <!-- FILTROS + BOTÓN -->
    <div class="desktop-filters md:block w-full mb-8">

      <!-- CONTENEDOR DE FILTROS -->
      <div class=" flex flex-wrap items-center justify-between gap-4">

>>>>>>> 191e31edc3cc31031dc500d8cabdf769f52fb2e9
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
<<<<<<< HEAD
          class="mb-3"
          @update:model-value="onSearchInput"
=======
          class="flex-1 min-w-[200px]"
          @update:model-value= "onSearchInput"
>>>>>>> 191e31edc3cc31031dc500d8cabdf769f52fb2e9
        />


        <!-- MAPA (búsqueda visual) -->
        <div class="border rounded p-3 mb-3">
          <p class="text-sm font-semibold mb-2">Búsqueda en mapa</p>

          <div
            id="map-desktop"
            class="mb-2 rounded overflow-hidden border border-red-500"
            style="height: 260px; background: lightgray;"
          >
            Mapa (debug)
          </div>


          <div class="flex flex-col gap-2 text-xs text-gray-600">
            <div class="flex items-center gap-2">
              <span v-if="mapLat !== null && mapLng !== null">
                Punto: {{ mapLat.toFixed(3) }}, {{ mapLng.toFixed(3) }}
              </span>
              <button
                v-if="mapLat !== null && mapLng !== null"
                @click="clearMapPoint"
                class="ml-auto px-2 py-1 border rounded"
              >
                Quitar punto
              </button>
            </div>

            <div class="flex flex-col gap-1">
              <label class="text-xs font-semibold">
                Radio de búsqueda: {{ mapRadiusKm }} km
              </label>
              <input
                type="range"
                min="1"
                max="100"
                step="1"
                v-model.number="mapRadiusKm"
                @change="onSearchInput"
              />
            </div>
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
<<<<<<< HEAD
=======
      </div>
      <!-- FAVORITOS  -->
      <button
        @click="toggleFavoritos"
        class="favoritos-btn"
        :class="{ active: favoritos === 'true' }"
      >
        ⭐ Favoritos
      </button>
>>>>>>> 191e31edc3cc31031dc500d8cabdf769f52fb2e9

        <!-- BOTÓN LIMPIAR FILTROS -->
        <button
          @click="resetFilters"
          class="px-4 py-2 bg-red-500 text-white rounded-lg shadow hover:bg-red-600 transition h-fit"
        >
          🔄 Limpiar filtros
        </button>
      </aside>

      <!-- LISTADO + PAGINACIÓN -->
      <section class="flex-1 mt-4 md:mt-0">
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

<<<<<<< HEAD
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
=======
    <!-- Mensaje cuando no hay sitios -->
    <p v-if="!loading && sites.length === 0" class="text-gray-600 text-lg mt-4">
      No se encontraron sitios con los filtros aplicados.
    </p>

    <!-- LISTADO -->
    <div 
      v-else
      class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4"
    >
      <SiteCard 
        v-for="site in sites" 
        :key="site.id" 
        :site="site"
      />
>>>>>>> 191e31edc3cc31031dc500d8cabdf769f52fb2e9
    </div>
  </main>
</template>

<script setup>
import { ref, onMounted, onUnmounted, watch, nextTick } from "vue";
import { useRoute, useRouter } from "vue-router";
import Multiselect from "vue-multiselect";
import "vue-multiselect/dist/vue-multiselect.min.css";
import SiteCard from "../components/SiteCard.vue";
import { getSitios, getTags, getProvincias } from "../api/api";

// Leaflet
import * as L from "leaflet";
const DEFAULT_LAT = -34.6037;
const DEFAULT_LNG = -58.3816;
const DEFAULT_RADIUS_KM = 100; 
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
const favoritos = ref("");

// mapa
const mapLat = ref(null);
const mapLng = ref(null);
const mapRadiusKm = ref(100); // km

// refs para mapas Leaflet
const desktopMap = ref(null);
const mobileMap = ref(null);

// capas para markers + punto seleccionado
let desktopMarkersLayer = null;
let mobileMarkersLayer = null;
let desktopSelectedLayer = null;
let mobileSelectedLayer = null;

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
  isDesktop.value = window.innerWidth >= 768;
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
  favoritos.value = route.query.favoritos || "";

  page.value = route.query.page ? parseInt(route.query.page) || 1 : 1;

  // mapa
  mapLat.value =
    route.query.lat !== undefined ? parseFloat(route.query.lat) : null;
  mapLng.value =
    route.query.lng !== undefined ? parseFloat(route.query.lng) : null;
  mapRadiusKm.value =
    route.query.radius !== undefined
      ? parseFloat(route.query.radius) || 100
      : 100;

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
<<<<<<< HEAD
      page: page.value || 1,
      lat: mapLat.value !== null ? mapLat.value : undefined,
      lng: mapLng.value !== null ? mapLng.value : undefined,
      radius:
        mapLat.value !== null ? mapRadiusKm.value : undefined,
    },
=======
      favoritos: favoritos.value || undefined,
      page: 1
    }
>>>>>>> 191e31edc3cc31031dc500d8cabdf769f52fb2e9
  });
}

// Cuando cambia algún filtro
function onSearchInput() {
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
  mapRadiusKm.value = 100;

  page.value = 1;

  router.replace({ query: {} });
  showFilters.value = false;

  // también limpiamos capas de mapa
  clearSelectedPointLayers();
}

<<<<<<< HEAD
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
  drawSelectedPointOnMaps(true);
}

// Limpiar punto de mapa
function clearMapPoint() {
  mapLat.value = null;
  mapLng.value = null;
  onSearchInput();
  clearSelectedPointLayers();
}

// Traer datos auxiliares
=======
function toggleFavoritos() {
  favoritos.value = favoritos.value === "true" ? "" : "true";
  onSearchInput();
}


//Traer datos
>>>>>>> 191e31edc3cc31031dc500d8cabdf769f52fb2e9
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

// Llamada principal
async function loadSites() {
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
      favoritos: favoritos.value || undefined,
    };

    const result = await getSitios(params);
    const data = result.data;

    // tu API: { data: [...], meta: { page, pages, per_page, total } }
    sites.value = data.data ?? data.results ?? [];

    if (data.meta) {
      totalPages.value =
        data.meta.pages ||
        data.meta.last_page ||
        data.meta.total_pages ||
        1;
    } else if (data.last_page) {
      totalPages.value = data.last_page;
    } else if (data.total_pages) {
      totalPages.value = data.total_pages;
    } else {
      totalPages.value = Math.max(page.value, 1);
    }

    // actualizar marcadores del mapa
    updateMarkers();
  } catch (err) {
    console.error(err);
    error.value = err.message || "Error al cargar sitios";
  } finally {
    loading.value = false;
  }
}

/* ===========================
   LEAFLET: inicialización mapa
   =========================== */

function initMap(containerId, type) {
  const el = document.getElementById(containerId);
  if (!el) {
    console.log("initMap -> containerId:", containerId, "el:", el);
    return null;
  }

  const map = L.map(el, {
    zoomControl: true,
  }).setView([-34.6037, -58.3816], 5); // centro aproximado AR

  L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: "&copy; OpenStreetMap contributors",
  }).addTo(map);

  // clic en mapa => setea punto y dispara búsqueda
  map.on("click", (e) => {
    setMapPoint(e.latlng.lat, e.latlng.lng);
  });

  // según tipo, guardamos layerGroup para markers
  if (type === "desktop") {
    desktopMarkersLayer = L.layerGroup().addTo(map);
  } else {
    mobileMarkersLayer = L.layerGroup().addTo(map);
  }

  // si ya hay punto seleccionado por URL, lo dibujamos
  if (mapLat.value !== null && mapLng.value !== null) {
    drawSelectedPointOnMaps();
  }

  return map;
}

// Dibuja/actualiza el círculo + marker en ambos mapas
function drawSelectedPointOnMaps(centerMap = false) {
  clearSelectedPointLayers();

  if (mapLat.value === null || mapLng.value === null) return;

  const latlng = [mapLat.value, mapLng.value];
  const radiusMeters = mapRadiusKm.value * 1000;

  if (desktopMap.value) {
    desktopSelectedLayer = L.layerGroup().addTo(desktopMap.value);

    L.circle(latlng, { radius: radiusMeters }).addTo(desktopSelectedLayer);

    if (centerMap) {
      const currentZoom = desktopMap.value.getZoom
        ? desktopMap.value.getZoom()
        : 10;
      desktopMap.value.setView(latlng, currentZoom);
    }

  }

  if (mobileMap.value) {
    mobileSelectedLayer = L.layerGroup().addTo(mobileMap.value);

      L.circle(latlng, { radius: radiusMeters }).addTo(mobileSelectedLayer);

    if (centerMap) {
      const currentZoom = mobileMap.value.getZoom
        ? mobileMap.value.getZoom()
        : 10;
      mobileMap.value.setView(latlng, currentZoom);
    }
  }
}

// Borrar capas de punto seleccionado
function clearSelectedPointLayers() {
  if (desktopMap.value && desktopSelectedLayer) {
    desktopMap.value.removeLayer(desktopSelectedLayer);
    desktopSelectedLayer = null;
  }
  if (mobileMap.value && mobileSelectedLayer) {
    mobileMap.value.removeLayer(mobileSelectedLayer);
    mobileSelectedLayer = null;
  }
}

// Poner marcadores de los sitios en el mapa
function updateMarkers() {
  const currentSites = sites.value || [];

  if (desktopMap.value && desktopMarkersLayer) {
    desktopMarkersLayer.clearLayers();
    currentSites.forEach((s) => {
      if (s.lat !== undefined && s.long !== undefined) {
        L.marker([s.lat, s.long])
          .bindPopup(
            `<strong>${s.name}</strong><br>${s.city}, ${s.province}`
          )
          .addTo(desktopMarkersLayer);
      }
    });
  }

  if (mobileMap.value && mobileMarkersLayer) {
    mobileMarkersLayer.clearLayers();
    currentSites.forEach((s) => {
      if (s.lat !== undefined && s.long !== undefined) {
        L.marker([s.lat, s.long])
          .bindPopup(
            `<strong>${s.name}</strong><br>${s.city}, ${s.province}`
          )
          .addTo(mobileMarkersLayer);
      }
    });
  }
}

/* ===========================
   Ciclo de vida
   =========================== */

onMounted(async () => {
  updateIsDesktop();
  window.addEventListener("resize", updateIsDesktop);

  await fetchTags();
  await fetchProvinces();
  loadFiltersFromURL();

  // Esperar al DOM para inicializar mapas
  await nextTick();

  if (isDesktop.value) {
    desktopMap.value = initMap("map-desktop", "desktop");
  }

  if (!isDesktop.value && showFilters.value) {
    mobileMap.value = initMap("map-mobile", "mobile");
  }

  await loadSites();
});


// cuando se abre el panel mobile, inicializamos el mapa si aún no existe
watch(showFilters, async (open) => {
  if (open && !isDesktop.value && !mobileMap.value) {
    await nextTick();
    mobileMap.value = initMap("map-mobile", "mobile");
    updateMarkers();
  }
});

onUnmounted(() => {
  window.removeEventListener("resize", updateIsDesktop);

  if (desktopMap.value) {
    desktopMap.value.remove();
    desktopMap.value = null;
  }
  if (mobileMap.value) {
    mobileMap.value.remove();
    mobileMap.value = null;
  }
});

// Si cambia la URL (back/forward, compartir link, etc.) recargo filtros y sitios
watch(
  () => route.query,
  () => {
    loadFiltersFromURL();
    loadSites();
  }
);

// Si cambia el radio, redibujar círculo (además de disparar búsqueda por @change)
watch(mapRadiusKm, () => {
  if (mapLat.value !== null && mapLng.value !== null) {
    drawSelectedPointOnMaps();
  }
});

// Exponer setMapPoint por si se usa desde un script externo del mapa
window.setMapPoint = setMapPoint;
</script>

<<<<<<< HEAD
<style scoped>
.leaflet-container {
  height: 100%;
  width: 100%;
  background: #e5e5e5;
  z-index: 0;
}
.mobile-filters-btn {
  width: 100%;
  text-align: left;
}

</style>
=======

<style scoped>
  /* Estilo base para que copie el diseño de tus botones actuales */
  .favoritos-btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 6px 12x;          /* igual que px-4 py-2 */
    font-size: 14px;
    border: 1px solid #ccc;
    border-radius: 0px;         /* igual que rounded-lg */
    cursor: pointer;
    margin-right: 6px;
    transition: background-color 0.2s ease, border-color 0.2s ease;
   }

  .favoritos-btn:hover {
    background-color: #dcdcdc;
  }

  /* Cuando está activado: amarillo */
  .favoritos-btn.active {
    background-color: #ffd54f !important;  /* amarillo clarito */
    border-color: #e0a800 !important;      /* dorado */
  }
  /* Ocultar filtros de escritorio en mobile */
  @media (max-width: 680px) {
    .desktop-filters {
      display: none !important;
    }
  }

</style>

>>>>>>> 191e31edc3cc31031dc500d8cabdf769f52fb2e9
