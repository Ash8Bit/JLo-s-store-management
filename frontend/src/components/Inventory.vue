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
            <li><b>Inventory</b></li>
            <li><RouterLink to="/calendar">Calendar</RouterLink></li>
            <li><RouterLink to="/orders">Orders</RouterLink></li>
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
                <h2>Inventory</h2>
                <p>Overview - Inventory management</p>
            </div>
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
            <p>Inventory rules: retail products use aggregate SKU quantities; rental items use individual asset IDs and date-based availability.</p>
            <div class="rounded custom-button" style="margin-top: 1rem;">
                <RouterLink to=""><b>+ Add item</b></RouterLink>                
            </div>           
        </div>
    </div>
</template>