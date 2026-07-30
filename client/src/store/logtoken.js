import {defineStore} from "pinia";
import { computed, ref } from 'vue'
import router from "@/router"
import { jwtDecode } from "jwt-decode"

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

    const get_decoded_token = () => {
        let token = localStorage.getItem("token")
        let decoded = jwtDecode(token)
        return decoded
    }

    const get_token = () => {
        let token = localStorage.getItem("token")
        return token
    }

    return {loggedIn, login, logout, get_token, get_decoded_token};
})