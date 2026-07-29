import { createRouter, createWebHistory } from 'vue-router'
import { jwtDecode } from "jwt-decode"

import Home from '../views/Home.vue'
import About from '../views/About.vue'
import Tarot from '@/views/Tarot.vue'
import Profile from '@/views/Profile.vue'
import UserLogin from '@/views/UserLogin.vue'
import UserRegister from '@/views/UserRegister.vue'
import testing from '@/views/testing.vue'


const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/tarot',
      name: 'Tarot',
      component: Tarot,
      meta: {
          requiresAuth: true
      }
    },
    {
      path: '/',
      name: 'Home',
      component: Home,
      meta: {
          requiresAuth: true
      }
    },
    {
      path: '/about',
      name: 'About',
      component: About,
      meta: {
          requiresAuth: true
      }
    },
    {
      path: '/profile',
      name: 'Profile',
      component: Profile,
      meta: {
          requiresAuth: true
      }
    },
    {
      path: '/login',
      name: 'UserLogin',
      component: UserLogin
    },
    {
      path: '/register',
      name: 'UserRegister',
      component: UserRegister
    },
    {
      path: '/testing',
      name: 'testing',
      component: testing
    }
  ]
})

router.beforeEach((to, from, next) => {
    const token = localStorage.getItem("token")

    if ((to.path === "/login" || to.path === "/register") && token) {
      next("/")
      return
    }

    if (to.meta.requiresAuth) {

        if (!token) {
            next("/login")
            return
        }

        try {
            const decoded = jwtDecode(token)

            if (decoded.exp < Date.now() / 1000) {
                localStorage.removeItem("token")
                next("/login")
                return
            }

        } catch {
            localStorage.removeItem("token")
            next("/login")
            return
        }
    }

    next()
})

export default router