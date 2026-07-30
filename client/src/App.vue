<script setup>
import { useLoginTokenStore } from './store/logtoken'
import { useAvatarStore } from './store/avatar'
import { onBeforeMount, onMounted, onUpdated, onUnmounted, onErrorCaptured } from 'vue'

const logtok = useLoginTokenStore()
const avatarstore = useAvatarStore()

onMounted(() => {
  avatarstore.load_avatar(logtok.get_decoded_token().avatar)
  avatarstore.load_color(logtok.get_decoded_token().avatar)
  avatarstore.load_title(logtok.get_decoded_token().avatar)
})
</script>

<template>
  <nav v-if="logtok.loggedIn">
    <router-link to="/">Home</router-link> |
    <router-link to="/tarot">Play</router-link> |
    <router-link to="/about">About</router-link>|
    <router-link to="/profile">Profile</router-link>
    <img :src="avatarstore.avatar">
    <button v-on:click="logtok.logout()">Log out</button>
  </nav>
  <router-view />
</template>

<style scoped>
nav {
  border: 1px solid lime;
  width: 100%;
  text-align: center;
  margin-bottom: 25px;
}

img {
  width: 50px;
  height: 50px;
}
</style>
