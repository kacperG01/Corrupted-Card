<script setup>
import { ref } from "vue"
import axios from "axios"
import { useRouter } from "vue-router"
import { onBeforeMount, onMounted, onUpdated, onUnmounted, onErrorCaptured } from 'vue'
import { useLoginTokenStore } from '../store/logtoken'

const logtok = useLoginTokenStore()

const router = useRouter()

const username = ref("")
const password = ref("")

const login = async () => {
    try {
        const params = new URLSearchParams()
        params.append("username", username.value)
        params.append("password", password.value)

        const response = await axios.post(
            "http://localhost:8000/auth/token",
            params,
            {
                headers: {
                    "Content-Type": "application/x-www-form-urlencoded"
                }
            }
        )

        logtok.login(response.data.access_token)
        router.push("/")
    }
    catch (error) {
        console.error(error)

        if (error.response) {
            console.log(error.response.data)
        }
    }
}

onMounted(() => {
    if (localStorage.getItem("token")) {
        router.push("/")
    }
})
</script>
<template>

<div>
    <h2>Login</h2>
    <form @submit.prevent="login">
        <div>
            <label for="username">Username:</label>
            <input type="text" id="username" v-model="username">
        </div>
        <div>
            <label for="password">Password:</label>
            <input type="password" id="password" v-model="password">
        </div>
        <button type="submit">Login</button>
    </form>
</div>

</template>