<script setup>
    import { ref } from 'vue'
    import { onBeforeMount, onMounted, onUpdated, onUnmounted, onErrorCaptured } from 'vue'
</script>

<template>
  <h1>Corrupted Card - A game of chance, risk and reward</h1>

  <h3>The fate has been disturbed!</h3>

  <p>A malicious spirit from a shadow realm has corrupted one of the Tarot cards! You have to find out which one it was and then correctly point it our, or else the balance of the world will collapse!</p>
  <p>Rules:</p>
  <ol>
    <li>You start the game with 8 reveal tokens, 3 wish tokens and 1 deduction token.</li>
    <li>Click on a card to spend a reveal token and flip it.</li>
    <li>Every time you reveal an uncorrupted card, another one will be highlighted to narrow your search (but only if it's not revealed).</li>
    <li>Once you reveal a corrupted card, you'll be able to guess which number it originally was.</li>
    <li>Each guess requires a deduction token.</li>
    <li>You will lose the game if you run out of reveal tokens or deduction tokens.</li>
    <li>If you guess correctly, you win.</li>
    <li>You may spend a wish token to ask the recently revealed card for help (but only the uncorrupted ones). Each card offers a different wish.</li>
  </ol>

</template>