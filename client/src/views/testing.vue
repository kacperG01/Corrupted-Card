<script setup>
    import { ref } from 'vue'
    import { onBeforeMount, onMounted, onUpdated, onUnmounted, onErrorCaptured } from 'vue'
    import { jwtDecode } from "jwt-decode"
    import { useCounterStore } from '@/store/counter'
    import { storeToRefs } from 'pinia'

    const store = useCounterStore()
</script>

<template>

<p>{{ store.count }}</p>

<button @click="store.inc()">+</button>
<button @click="store.dec()">-</button>

<p>{{ store.count_dbl }}</p>

</template>