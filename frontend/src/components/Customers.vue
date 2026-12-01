<script setup>
    import { ref, onMounted } from 'vue';
    import { RouterLink } from 'vue-router';

    const items = ref([]);
    const loading = ref(true);
    const error = ref(null);

    onMounted(async () => {
        try {
            const response = await fetch("http://localhost:5000/api/customers");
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
            <li><RouterLink to="/calendar">Calendar</RouterLink></li>
            <li><RouterLink to="/orders">Orders</RouterLink></li>
            <li><b>Customers</b></li>
            <li><RouterLink to="/reports">Reports</RouterLink></li>
        </ul>
        <div class="aside-bottom-container">
            <p>Signed in as: </p>
            <p>user</p>
            <RouterLink to="/">Log out</RouterLink>
        </div>
    </div>
    <div class="page-container">
        <div class="squared header-container">
            <button @click="toggle" id="burger">☰</button>
            <div>
                <h2>Customer Profiles</h2>
                <p>Overview - Customer info</p>
            </div>
        </div>
        <div class="page-content">
            <h3>Customer Overview</h3>
            <p>Keep customer details, purchases and rental history organized.</p>
            <div class="metric-wrapper">
                <div class="rounded metric-container">
                    <p>Customer</p>
                    <p><b>value</b></p>
                </div>
                <div class="rounded metric-container">
                    <p>ACTIVE RENTALS</p>
                    <p><b>value</b></p>                </div>
                <div class="rounded metric-container">
                    <p>LOW STOCK ITEMS</p>
                    <p><b>value</b></p>                </div>
                <div class="rounded metric-container">
                    <p>PENDING ORDERS</p>
                    <p><b>value</b></p>                </div>
            </div>
            <h3>Customer Directory</h3>
            <p>Customer list.</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>TIME</th>
                            <th>CUSTOMER</th>
                            <th>PHONE</th>
                            <th>EMAIL</th>
                            <th>STATUS</th>                        
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="item in items">
                            <td>{{ item.created_at }}</td>
                            <td>{{ item.full_name }}</td>
                            <td>{{ item.phone }}</td>
                            <td>{{ item.email }}</td>
                            <td>{{ item.status }}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <div class="rounded custom-button" style="margin-top: 1rem;">
                <RouterLink to=""><b>+ Add customer</b></RouterLink>                
            </div>
        </div>
    </div>
</template>