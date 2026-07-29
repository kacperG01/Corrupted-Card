<script setup>
import { useLoginTokenStore } from './store/logtoken'
const logtok = useLoginTokenStore()

</script>

<template>
  <nav v-if="logtok.loggedIn">
    <router-link to="/">Home</router-link> |
    <router-link to="/tarot">Play</router-link> |
    <router-link to="/about">About</router-link>|
    <router-link to="/profile">Profile</router-link>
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
</style>
