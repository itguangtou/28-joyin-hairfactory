import { createRouter, createWebHistory } from 'vue-router'

import { basicRoutes } from './routes/basic'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: basicRoutes,
  scrollBehavior() {
    return { top: 0 }
  },
})

export default router
