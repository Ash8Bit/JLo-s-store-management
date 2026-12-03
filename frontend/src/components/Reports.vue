<script setup>
    import { ref, onMounted } from 'vue';
    import { RouterLink, useRouter } from 'vue-router';

    const router = useRouter();

    const user = ref(null);
    const metrics = ref(null);
    const reports = ref([]);
    const loading = ref(true);
    const error = ref(null);

    const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000';

    onMounted(async () => {
        try {
            const response = await fetch(`${API_URL}/api/reports`, {
                method: "GET",
                credentials: "include"
            });
            if (!response.ok) {
                throw new Error(`HTTP error: ${response.status}`); 
            }
            const data = await response.json();
            user.value = data.user;
            metrics.value = data.metrics;
            reports.value = data.reports;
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
            <li><RouterLink to="/customers">Customers</RouterLink></li>
            <li><b>Reports</b></li>
        </ul>
        <div class="aside-bottom-container">
            <p>Signed in as: </p>
            <p>{{ user?.name }}</p>
            <RouterLink to="/">Sign out</RouterLink>
        </div>
    </div>
    <div class="page-container">
        <div class="squared header-container">
            <div>
                <h2>Reports</h2>
                <p>Overview - Business performance</p>
            </div>
            <div v-if="user?.role === 'admin'" class="rounded admin">Admin</div>
            <div v-else class="rounded staff">Staff</div>
            <button @click="toggle" id="burger">☰</button>
        </div>
        <div class="page-content">
            <h3>Business Reports</h3>
            <p>Review retail and rental revenue.</p>
            <div class="metric-wrapper">
                <div class="rounded metric-container">
                    <p>TOTAL COMPLETED SALES</p>
                    <p>
                        <b v-if="metrics?.total_sales">{{metrics?.total_sales}}</b>
                        <b v-else>0</b>
                    </p>
                </div>
                <div class="rounded metric-container">
                    <p>TOTAL COSTS</p>
                    <p>
                        <b v-if="metrics?.total_cost">₱{{metrics?.total_cost.sum}}</b>
                        <b v-else>0</b>
                    </p>                
                </div>
                <div class="rounded metric-container">
                    <p>GROSS PROFIT</p>
                    <p>
                        <b v-if="metrics?.gross_profit">₱{{metrics?.gross_profit["?column?"]}}</b>
                        <b v-else>0</b>
                    </p>                
                </div>
                <div class="rounded metric-container">
                    <p>COMPLETED TRANSACTIONS</p>
                    <p>
                        <b v-if="metrics?.completed_transactions">{{metrics?.completed_transactions}}</b>
                        <b v-else>0</b>
                    </p>                
                </div>
            </div>
            <div class="reports-wrapper">
                <div class="rounded reports-container">
                    <h4>Revenue Distribution</h4>
                    <p>Dresses</p>
                    <div class="rounded bar" :style="{ width: `${reports.dress}%` }"></div>
                    <p>Rental</p>
                    <div class="rounded bar" :style="{ width: `${reports.rental}%` }"></div>
                    <p>Accessories</p>
                    <div class="rounded bar" :style="{ width: `${reports.accessories}%` }"></div>
                    <p>Others</p>
                    <div class="rounded bar" :style="{ width: `${reports.others}%` }"></div>
                </div>
                <div class="rounded reports-container">
                    <h4>Top 10 Selling</h4>
                    <ol>
                        <li v-for="item in reports.top_selling">{{item.name}}</li>
                    </ol>
                </div>
            </div>
            <div class="rounded custom-button">
                <RouterLink to=""><b>Export report</b></RouterLink>                
            </div>          
            <p>Use date and category filters to review store performance. Export monthly sales, inventory, rental, and payment summaries.</p>
        </div>
    </div>
</template>