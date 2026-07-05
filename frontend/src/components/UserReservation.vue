<template>
  <div>
<h2>Create Reservation</h2>
<form @submit.prevent="reserve">
  <div>
    <label for="lot">Select Lot</label>
    <select v-model="form.selectedLot" required>
      <option v-for="lot in lot_details" :value="lot.id" :key="lot.id">
        {{ lot.name }} - Rs {{ lot.price }} / hr
      </option>
    </select>
  </div>
  <div>
    <label for="v_no">Vehicle no</label>
    <input type="text" name="v_no" id="v_no" v-model="form.v_no" required>
  </div>
  <div>
    <label for="start_time">Start Time</label>
    <input type="datetime-local" name="start_time" id="start_time" v-model="form.start_time" required>
  </div>
  <div>
    <label for="end_time">End Time</label>
    <input type="datetime-local" name="end_time" id="end_time" v-model="form.end_time" required>
  </div>
  <button type="submit">Create Reservation</button>
</form>
  </div>
</template>

<script>
import axios from 'axios';

export default{
  name:'UserReservation',
  data(){
    return {
      lot_details:[],
      form:{
        selectedLot:'',
        v_no:'',
        start_time:'',
        end_time:''
      }
    }
  },
  mounted(){
    this.fetch_details()
  },
  methods:{
    async reserve(){
      try{
        const token = localStorage.getItem('token')
        const resp = await axios.post("http://127.0.0.1:5000/api/user_reservation",this.form,{
        headers:{
          Authorization:`Bearer ${token}`
        }
      })
      console.log(resp)
      }catch(error){
        console.log(error)
      }

    },
    async fetch_details(){
      try{
        const t = localStorage.getItem('token')
      const resp = await axios.get('http://127.0.0.1:5000/api/get/parkinglots',{
        headers:{
          Authorization:`Bearer ${t}`
        }
      })
      this.lot_details = resp.data
      }catch(error){
        console.log(error)
      }
    }
  }
}
</script>
