import { createRouter, createWebHistory } from 'vue-router';

// Main pages
import Login from '../components/Login.vue';
import Dashboard from '../components/Dashboard.vue';
import Inventory from '../components/Inventory.vue';
import Calendar from '../components/Calendar.vue';
import Orders from '../components/Orders.vue';
import Customers from '../components/Customers.vue';
import Reports from '../components/Reports.vue';
import Form from '../components/Form.vue';

const routes = [
    { path: '/', name: 'login', component: Login },
    { path: '/dashboard', name: 'dashboard', component: Dashboard },
    { path: '/inventory', name: 'inventory', component: Inventory },
    { path: '/calendar', name: 'calendar', component: Calendar },
    { path: '/orders', name: 'orders', component: Orders },
    { path: '/customers', name: 'customers', component: Customers },
    { path: '/reports', name: 'reports', component: Reports },
    { path: '/form', name: 'form', component: Form },
    {
        path: '/inventory/add',
        component: Form,
        meta: { schema: 'inventory_items', endpoint: '/api/inventory' }
    },
    {
        path: '/customers/add',
        component: Form,
        meta: { schema: 'customers', endpoint: '/api/customers' }
    }
];

const router = createRouter({
    history: createWebHistory(), routes
});

export default router;