<script setup>
    import { ref, onMounted } from 'vue';
    import { RouterLink, useRouter } from 'vue-router';

    const router = useRouter();

    const user = ref(null);
    const metrics = ref(null);
    const attentions = ref([]);
    const activities = ref([])
    const loading = ref(true);
    const error = ref(null);

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000';

    onMounted(async () => {
        try {
            const response = await fetch(`${API_URL}/api/dashboard`, {
                method: "GET",
                credentials: "include"
            });
            if (!response.ok) {
                throw new Error(`HTTP error: ${response.status}`); 
            }
            const data = await response.json();
            user.value = data.user;
            metrics.value = data.metrics;
            attentions.value = Array.isArray(data.attention) ? data.attention : [data.attention];
            activities.value = Array.isArray(data.activities) ? data.activities : [data.activities];
        } catch (err) {
            error.value = err.message;
            router.push('/');
        } finally {
            loading.value = false;
        }
    });
    
    const toggle = () => {
        const burgerBtn = document.getElementById("burger");
        const menu = document.querySelector(".aside-container");

        burgerBtn.addEventListener("click", () => {
            menu.classList.toggle("is-open");
        });
    }
</script>

<template>
    <div class="squared aside-container">
        <ul>
            <li>
                <h1 class="highlighted">JLO'S STORE</h1>
                <p>STORE MANAGEMENT</p>
            </li>
            <li><b>Dashboard</b></li>
            <li><RouterLink to="/inventory">Inventory</RouterLink></li>
            <li><RouterLink to="/calendar">Calendar</RouterLink></li>
            <li><RouterLink to="/orders">Orders</RouterLink></li>
            <li><RouterLink to="/customers">Customers</RouterLink></li>
            <li><RouterLink to="/reports">Reports</RouterLink></li>
        </ul>
        <div class="aside-bottom-container">
            <p>Signed in as: </p>
            <p>{{user?.name}}</p> 
            <RouterLink to="/">Sign out</RouterLink>
        </div>
    </div>
    <div class="page-container">
        <div class="squared header-container">
            <div>
                <h2>Dashboard</h2>
                <p>Overview - Store operation</p>
            </div>
            <div v-if="user?.role === 'admin'" class="rounded admin">Admin</div>
            <div v-else class="rounded staff">Staff</div>
            <button @click="toggle" id="burger">☰</button>
        </div>
        
        <div class="page-content">
            <h3>Good morning, JLo</h3>
            <p>Heres today's update</p>
            <div class="metric-wrapper">
                <div class="rounded metric-container">
                    <p>RETAIL SALES TODAY</p>
                    <p>
                        <b v-if="metrics?.retail_sales_today">{{metrics?.retail_sales_today}}</b>
                        <b v-else>0</b>
                    </p>
                </div>
                <div class="rounded metric-container">
                    <p>ACTIVE RENTALS</p>
                    <p>
                        <b v-if="metrics?.active_rentals">{{metrics?.active_rentals}}</b>
                        <b v-else>0</b>
                    </p>                </div>
                <div class="rounded metric-container">
                    <p>LOW STOCK ITEMS</p>
                    <p>
                        <b v-if="metrics?.low_stock_items">{{metrics?.low_stock_items}}</b>
                        <b v-else>0</b>
                    </p>                </div>
                <div class="rounded metric-container">
                    <p>PENDING ORDERS</p>
                    <p>
                        <b v-if="metrics?.pending_orders">{{metrics?.pending_orders}}</b>
                        <b v-else>0</b>
                    </p>                </div>
            </div>
            <h3>Attention Needed</h3>
            <p>Important update from inventory and rental operations</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>ALERT</th>
                            <th>ITEM / CUSTOMER</th>
                            <th>STATUS</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="attention in attentions">
                            <td>{{ attention.reference_code }}</td>
                            <td>{{ attention.name }}</td>
                            <td>{{ attention.status }}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <h3>Recent Activities</h3>
            <p>Latest transaction</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>TRANSACTION</th>
                            <th>CUSTOMER</th>
                            <th>TYPE</th>
                            <th>DUE DATE</th>
                            <th>TOTAL</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="activity in activities">
                            <td>{{activity.reference_code}}</td>
                            <td>{{activity.full_name}}</td>
                            <td>{{activity.order_type}}</td>
                            <td v-if="activities?.due_date">{{activity.due_date}}</td>
                            <td v-else>None</td>
                            <td>₱{{activity.total_amount}}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
                <div style="display: flex; gap: 1rem;">
                    <div class="rounded custom-button">
                    <RouterLink to="/inventory/add"><b>+ Add Item</b></RouterLink>                
                </div> 
                <div class="rounded custom-button">
                    <RouterLink to="/customers/add"><b>+ Add Customer</b></RouterLink>                
                </div> 
            </div>
        </div>
    </div>
</template>