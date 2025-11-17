import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import ApiTestView from '../views/ApiTestView.vue'
import AuthCallback from '../views/AuthCallback.vue'
import SiteDetailView from '@/views/SiteDetailView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/about',
      name: 'about',
      // route level code-splitting
      // this generates a separate chunk (About.[hash].js) for this route
      // which is lazy-loaded when the route is visited.
      component: () => import('../views/AboutView.vue'),
    },
    {
      path: '/api-test',
      name: 'api-test',
      component: ApiTestView,
    },
    {
      path: '/auth/callback',
      name: 'auth-callback',
      component: AuthCallback,
    },
      {
      path: '/sites/:id',
      name: 'site-detail',
      component: SiteDetailView,
      props: true
    },
  ],
})

export default router
