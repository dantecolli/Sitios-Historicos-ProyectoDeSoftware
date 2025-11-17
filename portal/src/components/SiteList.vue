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

// Testear onMount
// Mostrar mensaje de carga o algo por el estilo si no esta cargada la data
onUpdated(() => {
  sites.value = props.sites
})
</script>

<template>
  <div class="site-list">
    <h2>Lista de sitios</h2>
    <SiteItem v-for="site in sites.data">
      <template #name>{{ site.name }}</template>
      <template #description>{{ site.short_description }}</template>
      <template #location>{{ site.city }}, {{ site.province }}</template>
      <template #full-description>{{ site.description }}</template>
    </SiteItem>
  </div>
</template>