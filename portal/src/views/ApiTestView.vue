<script setup>
import { ref, onMounted } from 'vue'
import Sitelist from '../components/SiteList.vue'
import axios from 'axios'

const api_url = import.meta.env.VITE_API_URL || 'http://localhost:5000/api'

const sites = ref([])

const get_sites = async () => {
  try {
    const response = await axios.get(`${api_url}/sites`);
    return response.data;
  } catch (error) {
    console.error(error);
  }
}

onMounted(async () => {
  sites.value = await get_sites();
});
</script>

<template>
  <div class="about">
    <Sitelist :sites="sites" />
  </div>
</template>

<style>
@media (min-width: 1024px) {
  .about {
    min-height: 100vh;
    display: flex;
    align-items: center;
  }
}
</style>
