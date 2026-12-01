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
                    <p>Customer ove</p>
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
                            <th>CUSTOMER</th>
                            <th>DETAILS</th>
                            <th>AMOUNT</th>
                            <th>STATUS</th>                        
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
                <RouterLink to=""><b>+ Add customer</b></RouterLink>                
            </div>
        </div>
    </div>
</template>