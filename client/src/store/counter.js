import {defineStore} from "pinia";
import { computed, ref } from 'vue'

export const useCounterStore = defineStore('counter', () => {
    const count = ref(0);
    const count_dbl = computed(() => {
        return count.value * 2;
    });

    const inc = () => {
        count.value++;
    };
    const dec = () => {
        count.value--;
    };

    return {count, inc, dec, count_dbl};
})