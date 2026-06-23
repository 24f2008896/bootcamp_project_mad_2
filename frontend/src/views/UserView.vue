<template>
  <div>
    <div v-if="token">
      <UserDashboard/>
    </div>
    <div v-else-if="!isLoggedIn">
      <button @click="tokenHandler">Already have an account? Login</button>
      <UserRegister @registered="handleRegistration"></UserRegister>
      <UserLogin v-if="!showRegister" @LoggedIn="handleLogin"/>
    </div>
    <div v-else>
        <UserDashboard/>
    </div>
  </div>
</template>

<script>
import UserRegister from '@/components/UserRegister.vue';
import UserLogin from '@/components/UserLogin.vue';
import UserDashboard from '@/components/UserDashboard.vue';

export default{
  name:'UserView',
  components:{
    UserRegister,
    UserLogin,
    UserDashboard
  },
  data(){
    return{
      isLoggedIn:false,
      showRegister:true,
      token:false
    }
  },
  methods:{
    handleRegistration(){
      this.showRegister = false;
    },
    handleLogin(){
      this.isLoggedIn = true;
    },
    tokenHandler(){
      if(localStorage.getItem('token')) this.token=true
    }
  }
}

</script>
