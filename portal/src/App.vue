<script setup>
import { onMounted } from 'vue'
import { RouterLink, RouterView } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import GoogleLoginButton from '@/components/GoogleLoginButton.vue'
import UserMenu from '@/components/UserMenu.vue'

const authStore = useAuthStore()

onMounted(async () => {
  // Inicializar autenticación si hay token guardado
  await authStore.initAuth()
})
</script>

<template>
  <header>
    <div class="header-container">
      <div class="logo-section">
        <RouterLink to="/" class="logo-link">
          <h1>Portal Histórico</h1>
        </RouterLink>
      </div>

      <nav>
        <RouterLink to="/">Inicio</RouterLink>
        <RouterLink to="/about">Acerca de</RouterLink>
      </nav>

      <div class="auth-section">
        <UserMenu v-if="authStore.isAuthenticated" />
        <!-- <GoogleLoginButton />  lo dejo asi para probar que funcione-->

      </div>
    </div>
  </header>

  <RouterView />
</template>

<style scoped>
header {
  background: white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  position: sticky;
  top: 0;
  z-index: 100;
}

.header-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 1rem 2rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 2rem;
}

.logo-section {
  flex-shrink: 0;
}

.logo-link {
  text-decoration: none;
  color: inherit;
}

.logo-link h1 {
  margin: 0;
  font-size: 1.5rem;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

nav {
  display: flex;
  gap: 2rem;
  flex: 1;
}

nav a {
  text-decoration: none;
  color: #333;
  font-weight: 500;
  font-size: 1rem;
  transition: color 0.2s;
  padding: 0.5rem 0;
  border-bottom: 2px solid transparent;
}

nav a:hover {
  color: #667eea;
}

nav a.router-link-exact-active {
  color: #667eea;
  border-bottom-color: #667eea;
}

.auth-section {
  flex-shrink: 0;
}

@media (max-width: 768px) {
  .header-container {
    flex-wrap: wrap;
    padding: 1rem;
  }

  nav {
    order: 3;
    width: 100%;
    justify-content: center;
    gap: 1rem;
  }

  .logo-link h1 {
    font-size: 1.2rem;
  }
}
</style>
