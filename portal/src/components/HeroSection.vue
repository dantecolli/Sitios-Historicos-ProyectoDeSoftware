<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const searchQuery = ref('')

const handleSearch = () => {
  if (searchQuery.value.trim()) {
    router.push({
      path: '/sitios',
      query: { q: searchQuery.value.trim() }
    })
  }
}
</script>

<template>
  <section class="hero">
    <div class="hero-content">
      <h1 class="hero-title">Sitios Históricos de Argentina</h1>
      <p class="hero-subtitle">
        Descubre y explora el patrimonio cultural e histórico de nuestro país
      </p>

      <!-- Buscador rápido -->
      <form @submit.prevent="handleSearch" class="search-form">
        <div class="input-group input-group-lg">
          <input
            v-model="searchQuery"
            type="text"
            class="form-control"
            placeholder="Buscar sitios históricos..."
            aria-label="Buscar sitios"
          />
          <button class="btn btn-primary" type="submit">
            <span class="search-icon">🔍</span>
            Buscar
          </button>
        </div>
      </form>
    </div>
  </section>
</template>

<style scoped>
.hero {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 4rem 2rem;
  border-radius: 12px;
  margin-bottom: 3rem;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
}

.hero-content {
  max-width: 800px;
  margin: 0 auto;
  text-align: center;
}

.hero-title {
  font-size: 2.5rem;
  font-weight: 700;
  margin-bottom: 1rem;
  text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.2);
}

.hero-subtitle {
  font-size: 1.2rem;
  margin-bottom: 2rem;
  opacity: 0.95;
}

.search-form {
  max-width: 600px;
  margin: 0 auto;
}

.input-group-lg .form-control {
  border-radius: 50px 0 0 50px;
  border: none;
  padding: 1rem 1.5rem;
}

.input-group-lg .btn {
  border-radius: 0 50px 50px 0;
  padding: 1rem 2rem;
  font-weight: 600;
}

.search-icon {
  margin-right: 0.5rem;
}

@media (max-width: 768px) {
  .hero {
    padding: 3rem 1.5rem;
  }

  .hero-title {
    font-size: 2rem;
  }

  .hero-subtitle {
    font-size: 1rem;
  }
}
</style>
