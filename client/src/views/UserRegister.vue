<script setup>
    import { ref } from "vue"
    import axios from "axios"
    import { useRouter } from "vue-router"
    import { onBeforeMount, onMounted, onUpdated, onUnmounted, onErrorCaptured } from 'vue'

    const router = useRouter()

    const email = ref("")
    const username = ref("")
    const first_name = ref("")
    const last_name = ref("")
    const password = ref("")

    const register = async () => {
        try {
            const response = await axios.post(
                "http://localhost:8000/auth/user/create",
                {
                    email: email.value,
                    username: username.value,
                    first_name: first_name.value,
                    last_name: last_name.value,
                    password: password.value,
                    role: "user"
                }
            )

            console.log(response.data)

            router.push("/login")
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
    <input v-model="email" placeholder="Email">
    <input v-model="username" placeholder="Login">
    <input v-model="first_name" placeholder="Imię">
    <input v-model="last_name" placeholder="Nazwisko">
    <input v-model="password" type="password" placeholder="Hasło">

    <button @click="register">
        Zarejestruj
    </button>
</template>

  