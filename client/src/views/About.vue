<script setup>
    import { ref } from 'vue'
    import { onBeforeMount, onMounted, onUpdated, onUnmounted, onErrorCaptured } from 'vue'
    import { useRouter } from "vue-router"
    const router = useRouter()

    const boxtext = ref('')
    const inpCount = ref(0)
    var inpKey = ref('')

    const boxTouched = () => {
      boxtext.value = 'You opened the box. They came.'
      alert('You opened the box. They came.')
    }
    const getKey = (evt) => {
      inpKey = evt.key
    }
    const getKEy = () => {
      alert('E')
    }

onMounted(() => {
    if (!localStorage.getItem("token")) {
        router.push("/login")
    }
})
</script>

<template>
  <h1>About</h1>

  <p>©2026 CasTheDev</p>
  <p>All rights reserved</p>

</template>