<script setup>
  const isTokenValid = () => {
    const token = localStorage.getItem("token")

    if (!token) {
      return false
    }
    return true
  }

  const logOut = () => {
    localStorage.removeItem("token")
  }
</script>

<template>
  <nav v-if="isTokenValid()">
    <router-link to="/">Home</router-link> |
    <router-link to="/tarot">Play</router-link> |
    <router-link to="/about">About</router-link>|
    <router-link to="/profile">Profile</router-link>
    <button v-on:click="logOut()">Log out</button>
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
