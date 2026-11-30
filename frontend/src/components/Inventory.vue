<script setup>
import { ref } from 'vue'
import burger from '../assets/burger.png'
</script>

<template>
    <div class="squared aside-container">
        <ul>
            <li>
                <h1 class="highlighted">JLO'S STORE</h1>
                <p>STORE MANAGEMENT</p>
            </li>
            <li><a href="">Dashboard</a></li>
            <li><a href=""><b>Inventory</b></a></li>
            <li><a href="">Calendar</a></li>
            <li><a href="">Orders</a></li>
            <li><a href="">Customers</a></li>
            <li><a href="">Reports</a></li>
        </ul>
        <div class="aside-bottom-container">
            <p>Signed in as: </p>
            <p>user</p>
            <a href="">Log out</a>
        </div>
    </div>
    <div class="page-container">
        <div class="squared header-container">
            <img :src="burger" id="burger" alt="burger menu" />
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
            <a href="" class="rounded custom-button"><b>+ Add item</b></a>
        </div>
    </div>
</template>