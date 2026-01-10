<template>
  <!-- 页面 -->
  <div class="box">
    <div id="header_info">
      <div style="width: 150px; height: 100%; float: left">
        <img
          src="../assets/img/logo.png"
          style="width: 60px; float: right; margin-top: 5px"
        />
      </div>
      <div id="header-title">
        <div style="font-size: 20px; line-height: 40px; margin-top: 5px">
          二次供水噪声监测系统
        </div>
        <div style="font-size: 14px">Noise Monitoring System</div>
      </div>
    </div>
    <div id="slogan">
      <div
        style="
          font-size: 55px;
          color: white;
          font-weight: bold;
          text-shadow: 10px 8px #427ecd;
        "
      >
        二 次 供 水 噪 声 监 测 系 统
      </div>
      <div style="color: white; font-size: 35px; margin-top: 40px">
        <div>全时全天候在线监测</div>
        <div style="margin-top: 15px">噪声监测与数据分析</div>
      </div>
    </div>
    <div id="logoblue"></div>
    <div id="logoblue2">
      <img style="width: 200%" src="../assets/img/logo.png" />
    </div>
    <!-- 页面中心登陆区域 -->
    <div id="wrap_box">
      <div class="loginbox" style="position: relative">
        <div class="wordinfo title"> 噪 声 监 测 系 统</div>
        <div style="margin-top: 10%; margin-left: 10%">
          <span class="wordinfo name">账号:</span>
          <el-input
            v-model="username"
            size="large"
            class="infoinput"
            maxlength="10"
            style="width: 380px"
          ></el-input>

          <span class="wordinfo pwd">密码:</span>
          <el-input
            type="password"
            v-model="password"
            maxlength="20"
            size="large"
            class="infoinput"
            @keyup.enter.native="submitForm"
            style="width: 380px"
          ></el-input>
        </div>
        <div id="loginbutton" @click.prevent="submitForm" style="">登 录</div>
        <div v-if="loginStatus === 'failed'" class="failure-message" >登录失败，请检查用户名和密码。</div>
      </div>
    </div>
  </div>
</template>
<!-- 
<script>
import { mapMutations } from "vuex"; //导入vuex方法，存储系统公共信息
export default {
  data() {
    return {
      name: "root", //用户名
      pwd: "", //密码
      role_id: null, //角色ID
    };
  },

  mounted() {
    sessionStorage.clear();
  },
  methods: {
    // 将mutation里的方法映射到相应组件中以保存登录反馈信息为公共信息
    ...mapMutations(["changeLogin"]), //修改tocken，并将tocken放入localStorage
    ...mapMutations(["saveLoginID"]), //保存用户ID
    ...mapMutations(["removeLogin"]), //删除用户ID和tokens
    ...mapMutations(["Login"]), // 保存登录信息

    // 登陆反馈信息
    async submitForm() {
      let _this = this;
      _this.$router.push("/monitor");
      sessionStorage.setItem("username", _this.name);
    },
  },
};
</script> -->


<script>
import { mapMutations } from "vuex";
import axios from "axios";
import { baseUrl } from '@/api/url';
axios.defaults.baseURL = baseUrl;

export default {
  data() {
    return {
      username: "",
      password: "",
    };
  },

  methods: {
    ...mapMutations(["changeLogin"]),
    ...mapMutations(["saveLoginID"]),
    ...mapMutations(["removeLogin"]),
    ...mapMutations(["Login"]),

    async submitForm() {
      try {
        const response = await axios.post("/login", {
          username: this.username,
          password: this.password,
        });

        const data = response.data;
        console.log("dengru",data.code)
        if (data.code === 0) {
          localStorage.setItem('token', data.data.userToken);
          this.changeLogin(data.data.userToken);
          localStorage.setItem('userToken', data.data.userToken)
          this.saveLoginID(data.data.username);
          this.$router.push("/monitor");
          sessionStorage.setItem("username", data.data.username);
        } else if (data.code === -1) {
          this.loginStatus = "failed"; // 用户不存在
          this.$forceUpdate();
        } else if (data.code === -2) {
          this.loginStatus = "failed"; // 密码错误
          this.$forceUpdate();
        } else {
          this.loginStatus = "failed";
          this.$forceUpdate();
        }
      } catch (error) {
        this.loginStatus = "failed";
        this.$forceUpdate();
      }
    },
  },
};
</script>


<style scoped>
/* 引入样式 */
@import "./assets/css/index.css";
.failure-message {
  text-align: center;
  color: red;
}

</style>
