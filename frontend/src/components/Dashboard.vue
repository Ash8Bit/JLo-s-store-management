<script setup>
    import { ref, onMounted } from 'vue';
    import { RouterLink, useRouter } from 'vue-router';

    const router = useRouter();

    const user = ref(null);
    const tokens = ref([]);
    const loading = ref(true);
    const error = ref(null);

    onMounted(async () => {
        try {
            const response = await fetch("http://localhost:5000/api/dashboard", {
                method: "GET",
                credentials: "include"
            });
            if (!response.ok) {
                throw new Error(`HTTP error: ${response.status}`); 
            }
            const data = await response.json();
            user.value = data.user;
            tokens.value = Array.isArray(data) ? data : [data];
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
            <button @click="toggle" id="burger">☰</button>
            <div>
                <h2>Dashboard</h2>
                <p>Overview - Store operation</p>
            </div>
            <div v-if="user?.role === 'admin'" class="rounded admin">Admin</div>
            <div v-else class="rounded staff">Staff</div>
        </div>
        
        <div class="page-content">
            <h3>Good morning, JLo</h3>
            <p>Heres today's update</p>
            <div class="metric-wrapper">
                <div class="rounded metric-container">
                    <p>RETAIL SALES TODAY</p>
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
            <h3>Attention Needed</h3>
            <p>Important update from inventory and rental operations</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>ALERT</th>
                            <th>ITEM / CUSTOMER</th>
                            <th>STATUS</th>
                            <th>ACTION</th>                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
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
                            <th>DATE</th>
                            <th>TOTAL</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <div class="rounded custom-button">
                <RouterLink to=""><b>Export report</b></RouterLink>                
            </div>   
        </div>
    </div>
</template>