<script setup>
    import { ref, onMounted } from "vue";
    import { RouterLink, useRouter } from 'vue-router';

    const router = useRouter();

    const identifier = ref('');
    const password = ref('');
    const rememberMe = ref(false);
    const errorMessage = ref('');
    const isSubmitting = ref(false);

    async function handleLogin() {
        errorMessage.value = '';
        isSubmitting.value = true;

        try {
            const response = await fetch('http://localhost:5000/api/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                credentials: 'include', // Sends/receives session cookies if using Flask-Login / sessions
                body: JSON.stringify({
                    identifier: identifier.value,
                    password: password.value,
                    remember_me: rememberMe.value,
                }),
            });

            const data = await response.json();

            if (!response.ok) {
                errorMessage.value = data.error || 'Invalid credentials.';
                return;
            }

            // Optional: if your Flask API returns a token, store it before navigating
            if (data.token) {
                localStorage.setItem('auth_token', data.token);
            }
            console.log(data)
            router.push('/dashboard');
        } catch (err) {
            errorMessage.value = 'Unable to connect to the server.';
        } finally {
            isSubmitting.value = false;
        }
    }
</script>

<template>
    <div class="login-wrapper">
        <div class="rounded login-hero">
            <h1>JLO'S BOUTIQUE STORE</h1>
            <h2>A more organized way to manage your boutique.</h2>
            <p>Manage inventory, rentals, bookings, orders, and customers in one place.</p>
        </div>
        <div class="rounded login-container">
            <h2 class="highlighted">JLO'S STORE MANAGEMENT</h2>
            <p>Sign in to manage boutique store</p>
            <form @submit.prevent="handleLogin">
                <input 
                    v-model="identifier"
                    type="text" 
                    placeholder="Email or Username" 
                    class="rounded" 
                    required 
                /><br /><br />
                <input 
                    v-model="password"
                    type="password" 
                    placeholder="Email or Username" 
                    class="rounded" 
                    required
                /><br /><br />
                <input type="checkbox" v-model="rememberMe">
                <label for="remember">Remember me</label>
                <RouterLink to="" style="position: absolute; right: 2.5rem;" class="special-text">Forgot password?</RouterLink><br /><br />
                <input type="submit" value="Sign In" class="custom-button" :disabled="isSubmitting">
            </form><br />
            <p v-if="errorMessage" style="color: red; text-align: center;">{{ errorMessage }}</p>
            <p style="text-align: center;"><b>Authorized staff only!</b></p>
        </div>
    </div>
</template>