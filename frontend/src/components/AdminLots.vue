<template>
<div>
<div v-for="lot in lot_details" :key="lot.id">
  <h3>{{ lot.name }}</h3>
  <p>{{ lot.city  }}</p>
  <p>{{ lot.price }}</p>
  <p>Total spots: {{ lot.total_spots }}</p>
</div>
</div>
</template>

<script>
import axios from 'axios';

export default{
  name:'AdminLots',
  data(){
    return{
      lot_details:[]
    }
  },
  mounted(){
    this.fetch_details()
  },
  methods:{
    async fetch_details(){
      const token = localStorage.getItem('admin_token')
      const resp = await axios.get('http://127.0.0.1:5000/api/get/parkinglots',{
        headers:{
          Authorization: `Bearer ${token}`
        }
      })
      this.lot_details = resp.data
    }
  }
}
</script>
