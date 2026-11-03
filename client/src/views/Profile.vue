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
    const error = ref('')

    const date_select = ref('all')
    const pic_select = ref()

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
            fetchWinRate()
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
                fetchWinRate()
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
                fetchWinRate()
            } catch (err) {
                error.value = err.message
            }
        }
    }

    const fetchWinRate = () => {
        let all = 0;
        let wins = 0;
        for (let i = 0; i < gamelogs.value.length; i++) {
            all = all + 1
            if(gamelogs.value[i].result == 1){
                wins = wins + 1
            }
        }

        return (wins / all)*100
    }

    const changeProfilePic = async () => {
        try {
            //avatarstore.avatar = 
            const res = await fetch('http://localhost:8000/user/avatar/'+pic_select.value, {
                    method: 'PUT',
                    headers: { 'Content-Type': 'application/json' ,
                                "Authorization": `Bearer ${logtok.get_decoded_token()}`
                    },
                    body: JSON.stringify(payload),
                })
            if (!res.ok) throw new Error('Failed to fetch stuff')
            gamelogs.value = await res.json()
        } catch (err) {
            error.value = err.message
            console.log(error.value)
        }
    }

    onMounted(() => {
        fetchPlayerDates()
        fetchGamelogs()
    })
</script>

<template>

<div>
    Greetings. You are...
    <div :style="{ 
                color: avatarstore.avatar_color,
                border: '1px solid ' + avatarstore.avatar_color,
                width: '150px',
                textAlign: 'center'
            }">
        <img :src="avatarstore.avatar">
        <br/>
        <span :style="{ 
                fontWeight: 'bold',
                fontSize: '20px'
            }">{{ logtok.get_decoded_token().sub }}</span>
        <br/>
        {{avatarstore.avatar_label}} {{ logtok.get_decoded_token().role }}
    </div>

    <br/>
    <br/>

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

<p>Win rate: {{ fetchWinRate() }}%</p>

<br/>
<br/>
Change profile picture:
<form>
    <select v-model="pic_select">
        <option :value=0>The Fool</option>
        <option :value=1>The Magican</option>
        <option :value=2>The High Priestess</option>
        <option :value=3>The Empress</option>
        <option :value=4>The Emperor</option>
        <option :value=5>The Hierophant</option>
        <option :value=6>The Lovers</option>
        <option :value=7>The Chariot</option>
        <option :value=8>Strength</option>
        <option :value=9>The Hermit</option>
        <option :value=10>Wheel of Fortune</option>
        <option :value=11>Justice</option>
        <option :value=12>The Hanged Man</option>
        <option :value=13>Death</option>
        <option :value=14>Temperance</option>
        <option :value=15>The Devil</option>
        <option :value=16>The Tower</option>
        <option :value=17>The Star</option>
        <option :value=18>The Moon</option>
        <option :value=19>The Sun</option>
        <option :value=20>Judgement</option>
        <option :value=21>The World</option>
        <option :value=22>Time</option>
        <option :value=23>The End</option>
    </select>
    <br/>
    <button v-on:click="changeProfilePic()">Change</button>
</form>


</template>

<style scoped>

</style>