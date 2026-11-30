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
            <li><a href=""><b>Dashboard</b></a></li>
            <li><a href="">Inventory</a></li>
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
                <h2>Dashboard</h2>
                <p>Overview - Store operation</p>
            </div>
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
            <a href="" class="rounded custom-button"><b>Export report</b></a>
        </div>
    </div>
</template>