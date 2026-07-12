<template>
  <div>
    <h2>Reservations</h2>
    <table>
      <thead>
        <tr>
        <td>ID</td>
        <th>User</th>
        <th>Vehicle Number</th>
        <th>Lot Name</th>
        <th>City Name</th>
        <th>Spot Number</th>
        <th>Start Time</th>
        <th>End Time</th>
        <th>Status</th>
        <th>Cost</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="reservation in reservations" :key="reservation.id">
          <td>{{ reservation.id }}</td>
          <td>{{ reservation.user_name }}</td>
          <td>{{ reservation.vehicle_number }}</td>
          <td>{{ reservation.parking_lot.name }}</td>
          <td>{{ reservation.parking_lot.city }}</td>
          <td>{{reservation.spot_number}}</td>
          <td>{{  new Date(reservation.start_time).toLocaleString() }}</td>
          <td>{{ new Date(reservation.end_time).toLocaleString() }}</td>
          <td>{{ reservation.status }}</td>
          <td>Rs {{ reservation.cost }}</td>

        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import axios from 'axios';
export default{
  name:'AdminReservation',
  data(){
    return{
      reservations:[]
    }
  },
  methods:{
    async fetchReservations(){
      try{
        const token = localStorage.getItem('admin_token')
        const res = await axios.get('http://127.0.0.1:5000/api/admin/reservations',{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.reservations = res.data
      }catch(error){
        console.log(error)
      }
    }
  },
  mounted(){
    this.fetchReservations()
  }
}
</script>
