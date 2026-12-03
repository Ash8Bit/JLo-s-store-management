<script setup>
    import { ref, onMounted } from 'vue';
    import { RouterLink, useRouter } from 'vue-router';

    const router = useRouter();

    const user = ref(null);
    const items = ref([]);
    const loading = ref(true);
    const error = ref(null);

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000';

    onMounted(async () => {
        try {
            const response = await fetch(`${API_URL}/api/inventory`, {
                method: "GET",
                credentials: "include"
            });
            if (!response.ok) {
                throw new Error(`HTTP error: ${response.status}`); 
            }
            const data = await response.json();
            user.value = data.user;
            items.value = Array.isArray(data.list) ? data.list : [data.list];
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
            <li><b>Inventory</b></li>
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
                <h2>Inventory</h2>
                <p>Overview - Inventory management</p>
            </div>
            <div v-if="user?.role === 'admin'" class="rounded admin">Admin</div>
            <div v-else class="rounded staff">Staff</div>
            <button @click="toggle" id="burger">☰</button>
        </div>
        <div class="page-content">
            <h3>Inventory Management</h3>
            <p>Track retail SKUs and serialized assets.</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>ITEM / SKU</th>
                            <th>TYPE</th>
                            <th>AVAILABLE</th>
                            <th>THRESHOLD / STATE</th>
                            <th>CHANNEL STATUS</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="item in items">
                            <td>{{item.name}}</td>
                            <td>{{item.item_type}}</td>
                            <td>{{item.available_qty}}</td>
                            <td>{{item.rental_state}}</td>
                            <td>{{item.channel_status}}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <p>Inventory rules: retail products use aggregate SKU quantities; rental items use individual asset IDs and date-based availability.</p>
            <div class="rounded custom-button">
                <RouterLink to=""><b>Export Report</b></RouterLink>                
            </div>           
        </div>
    </div>
</template>