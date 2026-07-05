<template>
<div>
  <h1>User Dashboard</h1>
<nav>
  <button @click="activeTab='lot'">Lot</button>
  <button @click="activeTab = 'res'">Reservation</button>
</nav>
<main>
  <UserLot v-if="activeTab==='lot'"></UserLot>
  <UserReservation v-if="activeTab==='res'"></UserReservation>
</main>
</div>
</template>

<script>

import UserReservation from './UserReservation.vue';
import UserLot from './UserLot.vue';

export default{
  name:'UserDashboard',
  data(){
    return{
      activeTab:'',
    }
  },
  components:{
    UserReservation,
    UserLot
  },
}
</script>
