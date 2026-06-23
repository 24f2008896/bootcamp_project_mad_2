import { createRouter, createWebHistory } from 'vue-router'
import LandingView from '@/views/LandingView.vue'
import AdminView from '@/views/AdminView.vue'
import UserView from '@/views/UserView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      component: LandingView,
    },
    {
      path: '/admin',
      component: AdminView,
    },
    {
      path:'/user',
      component: UserView,
    },
    {path:'/:pathMatch(.*)*',redirect:'/'}
  ],
})

export default router
