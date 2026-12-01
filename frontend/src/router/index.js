import { createRouter, createWebHistory } from 'vue-router';

import Login from '../components/Login.vue';
import Dashboard from '../components/Dashboard.vue'
import Inventory from '../components/Inventory.vue'
import Calendar from '../components/Calendar.vue'
import Orders from '../components/Orders.vue'
import Customers from '../components/Customers.vue'
import Reports from '../components/Reports.vue'

const routes = [
    { path: '/', name: 'login', component: Login },
    { path: '/dashboard', name: 'dashboard', component: Dashboard },
    { path: '/inventory', name: 'inventory', component: Inventory },
    { path: '/calendar', name: 'calendar', component: Calendar },
    { path: '/orders', name: 'orders', component: Orders },
    { path: '/customers', name: 'customers', component: Customers },
    { path: '/reports', name: 'reports', component: Reports }
];

const router = createRouter({
    history: createWebHistory(), routes
});

export default router;