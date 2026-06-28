<template>
  <div>
    <h1>Admin Login</h1>
    <form @submit.prevent="handleLogin">
      <div>
        <label for="username">Username</label>
        <input type="text" name="username" id="username" v-model="form.username" required>
      </div>
      <div>
        <label for="password">Password</label>
        <input type="password" name="password" id="password" v-model="form.password" required>
      </div>
      <button type="submit">Login</button>
    </form>
  </div>
</template>

<script>
import axios from 'axios';

export default{
  name:'AdminLogin',
  emits:['LoggedIn'],
  data(){
    return {
      form:{
        username:'',
        password:''
      }
    }
  },
  methods:{
    async handleLogin(){
      try{
        const response =await axios.post('http://127.0.0.1:5000/api/admin/login',this.form)
        console.log('Admin Login response: ',response.data);
        localStorage.setItem('admin_token',response.data.access_token)
        this.$emit('LoggedIn')
      }catch(error){
        console.error('Admin Login error: ',error)
      }
    }
  }
}
</script>
