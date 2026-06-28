<template>
  <div>
    <div v-if="!isloggedIn">
      <AdminLogin @LoggedIn="handleAdminLogin"></AdminLogin>
    </div>
    <div v-else>
      <AdminDashboard></AdminDashboard>
    </div>
  </div>
</template>

<script>
import AdminDashboard from '@/components/AdminDashboard.vue';
import AdminLogin from '@/components/AdminLogin.vue';

export default{
  name:'AdminView',
  components:{
    AdminDashboard,
    AdminLogin
  },
  data(){
    return {
      isloggedIn:false
    }
  },
  methods:{
    handleAdminLogin(){
      this.isloggedIn=true
    }
  }
}
</script>
