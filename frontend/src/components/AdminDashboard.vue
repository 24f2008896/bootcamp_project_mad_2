<template>
  <div>
    <header>
    <h1>Admin Dashboard</h1>
    <button @click="logout">Logout</button>
    </header>
    <nav>
      <button @click="activeTab='lot'">Lots</button>
      <button @click="activeTab='create'" :class="{active:activeTab==='create'}">Create</button>
      <button @click="activeTab='user'">Users</button>
      <button @click="activeTab='spots'">Spots</button>
      <button @click="activeTab='reservation'">Reservation</button>
      <button @click="activeTab='summary'">Summary</button>
    </nav>
    <main>
      <AdminLots v-if="activeTab==='lot'"></AdminLots>
      <AdminCreateLot v-if="activeTab==='create'"></AdminCreateLot>
      <AdminUsers v-if="activeTab==='user'"></AdminUsers>
      <AdminReservation v-if="activeTab==='reservation'"></AdminReservation>
      <AdminSpots v-if="activeTab==='spots'"></AdminSpots>
      <AdminSummary v-if="activeTab==='summary'"></AdminSummary>
    </main>

  </div>
</template>

<script>
import AdminCreateLot from './AdminCreateLot.vue';
import AdminLots from './AdminLots.vue';
import AdminReservation from './AdminReservation.vue';
import AdminSpots from './AdminSpots.vue';
import AdminUsers from './AdminUsers.vue';
import AdminSummary from './AdminSummary.vue';

export default{
  name:'AdminDashboard',
  components:{
    AdminLots,
    AdminUsers,
    AdminCreateLot,
    AdminReservation,
    AdminSpots,
    AdminSummary
  },
  emits:['logged-out'],
  data(){
    return{
      activeTab:'dashboard'
    }
  },
  methods:{
    logout(){
      localStorage.removeItem('admin_token')
      this.$router.push('/')
    }
  }
}
</script>
