<template>
  <div>
    <h2>User Summary</h2>
    <p>Total Reservations: {{ summary.total_reservations }}</p>
    <p>Active Reservations: {{ summary.active_reservations }}</p>
    <p>Completed Reservations: {{ summary.completed_reservations }}</p>
    <p>Total Spend : {{ summary.total_spent }}</p>
    <div v-if="summary.lot_names">
      <Bar :data="countChartData" :options="{responsive:true}"></Bar>
    </div>
    <div>
      <button @click="triggedExport">Export Reservations</button>
    </div>

  </div>
</template>

<script>
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale
} from 'chart.js'
import { Bar } from 'vue-chartjs'
import axios from 'axios'

ChartJS.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend)
export default{
  name:'UserSummary',
  components: {
    Bar
  },
  data() {
    return {
      summary:[],
      exmsg: null
    }
  },
  computed:{
    countChartData(){
      return{
        labels: this.summary.lot_names || [],
        datasets:[
          {
            label:'Reservation',
            data:this.summary.lot_counts || [],
            backgroundColor:'red'
          }
        ]
      }
    }
  },
  mounted(){
    this.fetchSummary()
  },
  methods:{
    async fetchSummary(){
      try{
        const token = localStorage.getItem('token')
        const resp = await axios.get('http://127.0.0.1:5000/api/user/summary',{
          headers:{
            Authorization:`Bearer ${token}`
          }
        })
        this.summary = resp.data
      }catch(error){
        console.log(error)
      }
    },
    async triggedExport(){
      const token = localStorage.getItem('token')
      const resp = axios.post('http://127.0.0.1:5000/api/export/reservation',{},{
        headers:{
          Authorization:`Bearer ${token}`
        }
      })
      this.exmsg = resp.data
      console.log(this.exmsg)
      alert('Check your mail')

    }
  }


}
</script>

