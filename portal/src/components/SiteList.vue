<script setup>
import SiteItem from './SiteItem.vue'
import { onMounted, onUpdated, ref } from 'vue'

// Debe haber una forma mejor de cargar datos. 
// No copiar directamente sin investigar mejores practicas

const sites = ref([]) 

const exampleName = "Sitio de ejemplo"
const exampleDescription = "Esta es una descripcion breve del sitio de ejemplo."

const props = defineProps({
  sites: {
    type: Array,
    required: true,
    default: () => []
  }
})

onUpdated(() => {
  sites.value = props.sites
})
</script>

<template>
  <div class="site-list">
    <h2>Lista de sitios</h2>
    <SiteItem v-for="site in sites">
      <template #name>{{ site.nombre }}</template>
      <template #description>{{ site.descripcion_breve }}</template>
      <template #location>{{ site.ciudad }}, {{ site.provincia }}</template>
      <template #date>{{ site.anio_inauguracion }}</template>
      <template #full-description>{{ site.descripcion_completa }}</template>
    </SiteItem>
  </div>
</template>