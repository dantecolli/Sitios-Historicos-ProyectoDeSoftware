<template>
  <main class="p-4 w-full">

    <!-- TÍTULO SOLO ARRIBA -->
    <h1 class="text-2xl font-bold mb-6">Sitios históricos</h1>

    <!-- FILTROS + BOTÓN -->
    <div class="w-full flex flex-wrap items-center justify-between gap-4 mb-8">

      <!-- CONTENEDOR DE FILTROS -->
      <div class="flex flex-wrap gap-4 flex-1">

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
        />
      </div>

      <!-- ORDENAR (a la derecha) -->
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
          <option value="ranking_desc">Mejor rankeados</option>
          <option value="ranking_asc">Peor rankeados</option>
        </select>
      </div>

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

    <!-- LISTADO -->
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
import Multiselect from "vue-multiselect";
import "vue-multiselect/dist/vue-multiselect.min.css";

import SiteCard from "../components/SiteCard.vue";
import { getSitios, getTags, getProvincias } from "../api/api";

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

let debounceTimer = null;

function onSearchInput() {
  clearTimeout(debounceTimer);
  debounceTimer = setTimeout(loadSites, 400);
}

function resetFilters() {
  search.value = "";
  city.value = "";
  province.value = "";
  tags.value = [];
  loadSites();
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
  } catch (err) {
    console.error("Error fetching provinces:", err);
  }
}

async function loadSites() {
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
      ordenar_por: orderBy.value 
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
  fetchTags();
  fetchProvinces();
  loadSites();
});
</script>
