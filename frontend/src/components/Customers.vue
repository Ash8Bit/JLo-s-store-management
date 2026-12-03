<script setup>
    import { ref, onMounted } from 'vue';
    import { RouterLink, useRouter } from 'vue-router';

    const router = useRouter();

    const user = ref(null);
    const metrics = ref([]);
    const customers = ref([]);
    const loading = ref(true);
    const error = ref(null);

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000';

    onMounted(async () => {
        try {
            const response = await fetch(`${API_URL}/api/customers`, {
                method: "GET",
                credentials: "include"
            });
            if (!response.ok) {
                throw new Error(`HTTP error: ${response.status}`); 
            }
            const data = await response.json();
            user.value = data.user;
            metrics.value = data.metrics;
            customers.value = Array.isArray(data.customers) ? data.customers : [data.customers];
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
            <li><RouterLink to="/dashboard">Dashboard</RouterLink></li>
            <li><RouterLink to="/inventory">Inventory</RouterLink></li>
            <li><RouterLink to="/calendar">Calendar</RouterLink></li>
            <li><RouterLink to="/orders">Orders</RouterLink></li>
            <li><b>Customers</b></li>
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
                <h2>Customer Profiles</h2>
                <p>Overview - Customer info</p>
            </div>
            <div v-if="user?.role === 'admin'" class="rounded admin">Admin</div>
            <div v-else class="rounded staff">Staff</div>
            <button @click="toggle" id="burger">☰</button>
        </div>
        <div class="page-content">
            <h3>Customer Overview</h3>
            <p>Keep customer details, purchases and rental history organized.</p>
            <div class="metric-wrapper">
                <div class="rounded metric-container">
                    <p>Total Customers</p>
                    <p>
                        <b v-if="metrics?.total_customers">{{metrics?.total_customers}}</b>
                        <b v-else>0</b>
                    </p>
                </div>
                <div class="rounded metric-container">
                    <p>New this Month</p>
                    <p>
                        <b v-if="metrics?.new_this_month">{{metrics?.new_this_month}}</b>
                        <b v-else>0</b>
                    </p>                
                </div>
                <div class="rounded metric-container">
                    <p>Repeat Customers</p>
                    <p>
                        <b v-if="metrics?.repeat_customer">{{metrics?.repeat_customer}}</b>
                        <b v-else>0</b>
                    </p>                
                </div>
                <div class="rounded metric-container">
                    <p>Top Customer</p>
                    <p>
                        <b v-if="metrics?.top_customer">{{metrics?.top_customer.full_name}}</b>
                        <b v-else>0</b>
                    </p>                
                </div>
            </div>
            <h3>Customer Directory</h3>
            <p>Customer list.</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>CUSTOMER</th>
                            <th>ADDRESS</th>
                            <th>PHONE NUMBER</th>
                            <th>AMOUNT</th>
                            <th>STATUS</th>                        
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="customer in customers">
                            <td>{{ customer.full_name }}</td>
                            <td>{{ customer.address }}</td>
                            <td>{{ customer.phone_number }}</td>
                            <td>{{ customer.total_amount }}</td>
                            <td>{{ customer.status }}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <div class="rounded custom-button">
                <RouterLink to=""><b>Export Report</b></RouterLink>                
            </div>
        </div>
    </div>
</template>