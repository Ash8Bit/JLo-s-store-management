<script setup>
    import { ref, onMounted } from 'vue';
    import { RouterLink } from 'vue-router';

    const items = ref([]);
    const loading = ref(true);
    const error = ref(null);

    onMounted(async () => {
        try {
            const response = await fetch("http://localhost:5000/api/calendar");
            if (!response.ok) {
                throw new Error(`HTTP error: ${response.status}`); 
            }
            const data = await response.json();
            items.value = Array.isArray(data) ? data : [data];
        } catch (err) {
            error.value = err.message;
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
            <li><b>Calendar</b></li>
            <li><RouterLink to="/orders">Orders</RouterLink></li>
            <li><RouterLink to="/customers">Customers</RouterLink></li>
            <li><RouterLink to="/reports">Reports</RouterLink></li>
        </ul>
        <div class="aside-bottom-container">
            <p>Signed in as: </p>
            <p>user</p>
            <RouterLink to="/">Sign out</RouterLink>
        </div>
    </div>
    <div class="page-container">
        <div class="squared header-container">
            <button @click="toggle" id="burger">☰</button>
            <div>
                <h2>Rental Calendar</h2>
                <p>Overview - Appointments</p>
            </div>
            <div class="rounded admin">Admin</div>
        </div>
        <div class="page-content">
            <h3>Upcoming Fittings & Pickups</h3>
            <p>Appointments linked to customer and rental booking.</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>CUSTOMER</th>
                            <th>ITEM</th>
                            <th>APPOINTMENT</th>
                            <th>STATUS</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="item in items">
                            <td>{{ item.customer_name }}</td>
                            <td>{{ item.item_name }}</td>
                            <td>{{ item.scheduled_at }}</td>
                            <td>{{ item.status }}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <div class="rounded custom-button">
                <RouterLink to=""><b>+ Schedule appointment</b></RouterLink>                
            </div>   
        </div>
    </div>
</template>