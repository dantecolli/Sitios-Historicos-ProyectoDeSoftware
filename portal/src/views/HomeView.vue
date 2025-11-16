<script setup>
import { computed } from 'vue'
import HeroSection from '@/components/HeroSection.vue'
import HomeSection from '@/components/HomeSection.vue'
import { 
  getSitiosMasVisitados, 
  getSitiosMejorPuntuados,
  getFavoritos,
  getSitios
} from '@/api/api'

// TODO: Implementar autenticación real
const isAuthenticated = computed(() => false)

// Función para obtener sitios recientes
const getSitiosRecientes = () => {
  return getSitios({ 
    page: 1, 
    per_page: 5,
    sort: 'recent' 
  })
}
</script>

<template>
  <div class="home-view">
    <div class="container">
      <!-- Hero Section -->
      <HeroSection />

      <!-- Sección: Más Visitados -->
      <HomeSection
        title="🔥 Sitios Más Visitados"
        :fetch-function="getSitiosMasVisitados"
        :show-rating="false"
        view-all-route="/sitios?sort=visits"
      />

      <!-- Sección: Mejor Puntuados -->
      <HomeSection
        title="⭐ Mejor Puntuados"
        :fetch-function="getSitiosMejorPuntuados"
        :show-rating="true"
        view-all-route="/sitios?sort=rating"
      />

      <!-- Sección: Favoritos (solo si está autenticado) -->
      <HomeSection
        v-if="isAuthenticated"
        title="❤️ Mis Favoritos"
        :fetch-function="getFavoritos"
        :show-rating="false"
        view-all-route="/favoritos"
      />

      <!-- Sección: Recientemente Agregados -->
      <HomeSection
        title="🆕 Recientemente Agregados"
        :fetch-function="getSitiosRecientes"
        :show-rating="false"
        view-all-route="/sitios?sort=recent"
      />
    </div>
  </div>
</template>

<style scoped>
.home-view {
  padding: 2rem 0;
  min-height: 100vh;
  background-color: #f8f9fa;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 1rem;
}

@media (max-width: 768px) {
  .home-view {
    padding: 1rem 0;
  }
}
</style>
