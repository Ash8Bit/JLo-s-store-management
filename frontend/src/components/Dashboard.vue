<script setup>
import { ref } from 'vue'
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
            <h2>Dashboard</h2>
            <p>Overview - Store operation</p>
        </div>
        <div class="page-content">
            <h3>Page Content</h3>
            <div class="metric-wrapper">
                <div class="rounded metric-container">
                    <p>value</p>
                </div>
                <div class="rounded metric-container">
                    <p>value</p>
                </div>
                <div class="rounded metric-container">
                    <p>value</p>
                </div>
                <div class="rounded metric-container">
                    <p>value</p>
                </div>
            </div>
            <h3>Page Content</h3>
            <div class="rounded table-wrapper">
                <table>
                    <thead>
                        <tr>
                            <th>something</th>
                            <th>something</th>
                            <th>something</th>
                            <th>something</th>
                            <th>something</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td>something</td>
                            <td>this is an extremely long data</td>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                        </tr>
                        <tr>
                            <td>something</td>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                            <td>data</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            <a href="" class="rounded custom-button"><b>Click Me</b></a>
        </div>
    </div>
</template>