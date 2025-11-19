<template>
  <main class="p-4">
    <h1 class="text-xl font-bold mb-4">Sitios históricos</h1>

    <!--  Input de búsqueda -->
    <div class="mb-4">
      <input
        v-model="search"
        @input="onSearchInput"
        type="text"
        placeholder="Buscar por nombre o descripción..."
        class="w-full p-2 border rounded bg-white text-black"
      />
    </div>

    <!-- Filtro Ciudad -->
    <div class="mb-4">
      <input
        v-model="city"
        @input="onSearchInput"
        type="text"
        placeholder="Filtrar por ciudad..."
        class="w-full p-2 border rounded bg-white text-black"
      />
    </div>

    <!-- Filtro Provincia -->
    <select
      v-model="province"
      @change="onSearchInput"
      class="w-full p-2 border rounded bg-white text-black">
      <option value="">Todas las provincias</option>
      <option
        v-for="prov in provincesList"
        :key="prov"
        :value="prov"
      >
        {{ prov }}
      </option>
    </select>

    <!-- Tags -->
    <div class="mb-4">
      <select
        v-model="tags"
        multiple
        @change="onSearchInput"
        class="w-full p-2 border rounded bg-white text-black"
      >
        <!-- Tag contains id, nombre and slug -->
        <option 
          v-for="tag in tagsList.value" 
          :key="tag.id" 
          :value="tag.slug"
        >
          {{ tag.nombre }}
        </option>
      </select>
    </div>



    <p v-if="loading">Cargando sitios...</p>
    <p v-else-if="error" class="text-red-600">Error: {{ error }}</p>

    <!-- Listado -->
    <div 
      v-else 
      class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4"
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
import { ref, onMounted } from "vue";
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
const provincesList = ref([]);
const tagsList = fetchTags();


let debounceTimer = null;

/* Cada vez que el usuario escribe, esperamos 400ms antes de buscar */
function onSearchInput() {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(loadSites, 400);
}

async function fetchTags() {
  try {
    const result = await getTags();
    tagsList.value = result.data ?? [];
  } catch (err) {
    console.error("Error fetching tags:", err);
  }
}

async function fetchProvinces() {
  try {
    const result = await getProvincias();
    provincesList.value = result.data ?? [];
    console.log("respuesta provincias:", result);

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
      tags: tags.value.join(",")
    };

    const result = await getSitios(params);

    sites.value = result.data.data ?? [];
  } catch (err) {
    error.value = err.message;
  } finally {
    loading.value = false;
  }
}

onMounted(() => {
  console.log("onMounted() ejecutado en SitesListView");
  fetchTags();
  fetchProvinces();
  loadSites();
});
</script>
