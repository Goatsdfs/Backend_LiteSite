<template>
 <div id="app">
  <auth-component
    v-if="!isAuth"
    @handleAuth="handleAuth"
    @usersFetched="setUsers"
  />
  <div v-else>
    <p>Вы авторизованы</p>
  </div>

  <div v-if="users.length" class="users-table-wrapper">
    <h3>Список пользователей</h3>
    <table class="users-table">
      <thead>
        <tr>
          <th>ID</th>
          <th>Имя</th>
          <th>Возраст</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="user in users" :key="user.id">
          <td>{{ user.id }}</td>
          <td>{{ user.name }}</td>
          <td>{{ user.age }}</td>
        </tr>
      </tbody>
    </table>
  </div>
 </div>
</template>

<script>
import AuthComponent from './components/AuthComponent.vue'

export default {
  name: 'App',
  components: {
    AuthComponent
  },
  data(){
    return {
      isAuth: false,
      users: []
    }
  },
  methods: {
    handleAuth(){
      this.isAuth = true;
    },
    setUsers(users){
      this.users = users;
    }
  }
}
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  text-align: center;
  color: #2c3e50;
  margin-top: 60px;
}

.users-table-wrapper {
  margin: 40px auto;
  width: 80%;
  max-width: 800px;
  text-align: left;
}

.users-table {
  width: 100%;
  border-collapse: collapse;
}

.users-table th,
.users-table td {
  border: 1px solid #ccc;
  padding: 10px;
}

.users-table th {
  background-color: #f2f2f2;
}
</style>  
