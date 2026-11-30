import { createApp } from 'vue'
import './style.css'
import App from './App.vue'

createApp(App).mount('#app')

const burgerBtn = document.getElementById("burger")
const menu = document.querySelector(".aside-container");

burgerBtn.addEventListener("click", () => {
    menu.classList.toggle("is-open");
});

