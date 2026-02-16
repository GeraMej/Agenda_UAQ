import { createRouter, createWebHashHistory, createWebHistory } from "vue-router";
import DashbordView from '../views/DashbordView.vue'
import DoctoresView from '../views/DoctoresView.vue'
import PacientesView from '../views/PacientesView.vue'
import CitasView from '../views/CitasView.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {path: '/', component: DashbordView},
    {path: '/doctores', component: DoctoresView},
    {path: '/pacientes', component: PacientesView},
    {path: '/citas', component: CitasView}
  ]
})

export default router