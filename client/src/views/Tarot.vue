<script setup>
    import { ref } from 'vue'
    import { onBeforeMount, onMounted, onUpdated, onUnmounted, onErrorCaptured } from 'vue'
    import { jwtDecode } from "jwt-decode"

    import imagefriend from '../assets/audio/imagefriend.mp3'
    import charjoined from '../assets/audio/charjoined.ogg'
    import THE_HOLY from '../assets/audio/THE_HOLY.ogg'
    import sadchord2 from '../assets/audio/sadchord2.ogg'
    import uhoh from '../assets/audio/uhoh.ogg'

    const token = localStorage.getItem("token")
    const decoded = jwtDecode(token)

    var attempts = ref(8)
    var wishes = ref(3)
    var guesses = ref(1)
    var gameover = ref(false)
    var recent_number = ref('')
    var corrupted_number = ref('')
    var corrupted_revealed = ref(false)
    const guessText = ref('')
    var gamestate = ref(0)
    var gameresult = ref(0)

    const card_list = ref([
          {lbl: 'The Fool',             num: '0', txtclr: 'palevioletred', selected: false, corrupted: false, hinted: false,    filesrc: "/images/0_fool.png", digit: 0},
          {lbl: 'The Magican',          num: 'I', txtclr: 'blueviolet', selected: false, corrupted: false, hinted: false,       filesrc: "/images/1_magican.png", digit: 1},
          {lbl: 'The High Priestess',   num: 'II', txtclr: 'aquamarine', selected: false, corrupted: false, hinted: false,      filesrc: "/images/2_hp.png", digit: 2},
          {lbl: 'The Empress',          num: 'III', txtclr: 'turquoise', selected: false, corrupted: false, hinted: false,      filesrc: "/images/3_empress.png", digit: 3},
          {lbl: 'The Emperor',          num: 'IV', txtclr: 'seagreen', selected: false, corrupted: false, hinted: false,        filesrc: "/images/4_emperor.png", digit: 4},
          {lbl: 'The Hierophant',       num: 'V', txtclr: 'slateblue', selected: false, corrupted: false, hinted: false,        filesrc: "/images/5_hiero.png", digit: 5},
          {lbl: 'The Lovers',           num: 'VI', txtclr: 'pink', selected: false, corrupted: false, hinted: false,            filesrc: "/images/6_lovers.png", digit: 6},
          {lbl: 'The Chariot',          num: 'VII', txtclr: 'powderblue', selected: false, corrupted: false, hinted: false,     filesrc: "/images/7_chariot.png", digit: 7},
          {lbl: 'Strength',             num: 'VIII', txtclr: 'magenta', selected: false, corrupted: false, hinted: false,       filesrc: "/images/8_strength.png", digit: 8},
          {lbl: 'The Hermit',           num: 'IX', txtclr: 'midnightblue', selected: false, corrupted: false, hinted: false,    filesrc: "/images/9_hermit.png", digit: 9},
          {lbl: 'Wheel of Fortune',     num: 'X', txtclr: 'hotpink', selected: false, corrupted: false, hinted: false,          filesrc: "/images/10_wof.png", digit: 10},
          {lbl: 'Justice',              num: 'XI', txtclr: 'skyblue', selected: false, corrupted: false, hinted: false,         filesrc: "/images/11_justice.png", digit: 11},
          {lbl: 'The Hanged Man',       num: 'XII', txtclr: 'rosybrown', selected: false, corrupted: false, hinted: false,      filesrc: "/images/12_hangedman.png", digit: 12},
          {lbl: 'Death',                num: 'XIII', txtclr: 'gray', selected: false, corrupted: false, hinted: false,          filesrc: "/images/13_death.png", digit: 13},
          {lbl: 'Temperance',           num: 'XIV', txtclr: 'wheat', selected: false, corrupted: false, hinted: false,          filesrc: "/images/14_temperance.png", digit: 14},
          {lbl: 'The Devil',            num: 'XV', txtclr: 'red', selected: false, corrupted: false, hinted: false,             filesrc: "/images/15_devil.png", digit: 15},
          {lbl: 'The Tower',            num: 'XVI', txtclr: 'firebrick', selected: false, corrupted: false, hinted: false,      filesrc: "/images/16_tower.png", digit: 16},
          {lbl: 'The Star',             num: 'XVII', txtclr: 'white', selected: false, corrupted: false, hinted: false,         filesrc: "/images/17_star.png", digit: 17},
          {lbl: 'The Moon',             num: 'XVIII', txtclr: 'cadetblue', selected: false, corrupted: false, hinted: false,    filesrc: "/images/18_moon.png", digit: 18},
          {lbl: 'The Sun',              num: 'XIX', txtclr: 'yellow', selected: false, corrupted: false, hinted: false,         filesrc: "/images/19_sun.png", digit: 19},
          {lbl: 'Judgement',            num: 'XX', txtclr: 'crimson', selected: false, corrupted: false, hinted: false,         filesrc: "/images/20_judgement.png", digit: 20},
          {lbl: 'The World',            num: 'XXI', txtclr: 'lime', selected: false, corrupted: false, hinted: false,           filesrc: "/images/21_world.png", digit: 21},
          {lbl: 'Time',                 num: 'XXII', txtclr: 'goldenrod', selected: false, corrupted: false, hinted: false,     filesrc: "/images/22_time.png", digit: 22},
          {lbl: 'The Ending',           num: 'XXIII', txtclr: 'grey', selected: false, corrupted: false, hinted: false,         filesrc: "/images/23_ending.png", digit: 23},
        ])

    const game_states = ref([
        "Click on cards to reveal them. Find the corrupted card!",
        "You've found the corrupted card! Now you have to find out what its original number was.",
        "Success! You've banished the spirit!",
        "You couldn't find the corrupted card...",
        "You guessed wrong.",
        "You forced an ending. The spirit is banished, but you'll never know where it was."
        ])

    const card_wishes={ 
        "0":"The Fool has no idea what's going on, but is willing to help you, even if not by much.\n\nHighlight 2 random cards that aren't corrupted.", 
        "I":"The Magician offers you his lucky trinket.\n\nGain 2 vision tokens.", 
        "II":"You can join The High Priestess in prayer and someone might answer.\n\n...",
        "III":"...\n\n...",
        "IV":"...\n\n...",
        "V":"The Hierophant offers you his wise guidance.\n\nGain a deduction token.",
        "VI":"The Lovers agree to help you track down the evil spirit, so that their love can live on.\n\nYou will be given a range of numbers. The corrupted card number will be within that range.",
        "VII":"You could hitch a ride on The Chariot.\n\nIf the corrupted card is in the same row as The Chariot, reveal it. Other cards will be highlighted, if they aren't already.",
        "VIII":"...\n\n...",
        "IX":"You remember the words of an old Hermit. They didn’t make sense to you back then, but now you’re able to connect the dots.\n\nYou’ll be given 4 random numbers that do not belong to the corrupted card.",
        "X":"You could spin the Wheel and possibly change your fate.\n\nReveal a random card that isn't highlighted. If the card isn't corrupted, trigger its wish effect. If it is, then the wish token will be refunded to you.",
        "XI":"Justice must always prevail.\n\nExchange all your wish tokens for deduction tokens.",
        "XII":"Fate got flipped upside down.\n\nReveal all highlighted cards, but hide all revealed ones.",
        "XIII":"You have an opportunity to banish the evil spirit once and for all, but should you fail, there's no going back.\n\nYou will be given a number. The corrupted card number will be either smaller or bigger by 1. You will, however, be limited to only one deduction token and all revealed cards (except the corrupted one) will be hidden again.",
        "XIV":"Your Temperance will be put to a test.\n\nGain 2 vision tokens for each wish token you currently have.",
        "XV":"The Devil offers you a deal. Are you desperate enough?\n\nReveal the corrupted card (if it isn't revealed already) and exchange all your vision tokens for deduction tokens.",
        "XVI":"From the top of The Tower you have a clear view of the area. Now you know which way to go.\n\nReveal all cards within the column that The Tower is in. The corrupted card cannot be revealed that way.",
        "XVII":"Wish upon a star and it might just grant you what you desire.\n\nDuring the next turn you have to pick a highlighted card (doesn’t have to be revealed) and trigger its wish effect.",
        "XVIII":"The Moon guides your way in the dark.\n\nReveal all highlighted cards.",
        "XIX":"The Sun shines with hope for a better future.\n\nReveal all cards that aren't highlighted.",
        "XX":"The hour of reckoning is at hand. What will be your fate?\n\nIf the corrupted card has been revealed, double the amount of deduction tokens you have, but sacrifice all vision tokens. Otherwise double the amount of your vision tokens, but lose all wish tokens.",
        "XXI":"The whole world is on your side.\n\nHighlight a card that is next to the corrupted one. If all of them are highlighted already, reveal the corrupted card instead.",
        "XXII":"You realize that you need more time to stop the spirit.\n\nBring the game back to its original state, except the card layout will be different and your wish tokens will remain unchanged. The corrupted card number will still be the same.",
        "XXIII":"All hope is lost. You may force an ending upon the universe to banish the spirit, but you'll never know which card it corrupted. A hollow victory.\n\n...",
    };
    
    const select = (idx, viawish) => {
        const card = card_list.value[idx]

        if(gameover.value || card.selected){
            console.log("Nope")
            return
        }

        card.selected = true
        if(card.corrupted){
            //gameover.value = true
            //const audio = new Audio(charjoined)
            const audio = new Audio(THE_HOLY)
            audio.play()
            corrupted_revealed.value = true
            attempts.value += 3
            gamestate.value = 1
            //for (let i = 0; i < card_list.value.length; i++) {
            //    if(!card_list.value[i].corrupted && !card_list.value[i].selected){
            //        card_list.value[i].selected = true
            //    }
            //}
        } 
        else 
        {
            if(viawish == false){
                attempts.value = (attempts.value - 1)
            }
            
            if(attempts.value <= 0){
                gameover.value = true
                const audio2 = new Audio(sadchord2)
                audio2.play()
                const audio1 = new Audio(imagefriend)
                audio1.play()
                gamestate.value = 3

                gameresult.value = 0
                saveGameLog()

                for (let i = 0; i < card_list.value.length; i++) {
                    if(card_list.value[i].corrupted && !card_list.value[i].selected){
                        card_list.value[i].selected = true
                    }
                }
            } else {
                if(viawish == false)
                {
                    recent_number.value = card.num
                    giveAHint()
                } 
            }
        }
    }

    const isSelected = (idx) => {
        const card = card_list.value[idx]
        if(card.selected){
            return true
        } else {
            return false
        }
    }

    const notCorrupted = (idx) => {
        const card = card_list.value[idx]
        if(!card.corrupted){
            return true
        } else {
            return false
        }
    }

    const giveAHint = () => {
        var amnt = 0;

        for (let i = 0; i < card_list.value.length; i++) {
            if(!card_list.value[i].selected && !card_list.value[i].hinted && !card_list.value[i].corrupted){
                amnt += 1
            }
        }

        if(amnt == 0){
            //alert("Unable to highlight.")
            return
        }

        while(true){
            var r = Math.ceil(Math.random()*card_list.value.length);
            const card = card_list.value[r]
            if(!card.selected && !card.hinted && !card.corrupted){
                card.hinted = true
                break
            }
        }
    }

    const wishTooltip = () => {
        if(recent_number.value == ''){
            return "You may not make a wish yet."
        } else {
            return card_wishes[recent_number.value]
        }
    }

    const makeAWish = () => {
        if(gameover.value){
            alert("It's too late. Wishes cannot help you now.")
            return
        }
        if(wishes.value <= 0){
            alert("You have no wishes left. You're on your own.")
            return
        }

        switch(recent_number.value) {
            //Fool
            case "0":
                giveAHint()
                giveAHint()
                break;
            //Magican
            case "I":
                attempts.value = (attempts.value+2)
                break;
            //Hierophant
            case "V":
                guesses.value = (guesses.value+1)
                break;
            //Lovers
            case "VI":
                var cardid = 0
                for (let i = 0; i < card_list.value.length; i++) {
                    if(card_list.value[i].num == corrupted_number.value){
                        cardid = card_list.value[i].digit
                        break
                    }
                }
                var range_1 = cardid + 1 + Math.floor(Math.random() * 4);
                var range_2 = cardid - 1 - Math.floor(Math.random() * 4);
                alert("The corrupted number is higher than "+range_2+" and smaller than "+range_1+".")
                break;
            //Wheel of Fortune
            case "X":
                var amnt = 0;

                for (let i = 0; i < card_list.value.length; i++) {
                    if(!card_list.value[i].selected){
                        amnt += 1
                    }
                }

                if(amnt == 0){
                    alert("The Wheel couldn't give you any clues...")
                    return
                }

                while(true){
                    var r = Math.ceil(Math.random()*card_list.value.length);
                    const card = card_list.value[r]
                    if(!card.selected){
                        select(r,true)
                        break;
                    }
                }
                break;
            //Justice
            case "XI":
                guesses.value += wishes.value
                wishes.value = 0
                break;
            //Temperance
            case "XIV":
                attempts.value += (wishes.value*2)
                break;
            //Devil
            case "XV":
                for (let i = 0; i < card_list.value.length; i++) {
                    if(!card_list.value[i].selected && (card_list.value[i].hinted || card_list.value[i].corrupted)){
                        select(i,true)
                    }
                }

                attempts.value = 0
                break;
            //Moon
            case "XVIII":
                for (let i = 0; i < card_list.value.length; i++) {
                    if(!card_list.value[i].selected && card_list.value[i].hinted){
                        select(i,true)
                    }
                }
                break;
            //Sun
            case "XIX":
                for (let i = 0; i < card_list.value.length; i++) {
                    if(!card_list.value[i].selected && !card_list.value[i].hinted){
                        select(i,true)
                    }
                }
                break;
            //Ending
            case "XXIII":
                gameover.value = true
                const audio2 = new Audio(sadchord2)
                audio2.play()
                for (let i = 0; i < card_list.value.length; i++) {
                    if(card_list.value[i].corrupted && !card_list.value[i].selected){
                        card_list.value[i].selected = true
                    }
                }
                gamestate.value = 5

                gameresult.value = 2
                saveGameLog()
                break;
            default:
                alert("This wish is either unimplemented or invalid.")
                return
        }

        wishes.value = (wishes.value-1)
        recent_number.value = ""
    }

    const revealed = () => {
        return (corrupted_revealed.value && !gameover.value)
    }

    const getGameState = () => {
        return game_states.value[gamestate.value]
    }

    const canShowCard = () => {
        if(gamestate.value == 2 || gamestate.value == 3 || gamestate.value == 4){
            return true
        } else {
            return false
        }
    }

    const getCorruptedCard = () => {
        for (let i = 0; i < card_list.value.length; i++) {
            if(card_list.value[i].corrupted){
                return card_list.value[i].num + " " + card_list.value[i].lbl
            }
        }
    }

    const takeAGuess = () => {
        if(guessText.value == corrupted_number.value){
            gameover.value = true
            const audio = new Audio(charjoined)
            //const audio = new Audio(THE_HOLY)
            audio.play()
            gamestate.value = 2

            gameresult.value = 1
            saveGameLog()
        } else {
            guesses.value -= 1

            if(guesses.value <= 0){
                gameover.value = true
                const audio2 = new Audio(sadchord2)
                audio2.play()
                const audio1 = new Audio(imagefriend)
                audio1.play()
                gamestate.value = 4

                gameresult.value = 0
                saveGameLog()
            } else {
                const audio3 = new Audio(uhoh)
                audio3.play()
            }
        }
    }


    const saveGameLog = async () => {
        let x
        if(gameresult.value == 2){
            x = "[REDACTED]"
        } else {
            x = corrupted_number.value
        }

        const payload = {
            result: gameresult.value,
            rt_vision: attempts.value,
            rt_wish: wishes.value,
            rt_truth: guesses.value,
            game_date: new Date(),
            corrupted_card: x
        }

        try {
            let response
            response = await fetch('http://localhost:8000/gameLog/create', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' ,
                                "Authorization": `Bearer ${token}`
                    },
                    body: JSON.stringify(payload),
                })

            if (!response.ok) throw new Error('Failed to save')
        } catch (e) {
            alert('Error: ' + e.message)
        }
    }


    onBeforeMount(() => {
        let currentIndex = card_list.value.length;

        // While there remain elements to shuffle...
        while (currentIndex != 0) {

            // Pick a remaining element...
            let randomIndex = Math.floor(Math.random() * currentIndex);
            currentIndex--;

            // And swap it with the current element.
            [card_list.value[currentIndex], card_list.value[randomIndex]] = [
            card_list.value[randomIndex], card_list.value[currentIndex]];
        }
    })

    onMounted(() => {
        var r = Math.ceil(Math.random()*card_list.value.length);
        const card = card_list.value[r]
        card.corrupted = true
        corrupted_number.value = card.num

        console.log(new Date(decoded.exp * 1000))
    })
