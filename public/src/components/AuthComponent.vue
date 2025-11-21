<template>
 <div>
    <h2>Регистрация</h2>
    <form @submit.prevent="register">
        <div>
            <label for="registerName">Имя:</label>
            <input type="text" id="registerName" v-model="registerName">
        </div>
        <div>
            <label for="registerAge">Возраст:</label>
            <input type="text" id="registerAge" v-model="registerAge">
        </div>
        <button type="submit">Зарегистрироваться</button>
    </form>

    <h2>Авторизация</h2>
    <form @submit.prevent="login">
        <div>
            <label for="loginName">Имя:</label>
            <input type="text" id="loginName" v-model="loginName">
        </div>
        <button type="submit">Авторизоваться</button>
    </form>

    <!-- Таблица, которая покажется после логина/регистрации -->
    <div v-if="showUsers" class="users-table-wrapper">
      <div class="users-table-header">
        <div>
          <h2>Все пользователи</h2>
          <p class="users-table-subtitle">
            Список обновляется после регистрации или авторизации
          </p>
        </div>
        <button type="button" class="refresh-btn" @click="loadUsers(true)">Обновить</button>
      </div>

      <table class="users-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Имя</th>
            <th>Возраст</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="u in users" :key="u.id">
            <td>{{ u.id }}</td>
            <td class="user-name">{{ u.name }}</td>
            <td>{{ u.age }}</td>
          </tr>
        </tbody>
      </table>
    </div>
 </div>
</template>

<script>
import axios from "axios";

export default {
  name: 'AuthComponent',
  data(){
    return {
      registerName: "",
      registerAge: "",
      loginName: "",
      users: [],          // список пользователей
      showUsers: false    // показать таблицу
    }
  },
  methods: {
    async register(){
      try {
        if (isNaN(Number(this.registerAge)) || this.registerAge.trim() === "") {
          alert("Пожалуйста, введите корректный возраст.");
          return;
        }

        await axios.post("http://127.0.0.1:8000/users/", {
          name: this.registerName,
          age: Number(this.registerAge)
        });

        await this.loadUsers(true);
      } 
      catch (error) {
        console.error("Error during registration:", error);
        alert("Ошибка при регистрации пользователя.");
      }
    },

    async login(){
      try {
        const response = await axios.get(`http://127.0.0.1:8000/users/${this.loginName}`);

        if (!response.data){
          alert("Пользователь не найден");
          return;
        }

        await this.loadUsers(true);
        this.$emit("handleAuth");
      } 
      catch (error) {
        console.error("Error during login:", error);
        alert("Ошибка при авторизации.");
      }
    },

    async loadUsers(emitEvent = false){
      try {
        const res = await axios.get("http://127.0.0.1:8000/users/");
        this.users = res.data;
        this.showUsers = true;  // включить отображение таблицы
        if (emitEvent){
          this.$emit("usersFetched", this.users);
        }
      } 
      catch (error) {
        console.error("Error fetching users:", error);
        alert("Не удалось получить список пользователей.");
      }
    }
  }
}
</script>

<style scoped>
h2 {
  margin-bottom: 10px;
}

form {
  margin-bottom: 30px;
  padding: 20px;
  border: 1px solid #e0e0e0;
  border-radius: 12px;
  box-shadow: 0 6px 20px rgba(0, 0, 0, 0.06);
  max-width: 420px;
}

label {
  display: block;
  margin-bottom: 6px;
  font-weight: 600;
}

input {
  width: 100%;
  padding: 10px 12px;
  border: 1px solid #d0d0d0;
  border-radius: 8px;
  font-size: 14px;
  margin-bottom: 14px;
  transition: border-color 0.2s ease;
}

input:focus {
  outline: none;
  border-color: #42b983;
  box-shadow: 0 0 0 2px rgba(66, 185, 131, 0.2);
}

button {
  background: linear-gradient(135deg, #42b983, #2c8c6d);
  border: none;
  color: #fff;
  padding: 10px 18px;
  border-radius: 8px;
  cursor: pointer;
  font-weight: 600;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

button:hover {
  transform: translateY(-1px);
  box-shadow: 0 8px 16px rgba(66, 185, 131, 0.25);
}

.users-table-wrapper {
  margin-top: 40px;
  padding: 30px;
  border-radius: 16px;
  background: #fff;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.08);
  max-width: 800px;
}

.users-table-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.users-table-subtitle {
  margin: 4px 0 0;
  color: #6b7280;
  font-size: 14px;
}

.refresh-btn {
  background: transparent;
  border: 1px solid #42b983;
  color: #42b983;
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 14px;
}

.refresh-btn:hover {
  background: rgba(66, 185, 131, 0.08);
  box-shadow: none;
}

.users-table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  overflow: hidden;
  border-radius: 12px;
}

.users-table thead {
  background: #f5f7fa;
}

.users-table th,
.users-table td {
  padding: 14px 16px;
  text-align: left;
}

.users-table tbody tr:nth-child(even) {
  background: #fff;
}

.users-table tbody tr:nth-child(odd) {
  background: #fafafa;
}

.users-table tbody tr:hover {
  background: #eefcf5;
}

.user-name {
  font-weight: 600;
  color: #1f2937;
}
</style>
