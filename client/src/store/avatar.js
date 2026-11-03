import {defineStore} from "pinia";
import { computed, ref } from 'vue'
import router from "@/router"

export const useAvatarStore = defineStore('avatar', () => {

    const image_list = ref([
          {lbl: 'The curious',      txtclr: 'palevioletred', filesrc:   "/images/0_fool.png"},
          {lbl: 'The magical',      txtclr: 'blueviolet', filesrc:      "/images/1_magican.png"},
          {lbl: 'The devoted',      txtclr: 'aquamarine', filesrc:      "/images/2_hp.png"},
          {lbl: 'The noble',        txtclr: 'turquoise', filesrc:       "/images/3_empress.png"},
          {lbl: 'The majestic',     txtclr: 'seagreen', filesrc:        "/images/4_emperor.png"},
          {lbl: 'The dedicated',    txtclr: 'slateblue', filesrc:       "/images/5_hiero.png"},
          {lbl: 'The enamoured',    txtclr: 'pink', filesrc:            "/images/6_lovers.png"},
          {lbl: 'The swift',        txtclr: 'powderblue', filesrc:      "/images/7_chariot.png"},
          {lbl: 'The strong',       txtclr: 'magenta', filesrc:         "/images/8_strength.png"},
          {lbl: 'The wise',         txtclr: 'midnightblue', filesrc:    "/images/9_hermit.png"},
          {lbl: 'The lucky',        txtclr: 'hotpink', filesrc:         "/images/10_wof.png"},
          {lbl: 'The righteous',    txtclr: 'skyblue', filesrc:         "/images/11_justice.png"},
          {lbl: 'The mysterious',   txtclr: 'rosybrown', filesrc:       "/images/12_hangedman.png"},
          {lbl: 'The grim',         txtclr: 'gray', filesrc:            "/images/13_death.png"},
          {lbl: 'The abstemious',   txtclr: 'wheat', filesrc:           "/images/14_temperance.png"},
          {lbl: 'The desperate',    txtclr: 'red', filesrc:             "/images/15_devil.png"},
          {lbl: 'The grandiose',    txtclr: 'firebrick', filesrc:       "/images/16_tower.png"},
          {lbl: 'The starstruck',   txtclr: 'white', filesrc:           "/images/17_star.png"},
          {lbl: 'The lonely',       txtclr: 'cadetblue', filesrc:       "/images/18_moon.png"},
          {lbl: 'The radiant',      txtclr: 'yellow', filesrc:          "/images/19_sun.png"},
          {lbl: 'The zealous',      txtclr: 'crimson', filesrc:         "/images/20_judgement.png"},
          {lbl: 'The benevolent',   txtclr: 'lime', filesrc:            "/images/21_world.png"},
          {lbl: 'The wandering',    txtclr: 'goldenrod', filesrc:       "/images/22_time.png"},
          {lbl: 'The world-ending', txtclr: 'grey', filesrc:            "/images/23_ending.png"}//,
        //{lbl: 'The unknown',      txtclr: 'black', filesrc:           "/images/x_me.png"},
        ])


    const avatar = ref("/images/x_me.png")
    const avatar_label = ref("The unknown")
    const avatar_color = ref("black")

    const load_avatar = (aid) => {
        avatar.value = image_list.value[aid].filesrc
        //console.log(avatar.value)
    }
    const load_title = (aid) => {
        avatar_label.value = image_list.value[aid].lbl
        //console.log(avatar_label.value)
    }
    const load_color = (aid) => {
        avatar_color.value = image_list.value[aid].txtclr
        //console.log(avatar.value)
    }

    return {avatar, avatar_color, avatar_label, load_avatar, load_color, load_title};
})