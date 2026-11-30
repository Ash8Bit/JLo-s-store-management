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
            <li><a href=""><b>Orders</b></a></li>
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
                            <th>REFERENCE</th>
                            <th>CUSTOMER</th>
                            <th>ITEM</th>
                            <th>TYPE</th>
                            <th>DUE DATE</th>
                            <th>STATUS</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <a href="" class="rounded custom-button"><b>+ Create order</b></a>
        </div>
    </div>
</template>