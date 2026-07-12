<template>
<div>
  <h1>User Dashboard</h1>
<nav>
  <button @click="logout">logout</button>
  <button @click="activeTab='lot'">Lot</button>
  <button @click="activeTab = 'res'"> Create Reservation</button>
  <button @click="activeTab='my_reservations'">My Reservations</button>
  <button @click="activeTab='summary'">Summary</button>
</nav>
<main>
  <UserLot v-if="activeTab==='lot'"></UserLot>
  <UserReservation v-if="activeTab==='res'"></UserReservation>
  <UserMyReservation v-if="activeTab==='my_reservations'"/>
  <UserSummary v-if="activeTab==='summary'"></UserSummary>

</main>
</div>
</template>

<script>

import UserReservation from './UserReservation.vue';
import UserLot from './UserLot.vue';
import UserMyReservation from './UserMyReservation.vue';
import UserSummary from './UserSummary.vue';

export default{
  name:'UserDashboard',
  data(){
    return{
      activeTab:'',
    }
  },
  components:{
    UserReservation,
    UserLot,
    UserMyReservation,
    UserSummary
  },
  methods:{
    logout(){
      localStorage.removeItem('token')
      this.$router.push('/')
    }
  }
}
</script>
