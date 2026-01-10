import Vue from 'vue'
import Vuex from 'vuex'
import dailog from './modules/dailog'

Vue.use(Vuex);
const store = new Vuex.Store({
  modules: {
    dailog
  },
  //用来存储tocken
  state: {
    Authorization: localStorage.getItem('Authorization') ? localStorage.getItem('Authorization') : '',
    login_id: localStorage.getItem('ms_username') ? localStorage.getItem('ms_username') : '',
    real_data:{}
  },

  mutations: {
    refreshData(state,data){
      state.real_data=data;
    },
    Login(state, item) {
      method.add(item)
    },
    //修改tocken，并将tocken放入localStorage,前端调用它
    changeLogin(state, data) {
      this.state.Authorization = data.Authorization;
      sessionStorage.setItem('Authorization', data.Authorization);
    },
    //保存用户ID
    saveLoginID(state, login) {
      console.log("Get user:" + login);
      localStorage.setItem('ms_username', login); 
    },

    //删除用户ID和tokens
    removeLogin() {
      this.state.Authorization = "";
      if (localStorage.getItem('Authorization')) {
        localStorage.removeItem('Authorization');
      }
      if (localStorage.getItem('ms_username')) {
        localStorage.removeItem('ms_username');
      }
    },


  }
});










































export default store;