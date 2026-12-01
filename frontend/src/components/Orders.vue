<script setup>
    import { ref, onMounted } from 'vue';
    import { RouterLink } from 'vue-router';

    const items = ref([]);
    const loading = ref(true);
    const error = ref(null);

    onMounted(async () => {
        try {
            const response = await fetch("http://localhost:5000/api/orders");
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

    console.log(items)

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
            <p>user</p>
            <RouterLink to="/">Log out</RouterLink>
        </div>
    </div>
    <div class="page-container">
        <div class="squared header-container">
            <button @click="toggle" id="burger">☰</button>
            <div>
                <h2>Orders & Rentals</h2>
                <p>Overview - Transaction tracking</p>
            </div>
        </div>
        <div class="page-content">
            <h3>Orders and Rental Tracking</h3>
            <p>Monitor retail fulfillment, active rentals, returns, and overdue items.</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>TIME</th>
                            <th>REFERENCE</th>
                            <th>CUSTOMER</th>
                            <th>TYPE</th>
                            <th>DUE DATE</th>
                            <th>STATUS</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr v-for="item in items">
                            <td>{{ item.created_at }}</td>
                            <td>{{ item.reference_code }}</td>
                            <td>{{ item.full_name }}</td>
                            <td>{{ item.order_type }}</td>
                            <td v-if="item.due_date === null">None</td>
                            <td v-else>{{ item.due_date }}</td>
                            <td>{{ item.status }}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <div class="rounded custom-button" style="margin-top: 1rem;">
                <RouterLink to=""><b>+ Create order</b></RouterLink>                
            </div>   
        </div>
    </div>
</template>