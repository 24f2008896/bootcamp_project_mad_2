<template>
  <div>
    <header>
    <h1>Admin Dashboard</h1>
    <button @click="logout">Logout</button>
    </header>
    <nav>
      <button @click="activeTab='lot'">Lots</button>
      <button @click="activeTab='user'">Users</button>
    </nav>
    <main>
      <p>Welcome to the admin dashboard</p>
      <AdminLots v-if="activeTab==='lot'"></AdminLots>
      <AdminUsers v-if="activeTab==='user'"></AdminUsers>
    </main>

  </div>
</template>

<script>
import AdminLots from './AdminLots.vue';
import AdminUsers from './AdminUsers.vue';

export default{
  name:'AdminDashboard',
  components:{
    AdminLots,
    AdminUsers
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
