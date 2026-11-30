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
            <li><a href="">Inventory</a></li>
            <li><a href="">Calendar</a></li>
            <li><a href="">Orders</a></li>
            <li><a href="">Customers</a></li>
            <li><a href=""><b>Reports</b></a></li>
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
            <a href="" class="rounded custom-button"><b>Export report</b></a>
        </div>
    </div>
</template>