</script>

<template>
    <div class="box">
        <p>{{ getGameState() }}</p>
        <p v-if="canShowCard()">The card you were looking for was - {{ getCorruptedCard() }} </p>
        Reveal tokens: {{attempts}}<br/>Wish tokens: {{wishes}}<br/>Deduction tokens: {{guesses}}
    </div>

    <div class="cards">
        <div v-for="(img, index) in card_list"
            :key="index"
            v-bind:class="[
                'colorCard',
                { selClass: img.selected },
                { colorCardHint: img.hinted },
                { rotate: isSelected(index), rotateBack: !isSelected(index) }
            ]"
            :style="{ color: img.txtclr }"
            @click="select(index, false)">

            <p v-if="isSelected(index)">
            <div v-if="notCorrupted(index)">
                {{ img.num }}<br/>{{ img.lbl }}
                <img 
                :src="img.filesrc" 
                alt="img.lbl" 
                class="friend"/>
            </div>
            <div v-else
            v-bind:class="[
                'me']">
                ???<br/>ME
                <img 
                :src="'/images/x_me.png'" 
                alt="img.lbl" 
                class="friend"/>
            </div>
            </p>

        </div>
    </div>

    <div class="box">{{ wishTooltip() }} 
        <br/>
        <button v-on:click="makeAWish()">I wish...</button>
        <p v-if="revealed()">
            So which card has been corrupted?
            <form v-on:submit.prevent="takeAGuess">
                Enter number<input type="text" required v-model="guessText">
                <button type="submit">Take a guess!</button>
            </form>
        </p>
    </div>

</template>

<style scoped>
    .rotate {
        transform: rotate(360deg);
        transition: rotate 0.75s;
    }
    .rotateBack {
        rotate: -360deg;
        transition: rotate 0.75s;
    }

    .cards {
        display: grid;
        grid-template-columns: repeat(6, 1fr);
        gap: 10px;
        margin: 0 auto;
    }

    .me{
        text-shadow: 2px 2px 2px white;
        color: black;
    }

    .box{
        width: 100%;
    }
</style>