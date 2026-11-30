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
            <li><a href=""><b>Calendar</b></a></li>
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
                <h2>Rental Calendar</h2>
                <p>Overview - Availability and appointments</p>
            </div>
        </div>
        <div class="page-content">
            <h3>Upcoming Fittings & Pickups</h3>
            <p>Appointments linked to customer and rental booking.</p>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>TIME</th>
                            <th>CUSTOMER</th>
                            <th>ITEM</th>
                            <th>APPOINTMENT</th>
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
            <a href="" class="rounded custom-button"><b>+ Schedule appointment</b></a>
        </div>
    </div>
</template>