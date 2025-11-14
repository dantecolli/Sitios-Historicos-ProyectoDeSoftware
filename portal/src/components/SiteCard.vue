<template>
  <div class="site-card">
    <!-- Nombre -->
    <h2 class="site-title">
      Nombre: {{ site.name }}
    </h2>

    <!-- Imagen -->
    <p>
      <strong>Imagen:</strong>
      Imagen no disponible
    </p>

    <!-- Ubicación -->
    <p>
      <strong>Ubicación:</strong>
      {{ site.city }} — {{ site.province }}
    </p>

    <!-- Estado -->
    <p>
      <strong>Estado:</strong>
      {{ site.state_of_conservation || "Desconocido" }}
    </p>

    <!-- Tags -->
    <p>
      <strong>Tags: </strong>
      <span v-if="limitedTags.length === 0">
        Sin tags
      </span>
      <span v-else>
        {{ limitedTags.join(" · ") }}
      </span>
    </p>
  </div>
</template>

<script setup>
import { computed } from "vue";

const props = defineProps({
  site: {
    type: Object,
    required: true,
  },
});

const limitedTags = computed(() => {
  if (!props.site.tags) return [];
  // primeros 5 tags como pide la consigna
  return props.site.tags.slice(0, 5);
});
</script>

<style scoped>
.site-card {
  margin-bottom: 1.5rem;
}

.site-title {
  font-weight: bold;
  font-size: 1.2rem;
  margin-bottom: 0.25rem;
}
</style>
