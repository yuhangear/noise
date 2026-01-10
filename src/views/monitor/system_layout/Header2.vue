<template>
  <!-- 标题栏 -->
  <div class="headerbox">
    <!-- logo图片 -->
    <div class="logopart">
      <img src="@/views/assets/img/logo.png" alt="Logo" style="width: 60px; float: left" />
    </div>
    <!-- 标题文字 -->
    <div class="titlebox" style="font-weight: bold; width:300px;color: #15396b">
      <!-- 主标题 -->
      <span style=" font-size:28px " class="main_title">二次供水噪声监测系统</span>
      <br />
      <!-- 副标题 -->
      <span class="sub_title">Noise Monitoring System</span>
    </div>
    <div id="mulu" style="display: inline-block; margin: 0 20px; margin-left: 100px; "> <!-- 添加水平间隔 -->
      <mHead  />
      
    </div>

    <!-- 右侧全屏和用户信息 -->
    <div class="header-right2">
      <div class="header-user-con">
        <div style="margin: 5px 8px 0 8px" @click="handleFullScreen">
          <el-tooltip
            effect="dark"
            content="全屏"
            placement="bottom"
            v-if="!fullscreen"
          >
            <img :src="img4" alt="全屏" style="width: 21px; cursor: pointer" />
          </el-tooltip>
          <el-tooltip
            effect="dark"
            content="取消全屏"
            placement="bottom"
            v-else
          >
            <img :src="img5" alt="取消全屏" style="width: 21px; cursor: pointer" />
          </el-tooltip>
        </div>

        <div style="margin: 5px 8px 0 8px">
          <el-tooltip effect="dark" content="设置" placement="bottom">
            <img
              :src="img6"
              alt="设置"
              style="width: 21px; cursor: pointer"
              @click="routeTo(2)"
            />
          </el-tooltip>
        </div>
        <div style="margin: 5px 8px 0 8px">
          <el-tooltip effect="dark" content="关于" placement="bottom">
            <img :src="img2" alt="关于" style="width: 21px; cursor: pointer" />
          </el-tooltip>
        </div>
        <!-- 用户头像 -->
        <div class="user-avator">
          <img :src="img" alt="用户头像" />
        </div>
        <!-- 用户名下拉菜单 -->
        <el-dropdown
          class="user-name"
          trigger="click"
          @command="handleCommand"
          popper-append-to-body="false"
        >
          <span class="el-dropdown-link" style="cursor: pointer">
            <span>{{ username }}</span>
            <i class="el-icon-caret-bottom"></i>
          </span>
          <el-dropdown-menu slot="dropdown">
            <el-dropdown-item command="userinfo">个人信息</el-dropdown-item>
            <el-dropdown-item divided command="userlist">用户管理</el-dropdown-item>
            <el-dropdown-item divided command="loginout">退出登录</el-dropdown-item>
          </el-dropdown-menu>
        </el-dropdown>
      </div>
    </div>
  </div>
</template>

<script>
import { mapActions } from "vuex"; //引入vuex方法
import { mapMutations } from "vuex"; //引入vuex方法
import mHead from "./Header.vue"; //标题栏子组件

export default {
  name: "vHead",
  components: {
    mHead,
  },
  data() {
    return {
      img: require("../system_assets/img/admin.png"), //用户头像图片
      img2: require("../system_assets/img/help.png"),
      img4: require("../system_assets/img/fullScreen.png"),
      img5: require("../system_assets/img/noFullScreen.png"),
      img6: require("../system_assets/img/setting.png"),
      user_list: [],
      items: [],
      base_items: [], //菜单栏选项
      fullscreen: false, //全屏
      name: "", //用户名
      username: sessionStorage.getItem("username"),
      activeId: "", //标题是否被选择
    };
  },

  mounted() {
    var that = this;
    that.routeJudge();
    // 添加对 sessionStorage 的监听
    window.addEventListener("setItem", () => {
      that.username = sessionStorage.getItem("username");
    });
  },
  methods: {
    ...mapMutations(["removeLogin"]),

    routeJudge() {
      var that = this;
      that.activeId = this.$route.path; // 当前活动路由
    },
    //选择菜单栏，进入相应页面
    handleSelect(key, keyPath) {
      return this.$route.path.replace("/", "");
    },

    routeTo(index) {},
    // 用户名下拉菜单选择事件
    handleCommand(command) {
      if (command == "loginout") {
        localStorage.clear();
        this.removeLogin();
        this.$router.push("/login");
      } else if (command == "userinfo") {
        this.$store.dispatch("dailog/showDailog");
      } else if (command == "userlist") {
      } else {
      }
    },
    ...mapActions("dailog", ["hideDailog", "showDailog"]),

    // 全屏事件
    handleFullScreen() {
      let element = document.documentElement;
      if (this.fullscreen) {
        if (document.exitFullscreen) {
          document.exitFullscreen();
        } else if (document.webkitCancelFullScreen) {
          document.webkitCancelFullScreen();
        } else if (document.mozCancelFullScreen) {
          document.mozCancelFullScreen();
        } else if (document.msExitFullscreen) {
          document.msExitFullscreen();
        }
      } else {
        if (element.requestFullscreen) {
          element.requestFullscreen();
        } else if (element.webkitRequestFullScreen) {
          element.webkitRequestFullScreen();
        } else if (element.mozRequestFullScreen) {
          element.mozRequestFullScreen();
        } else if (element.msRequestFullscreen) {
          // IE11
          element.msRequestFullscreen();
        }
      }
      this.fullscreen = !this.fullscreen;
    },
  },
  beforeDestroy() {
    // 移除对 sessionStorage 的监听
    window.removeEventListener("setItem", () => {});
  },
};
</script>

<style scoped>
@import "../system_assets/css/header2.css";

</style>