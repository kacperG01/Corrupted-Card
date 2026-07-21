import { createRouter, createWebHistory } from 'vue-router'

import Home from '../views/Home.vue'
import About from '../views/About.vue'
import Tarot from '@/views/Tarot.vue'
import Logs from '@/views/Logs.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/tarot',
      name: 'Tarot',
      component: Tarot
    },
    {
      path: '/',
      name: 'Home',
      component: Home
    },
    {
      path: '/about',
      name: 'About',
      component: About
    },
    {
      path: '/logs',
      name: 'Logs',
      component: Logs
    }
  ]
})

export default router