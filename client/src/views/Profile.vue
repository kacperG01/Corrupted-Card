<script setup>
    import { ref } from 'vue'
    import { jwtDecode } from "jwt-decode"
    import { useLoginTokenStore } from '@/store/logtoken'
    import { useAvatarStore } from '@/store/avatar'
    import { onBeforeMount, onMounted, onUpdated, onUnmounted, onErrorCaptured } from 'vue'

    const logtok = useLoginTokenStore()
    const avatarstore = useAvatarStore()

    const gamelogs = ref([])
    const playerdates = ref([])
    const loading = ref(false)
    const error = ref('all')

    const date_select = ref('')

    const fetchPlayerDates = async () => {
        loading.value = true
        try {
            const res = await fetch('http://localhost:8000/user/getcurrent/dates', {
                            method: 'GET',
                            headers: { 'Content-Type': 'application/json' ,
                                        "Authorization": `Bearer ${logtok.get_token()}`
                            }
                        })

            if (!res.ok) throw new Error('Failed to fetch stuff')
            playerdates.value = await res.json()
        } catch (err) {
            error.value = err.message
        } finally {
            loading.value = false
        }
    }

    const fetchGamelogs = async () => {
        loading.value = true
        try {
            const res = await fetch('http://localhost:8000/gameLog/read/byuser/'+logtok.get_decoded_token().id)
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

    const fetchByFilteredDates = async () => {
        if(date_select.value == "all")
        {
            try {
                const res = await fetch('http://localhost:8000/gameLog/read/byuser/'+logtok.get_decoded_token().id)
                if (!res.ok) throw new Error('Failed to fetch stuff')
                gamelogs.value = await res.json()
            } catch (err) {
                error.value = err.message
            }
        }
        else 
        {
            try {
                const res = await fetch('http://localhost:8000/gameLog/read/byuser/'+logtok.get_decoded_token().id+'/'+date_select.value)
                if (!res.ok) throw new Error('Failed to fetch stuff')
                gamelogs.value = await res.json()
            } catch (err) {
                error.value = err.message
            }
        }
    }

    onMounted(() => {
        fetchPlayerDates()
        fetchGamelogs()
    })
</script>

<template>

<div>
    <div :style="{ color: avatarstore.avatar_color }">
        <img :src="avatarstore.avatar">{{ logtok.get_decoded_token().sub }}<br/>{{avatarstore.avatar_label}}
    </div>

    <select v-model="date_select" @change="fetchByFilteredDates()">
        <option value="all">All-time</option>
        <option v-for="pd in playerdates" :value="pd.date">{{ pd.date }}</option>
    </select>

    <table>
        <tr>
            <th>Date</th>
            <th>Remaining vision tokens</th>
            <th>Remaining wish tokens</th>
            <th>Remaining truth tokens</th>
            <th>Result</th>
            <th>Corrupted card number</th>
        </tr>
        <tr v-for="gl in gamelogs"
            :key="gl.id">
            <td>{{ gl.game_date }}</td>
            <td>{{ gl.rt_vision }}</td>
            <td>{{ gl.rt_wish }}</td>
            <td>{{ gl.rt_truth }}</td>
            <td>{{ result_tooltip(gl.result) }}</td>
            <td>{{ gl.corrupted_card }}</td>
        </tr>
    </table>
</div>


</template>