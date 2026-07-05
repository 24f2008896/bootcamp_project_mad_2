<template>
  <div>
    <h1>Create Parking Lot</h1>
    <form @submit.prevent="createLot">
      <div>
        <label for="name">Name:</label>
        <input type="text" name="name" id="name" v-model="form.name" required>
      </div>
      <div>
        <label for="city">City:</label>
        <input type="text" name="city" id="city" v-model="form.city" required>
      </div>
      <div>
        <label for="location">Location</label>
        <input type="text" name="location" id="location" v-model="form.location" required>
      </div>
      <div>
        <label for="price">Price</label>
        <input type="number" name="price" id="price" v-model.number="form.price" required>
      </div>
      <div>
        <label for="total_spots">Total Spots</label>
        <input type="number" name="total_spots" id="total_spots" v-model.number="form.total_spots" required>
      </div>
      <button type="submit">Create Lot</button>
    </form>
  </div>
</template>

<script>
import axios from 'axios';

export default{
  name:'AdminCreateLot',
  data(){
    return{
      form:{
        name:'',
        city:'',
        location:'',
        price:0,
        total_spots:0
      }
    }
  },
  methods:{
    async createLot(){
      try{
        const token = localStorage.getItem('admin_token')
        await axios.post("http://127.0.0.1:5000/api/create/parkingLot",this.form,{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.$emit('lot_created')
        alert("Parking lot created successfully")
        this.form={
          name:'',
          city:'',
          location:'',
          price:0,
          total_spots:0
        }
      }catch(error){
        console.log(error)
        alert("Failed to create parking lot, try again")
      }
    }
  }
}
</script>
