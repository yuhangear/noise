<template>
  <!-- 标题栏 -->
  <div class="headerbox">
    <div class="header-content">
      <!-- 左侧：Logo和标题 -->
      <div class="header-left">
        <!-- logo图片 -->
        <div class="logopart">
          <img src="@/views/assets/img/logo.png" alt="Logo" class="logo-img" />
        </div>
        <!-- 标题文字 -->
        <div class="titlebox">
          <!-- 主标题 -->
          <span class="main_title">二次供水噪声监测系统</span>
      
          <!-- 副标题 -->
          <span class="sub_title">Noise Monitoring System</span>
        </div>
      </div>

      <!-- 中间：菜单 -->
      <div class="header-menu">
        <mHead />
      </div>

      <!-- 右侧：全屏和用户信息 -->
      <div class="header-right">
        <div class="header-user-con">
          <div class="header-icon" @click="handleFullScreen">
            <el-tooltip
              effect="dark"
              content="全屏"
              placement="bottom"
              v-if="!fullscreen"
            >
              <img :src="img4" alt="全屏" class="icon-img" />
            </el-tooltip>
            <el-tooltip
              effect="dark"
              content="取消全屏"
              placement="bottom"
              v-else
            >
              <img :src="img5" alt="取消全屏" class="icon-img" />
            </el-tooltip>
          </div>

          <div class="header-icon">
            <el-tooltip effect="dark" content="设置" placement="bottom">
              <img
                :src="img6"
                alt="设置"
                class="icon-img"
                @click="routeTo(2)"
              />
            </el-tooltip>
          </div>
          <div class="header-icon">
            <el-tooltip effect="dark" content="关于" placement="bottom">
              <img :src="img2" alt="关于" class="icon-img" />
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
            <span class="el-dropdown-link">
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
@import "../common_css/variables.css";

.headerbox {
  background-color: var(--bg-primary) !important;
  position: relative;
  box-sizing: border-box;
  width: 100%;
  height: 70px;
  min-width: 1700px;
  color: var(--text-primary);
  border-bottom: 1px solid var(--border-lighter);
  box-shadow: var(--box-shadow-light);
}

.header-content {
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 100%;
  padding: 0 var(--spacing-lg);
  gap: var(--spacing-lg);
}

/* 左侧：Logo和标题 */
.header-left {
  display: flex;
  align-items: center;
  gap: var(--spacing-md);
  flex-shrink: 0;
}

.logopart {
  display: flex;
  align-items: center;
  padding: 0;
}

.logo-img {
  width: 60px;
  height: auto;
}

.titlebox {
  display: flex;
  flex-direction: column;
  justify-content: center;
  font-weight: bold;
  color: #15396b;
  line-height: 1.4;
}

.main_title {
  font-size: 22px;
  font-weight: 600;
  color: var(--text-primary);
}

.sub_title {
  font-size: 12px;
  color: var(--text-secondary);
  font-weight: normal;
}

/* 中间：菜单 */
.header-menu {
  flex: 1;
  display: flex;
  justify-content: center;
  align-items: center;
  min-width: 0;
  margin: 0 var(--spacing-lg);
}

/* 右侧：用户信息 */
.header-right {
  flex-shrink: 0;
  display: flex;
  align-items: center;
}

.header-user-con {
  display: flex;
  align-items: center;
  gap: var(--spacing-sm);
  height: 100%;
}

.header-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  cursor: pointer;
  border-radius: var(--border-radius-base);
  transition: var(--transition-base);
}

.header-icon:hover {
  background-color: var(--bg-secondary);
}

.icon-img {
  width: 21px;
  height: 21px;
  cursor: pointer;
  transition: var(--transition-base);
}

.icon-img:hover {
  opacity: 0.8;
}

.user-avator {
  margin-left: var(--spacing-xs);
  display: flex;
  align-items: center;
}

.user-avator img {
  display: block;
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: 2px solid var(--border-light);
  transition: var(--transition-base);
}

.user-avator img:hover {
  border-color: var(--primary-color);
}

.user-name {
  margin-left: var(--spacing-sm);
  cursor: pointer;
  font-size: var(--font-size-base);
  color: var(--text-regular);
  transition: var(--transition-base);
  display: flex;
  align-items: center;
  gap: 4px;
}

.user-name:hover {
  color: var(--primary-color);
}

.el-dropdown-link {
  display: flex;
  align-items: center;
  gap: 4px;
  color: var(--text-regular);
  transition: var(--transition-base);
}

.el-dropdown-link:hover {
  color: var(--primary-color);
}

/* 响应式设计 */
@media (max-width: 1920px) {
  .titlebox {
    width: auto;
  }
  
  .main_title {
    font-size: 20px;
  }
}

@media (max-width: 1600px) {
  .main_title {
    font-size: 18px;
  }
  
  .sub_title {
    font-size: 11px;
  }
}
</style>