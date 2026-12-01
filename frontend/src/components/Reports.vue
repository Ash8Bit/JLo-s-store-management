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
            <RouterLink to="/">Log out</RouterLink>
        </div>
    </div>
    <div class="page-container">
        <div class="squared header-container">
            <button @click="toggle" id="burger">☰</button>
            <div>
                <h2>Reports</h2>
                <p>Overview - Business performance</p>
            </div>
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
            <h3>Top 10 Performing Items</h3>
            <p>Performance summary.</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>ALERT</th>
                            <th>ITEM / CUSTOMER</th>
                            <th>STATUS</th>
                            <th>ACTION</th>                        
                        </tr>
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
            <div class="rounded custom-button" style="margin-top: 1rem;">
                <RouterLink to=""><b>Export report</b></RouterLink>                
            </div>          
        </div>
    </div>
</template>