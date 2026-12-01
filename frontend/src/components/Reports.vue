<script setup>
    import { RouterLink } from 'vue-router';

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
            <p>user</p>
            <RouterLink to="/">Sign out</RouterLink>
        </div>
    </div>
    <div class="page-container">
        <div class="squared header-container">
            <button @click="toggle" id="burger">☰</button>
            <div>
                <h2>Reports</h2>
                <p>Overview - Business performance</p>
            </div>
            <div class="rounded admin">Admin</div>
        </div>
        <div class="page-content">
            <h3>Business Reports</h3>
            <p>Review retail and rental revenue.</p>
            <div class="metric-wrapper">
                <div class="rounded metric-container">
                    <p>TOTAL COMPLETED SALES</p>
                    <p><b>value</b></p>
                </div>
                <div class="rounded metric-container">
                    <p>COSTS</p>
                    <p><b>value</b></p>                </div>
                <div class="rounded metric-container">
                    <p>GROSS PROFIT</p>
                    <p><b>value</b></p>                </div>
                <div class="rounded metric-container">
                    <p>COMPLETED TRANSACTIONS</p>
                    <p><b>value</b></p>                </div>
            </div>
            <div class="reports-wrapper">
                <div class="rounded reports-container">
                    <h4>Revenue Distribution</h4>
                    <p>Dresses</p>
                    <div class="rounded bar" style="width: 25%;"></div>
                    <p>Rental</p>
                    <div class="rounded bar" style="width: 25%;"></div>
                    <p>Accessories</p>
                    <div class="rounded bar" style="width: 25%;"></div>
                    <p>Others</p>
                    <div class="rounded bar" style="width: 25%;"></div>
                </div>
                <div class="rounded reports-container">
                    <h4>Top 10 Selling</h4>
                    <ol>
                        <li>value</li>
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