<template>
  <!-- 标题栏 -->
  <div class="headerboxm">
    <!-- 菜单目录 -->
    <div class="menubox">
      <el-menu
        router
        :default-active="$route.path"
        mode="horizontal"
        @select="handleSelect"
        style="padding: 0 0 0 0"
        unique-opened
      >
        <template v-for="item in items">
          <template v-if="item.subs">
            <el-submenu :index="item.index + ''" :key="item.index">
              <template slot="title">
                <img
                  style="width: 28px; height: 28px; margin-right: 5px"
                  :src="item.index == activeId ? item.active : item.img"
                />
                <span slot="title">{{ item.title }}</span>
              </template>
              <template v-for="subItem in item.subs" style=" height: 28px ">
                <el-submenu
                  v-if="subItem.subs"
                  :index="subItem.index + ''"
                  :key="subItem.index"
                >
                  <template slot="title">{{ subItem.title }}</template>
                  <el-menu-item
                    v-for="(threeItem, i) in subItem.subs"
                    :key="i"
                    :index="threeItem.index + ''"
                    >{{ threeItem.title }}</el-menu-item
                  >
                </el-submenu>
                <el-menu-item
                  v-else
                  :index="subItem.index + ''"
                  :key="subItem.title"
                  >{{ subItem.title }}</el-menu-item
                >
              </template>
            </el-submenu>
          </template>
          <template v-else>
            <el-menu-item :index="item.index + ''" :key="item.index">
              <img
                style="width: 28px; height: 28px; margin-right: 10px"
                :src="item.index == activeId ? item.active : item.img"
              />
              <span slot="title" style="font-size: 16px; height: 28px;">{{ item.title }}</span>
            </el-menu-item>
          </template>
        </template>
      </el-menu>
    </div>
  </div>
</template>

<script>
import { mapActions } from "vuex"; //引入vuex方法
import { mapMutations } from "vuex"; //引入vuex方法

export default {
  name: "mHead",
  data() {
    return {
      img: require("../system_assets/img/admin.png"), //用户头像图片
      img2: require("../system_assets/img/help.png"),
      img4: require("../system_assets/img/fullScreen.png"),
      img5: require("../system_assets/img/noFullScreen.png"),
      img6: require("../system_assets/img/setting.png"),
      user_list: [],
      items: [
        {
          index: "/monitor/live",
          title: "实时监测",
          active: require("../system_assets/img/overview.png"),
          img: require("../system_assets/img/overview2.png"),
        },
        {
          index: "/monitor/history",
          title: "历史查询",
          active: require("../system_assets/img/overview.png"),
          img: require("../system_assets/img/overview2.png"),
        },
        {
          index: "/monitor/alert",
          title: "告警管理",
          active: require("../system_assets/img/overview.png"),
          img: require("../system_assets/img/overview2.png"),
        },
        {
          index: "/monitor/device",
          title: "设备管理",
          active: require("../system_assets/img/overview.png"),
          img: require("../system_assets/img/overview2.png"),
        },
        {
          index: "/monitor/set",
          title: "系统设置",
          active: require("../system_assets/img/overview.png"),
          img: require("../system_assets/img/overview2.png"),
        },
      ], //用作菜单栏的加载比较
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

.headerboxm {
  background-color: transparent !important;
  position: relative;
  box-sizing: border-box;
  width: 100%;
  height: 70px;
  color: var(--text-primary);
}

.menubox {
  display: flex;
  justify-content: flex-start;
  align-items: center;
  height: 100%;
  width: 100%;

}

.el-menu {
  border-bottom: none;
  background-color: transparent;
  height: 100%;
  width: 1000px;
}

.el-menu--horizontal {
  border-bottom: none;
}

.el-menu-item,
.el-submenu__title {
  height: 70px;
  line-height: 70px;
  padding: 0 var(--spacing-lg);
  font-size: var(--font-size-base);
  font-weight: 500;
  color: var(--text-regular);
  transition: var(--transition-base);
}

.el-menu-item:hover,
.el-submenu__title:hover {
  color: var(--primary-color);
  background-color: rgba(64, 158, 255, 0.1);
}

.el-menu-item.is-active,
.el-submenu.is-active .el-submenu__title {
  color: var(--primary-color);
  border-bottom: 2px solid var(--primary-color);
  background-color: rgba(64, 158, 255, 0.05);
}

.el-submenu__title {
  display: flex;
  align-items: center;
}

.el-submenu .el-menu-item {
  min-width: 180px;
  height: 40px;
  line-height: 40px;
  font-size: var(--font-size-base);
}

.el-menu-item [class^=el-icon-],
.el-submenu__title [class^=el-icon-] {
  margin-right: var(--spacing-sm);
  font-size: var(--font-size-large);
}

.el-submenu__icon-arrow {
  margin-left: var(--spacing-xs);
  font-size: var(--font-size-small);
}
</style>