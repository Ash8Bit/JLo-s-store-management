<script setup>
    import { RouterLink } from 'vue-router';
</script>

<template>
    <div class="login-wrapper">
        <div class="rounded login-hero">
            <h1>JOL'S BOUTIQUE STORE</h1>
            <h2>A more organized way to manage your boutique.</h2>
            <p>Manage inventory, rentals, bookings, orders, and customers in one place.</p>
        </div>
        <div class="rounded login-container">
            <h2 class="highlighted">JLO'S STORE MANAGEMENT</h2>
            <p>Sign in to manage boutique store</p>
            <form action="">
                <input type="text" placeholder="Email or Username" class="rounded" required><br /><br />
                <input type="text" placeholder="Email or Username" class="rounded" required><br /><br />
                <input type="checkbox" value="save">
                <label for="remember">Remember me</label>
                <RouterLink to="" style="position: absolute; right: 2.5rem;" class="special-text">Forgot password?</RouterLink><br /><br />
                <input type="submit" value="Sign In" class="custom-button">
            </form><br />
            <p style="text-align: center;"><b>Authorized staff only!</b></p>
            <RouterLink to="/dashboard">Proceed</RouterLink> 
        </div>
    </div>
</template>