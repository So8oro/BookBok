import { createRouter, createWebHistory } from 'vue-router'
import LandingView from '@/views/LandingView.vue'
import ThreadsListView from '@/views/ThreadsListView.vue'
import ThreadDetailView from '@/views/ThreadDetailView.vue'
import ThreadCreateView from '@/views/ThreadCreateView.vue'
import BooksListView from '@/views/BooksListView.vue'
import BookDetailView from '@/views/BookDetailView.vue'
import AuthorsListView from '@/views/AuthorsListView.vue'
import LoginView from '@/views/LoginView.vue'
import RegisterView from '@/views/RegisterView.vue'
import MyPageView from '@/views/MyPageView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'main',
      component: LandingView,
    },
    {
      path: '/login',
      name: 'login',
      component: LoginView,
    },
    {
      path: '/register',
      name: 'register',
      component: RegisterView,
    },
    {
      path: '/threads',
      name: 'threads',
      component: ThreadsListView,
    },
    {
      path: '/threads/create',
      name: 'threadCreate',
      component: ThreadCreateView,
    },
    {
      path: '/threads/:threadId',
      name: 'thread',
      component: ThreadDetailView,
    },
    {
      path: '/books',
      name: 'books',
      component: BooksListView
    },
    {
      path: '/books/:bookId',
      name: 'book',
      component: BookDetailView
    },
    {
      path: '/authors',
      name: 'authors',
      component: AuthorsListView
    },
    {
      path: '/mypage',
      name: 'mypage',
      component: MyPageView,
      meta: { requiresAuth: true }
    }

  ],
})

export default router

