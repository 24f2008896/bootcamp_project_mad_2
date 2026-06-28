<template>
  <div>
  <div v-for="user in user_details" :key="user.id">
    <h2>{{ user.username }}</h2>
    <p>{{ user.email }}</p>
    <p>{{ user.role }}</p>
  </div>
  </div>
</template>

<script>
import axios from 'axios';
export default{
  name:'AdminUsers',
  data(){
    return{
      user_details:[]
    }
  },
  mounted(){
    this.get_data()
  },
  methods:{
    async get_data(){
      const token = localStorage.getItem('admin_token')
      const resp = await axios.get('http://127.0.0.1:5000/api/get-data',{
        headers:{
          Authorization: `Bearer ${token}`
        }
      })
      this.user_details=resp.data

    }
  }
}
</script>
