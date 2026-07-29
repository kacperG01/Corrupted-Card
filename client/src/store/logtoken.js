import {defineStore} from "pinia";
import { computed, ref } from 'vue'
import router from "@/router"

export const useLoginTokenStore = defineStore('logtoken', () => {

    //Coś jak const loggedIn = ref(localStorage.getItem("token") !== null)
    const loggedIn = ref(!!localStorage.getItem("token"))
    
    const login = (token) => {
        localStorage.setItem("token", token)
        loggedIn.value = true
    }

    const logout = () => {
        localStorage.removeItem("token")
        loggedIn.value = false
        router.push("/login")
    }

    return {loggedIn, login, logout};
})