<script setup>
    import { ref, onMounted } from 'vue';
    import { RouterLink, useRouter } from 'vue-router';

    const router = useRouter();

    const user = ref(null);
    const orders = ref([]);
    const loading = ref(true);
    const error = ref(null);

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000';

    onMounted(async () => {
        try {
            const response = await fetch(`${API_URL}:5000/api/orders`, {
                method: "GET",
                credentials: "include"
            });
            if (!response.ok) {
                throw new Error(`HTTP error: ${response.status}`); 
            }
            const data = await response.json();
            user.value = data.user;
            orders.value = Array.isArray(data.orders) ? data.orders : [data.orders];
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
            <li><b>Orders</b></li>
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
                <h2>Orders & Rentals</h2>
                <p>Overview - Transaction tracking</p>
            </div>
            <div v-if="user?.role === 'admin'" class="rounded admin">Admin</div>
            <div v-else class="rounded staff">Staff</div>
            <button @click="toggle" id="burger">☰</button>
        </div>
        <div class="page-content">
            <h3>Orders and Rental Tracking</h3>
            <p>Monitor retail fulfillment, active rentals, returns, and overdue items.</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>REFERENCE</th>
                            <th>CUSTOMER</th>
                            <th>ITEM</th>
                            <th>TYPE</th>
                            <th>DUE DATE</th>
                            <th>STATUS</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="order in orders">
                            <td>{{ order.reference_code }}</td>
                            <td>{{ order.full_name }}</td>
                            <td>{{ order.name }}</td>
                            <td>{{ order.order_type }}</td>
                            <td v-if="order.due_date === null">None</td>
                            <td v-else>{{ order.due_date }}</td>
                            <td>{{ order.status }}</td>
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