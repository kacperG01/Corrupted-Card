<script setup>
    import { ref } from 'vue'
    import { onBeforeMount, onMounted, onUpdated, onUnmounted, onErrorCaptured } from 'vue'
    import { useRouter } from "vue-router"
    import { jwtDecode } from "jwt-decode"
    const router = useRouter()

    const token = localStorage.getItem("token")
    const decoded = jwtDecode(token)
    console.log(token)
    console.log(decoded)

    const gamelogs = ref([])
    const loading = ref(false)
    const error = ref('')


    const fetchGamelogs = async () => {
        loading.value = true
        try {
            const res = await fetch('http://localhost:8000/gameLog/read/all')
            if (!res.ok) throw new Error('Failed to fetch stuff')
            gamelogs.value = await res.json()
        } catch (err) {
            error.value = err.message
        } finally {
            loading.value = false
        }
    }

    const result_tooltip = (idx) => {
        switch(idx){
            default:
                return "Failure"
            case 1:
                return "Success"
            case 2:
                return "Ending"
        }
    }

    onMounted(fetchGamelogs)
</script>

<template>

<div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
    <div
    v-for="gl in gamelogs"
    :key="gl.id">{{ gl.game_date }} - {{ gl.rt_vision }} - {{ gl.rt_wish }} - {{ gl.rt_truth }} - {{ result_tooltip(gl.result) }} - {{ gl.corrupted_card }}</div>
</div>


</template>