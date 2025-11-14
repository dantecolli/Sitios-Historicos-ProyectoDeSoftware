<template>
  <main class="p-4">
    <h1 class="text-xl font-bold mb-4">Sitios históricos</h1>

    <p v-if="loading">Cargando sitios...</p>
    <p v-else-if="error" class="text-red-600">Error: {{ error }}</p>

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
import { fetchSites } from "../services/sitesApi";

const sites = ref([]);
const loading = ref(false);
const error = ref("");

onMounted(async () => {
  loading.value = true;
  try {
    const result = await fetchSites({ page: 1, perPage: 20 });
    sites.value = result.data ?? [];
  } catch (err) {
    error.value = err.message;
  } finally {
    loading.value = false;
  }
});
</script>
