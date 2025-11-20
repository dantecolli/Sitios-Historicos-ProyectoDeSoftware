<template>
  <main class="p-4 w-full">

    <!-- TÍTULO -->
    <h1 class="text-2xl font-bold mb-6">Sitios históricos</h1>

    <!-- Botón para abrir filtros en mobile -->
    <button 
      @click="showFilters = true"
      class="mobile-filters-btn p-2 bg-gray-200 rounded mb-4"
    >
      🔍 Filtros
    </button>

    <!-- Panel de filtros en mobile -->
    <div 
      v-if="showFilters"
      class="fixed inset-0 bg-white z-50 p-4 overflow-y-auto md:hidden"
    >
      <button @click="showFilters = false" class="mb-4 p-2 bg-gray-300 rounded">
        ✖ Cerrar filtros
      </button>

      <!-- Aquí van los filtros -->
      <div class="flex flex-col gap-4">

        <!-- Buscar -->
        <input
          v-model="search"
          @input="onSearchInput"
          type="text"
          placeholder="Buscar por nombre o descripción..."
          class="p-2 border rounded bg-white text-black"
        />

        <!-- Ciudad -->
        <input
          v-model="city"
          @input="onSearchInput"
          type="text"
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
          @update:model-value= "onSearchInput"
        />
        <!-- FAVORITOS  -->
        <button
          @click="toggleFavoritos"
          class="favoritos-btn"
          :class="{ active: favoritos === 'true' }"
        >
          ⭐ Favoritos
        </button>
      </div>
    </div>


    <!-- FILTROS + BOTÓN -->
    <div class="desktop-filters md:block w-full mb-8">

      <!-- CONTENEDOR DE FILTROS -->
      <div class=" flex flex-wrap items-center justify-between gap-4">

        <!-- Buscar -->
        <input
          v-model="search"
          @input="onSearchInput"
          type="text"
          placeholder="Buscar por nombre o descripción..."
          class="p-2 border rounded bg-white text-black flex-1 min-w-[200px]"
        />

        <!-- Ciudad -->
        <input
          v-model="city"
          @input="onSearchInput"
          type="text"
          placeholder="Filtrar por ciudad..."
          class="p-2 border rounded bg-white text-black flex-1 min-w-[200px]"
        />

        <!-- Provincia -->
        <select
          v-model="province"
          @change="onSearchInput"
          class="p-2 border rounded bg-white text-black flex-1 min-w-[200px]"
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
          class="flex-1 min-w-[200px]"
          @update:model-value= "onSearchInput"
        />
      </div>

      <!-- ORDENAR  -->
      <div class="flex items-center">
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
      </div>
      <!-- FAVORITOS  -->
      <button
        v-if="authStore.isAuthenticated"
        @click="toggleFavoritos"
        class="favoritos-btn"
        :class="{ active: favoritos === 'true' }"
      >
        ⭐ Favoritos
      </button>

      <!-- BOTÓN LIMPIAR FILTROS -->
      <button
        @click="resetFilters"
        class="px-4 py-2 bg-red-500 text-white rounded-lg shadow hover:bg-red-600 transition h-fit"
      >
        🔄 Limpiar filtros
      </button>

    </div>

    <!-- Mensajes -->
    <p v-if="loading">Cargando sitios...</p>
    <p v-else-if="error" class="text-red-600">Error: {{ error }}</p>

    <!-- Mensaje cuando no hay sitios -->
    <p v-if="!loading && !initialLoad && sites.length === 0" class="text-gray-600 text-lg mt-4">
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
    </div>
  </main>
</template>

<script setup>
import { ref, onMounted, watch } from "vue";
import { useAuthStore } from "@/stores/auth";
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
const favoritos = ref("");
const route = useRoute();
const router = useRouter();
const showFilters = ref(false);
const authStore = useAuthStore();
const initialLoad = ref(true);


let debounceTimer = null;

//Cargar filtros desde URL
function loadFiltersFromURL() {
  search.value = route.query.text || "";
  city.value = route.query.city || "";
  province.value = route.query.province || "";
  orderBy.value = route.query.ordenar_por || "";
  favoritos.value = route.query.favoritos || "";

  // Reconstruir tags DESPUÉS de cargar tagsList
  if (route.query.tags && tagsList.value.length > 0) {
    const slugs = route.query.tags.split(",");
    tags.value = tagsList.value.filter(t => slugs.includes(t.slug));
  }
}

//Actualizar URL 
function updateURL() {
  router.replace({
    query: {
      text: search.value || undefined,
      city: city.value || undefined,
      province: province.value || undefined,
      ordenar_por: orderBy.value || undefined,
      tags: tags.value.length
        ? tags.value.map(t => t.slug).join(",")
        : undefined,
      favoritos: favoritos.value || undefined,
      page: 1
    }
  });
}

//Cuando cambia un filtro
function onSearchInput() {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(() => {
    updateURL();   
    loadSites();
  }, 400);
}

//Resetear filtros
function resetFilters() {
  search.value = "";
  city.value = "";
  province.value = "";
  orderBy.value = "";
  tags.value = [];

  router.replace({ query: {} });
  loadSites();
}

function toggleFavoritos() {
  favoritos.value = favoritos.value === "true" ? "" : "true";
  onSearchInput();
}


//Traer datos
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
      page: 1,
      per_page: 10,
      text: search.value.trim(),
      city: city.value.trim(),
      province: province.value,
      tags: tags.value.map(t => t.slug).join(","),
      ordenar_por: orderBy.value || "",
      favoritos: favoritos.value || undefined,
    };
    const result = await getSitios(params);
    sites.value = result.data.data ?? [];
  } catch (err) {

    // Si no está logeado y tocó favoritos
    if (err.response?.status === 401) {
      favoritos.value = ""; 
      error.value = "Debes iniciar sesión para ver tus favoritos.";
      return;
    }
    error.value = err.message;
  } finally {
    loading.value = false;
    if (initialLoad.value){
      initialLoad.value = false;
    }
  }

}

//Orden correcto al iniciar
onMounted(async () => {
  await fetchTags();
  await fetchProvinces();
  loadFiltersFromURL();
  loadSites();
});
</script>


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

