<template>
  <!-- <VisualBox3> -->
  <div class="client_system">
    <!-- 头部标题栏 -->
    <v-head></v-head>

  <div class="container1">
    <div class="content-box1"> 
      <div class="content"> 
        <transition name="move" mode="out-in"><!--過度動畫-->
          <keep-alive :include="tagsList"><!--保證在遇到錯誤頁面后切回可以到原頁面-->
            <router-view name="one_my"></router-view><!--vue路由設置，如果配置了路由將替換該區域-->
          </keep-alive>
        </transition>
      </div>
    </div>
  </div>
      
    <!-- 用户信息弹出框 -->
    <el-dialog
      title="用户信息"
      width="500px"
      :visible.sync="isShow"
      :before-close="handleClose"
      @open="getMyInfo()"
    >
      <el-form :model="myMsg" status-icon>
        <el-form-item label="个人全名" label-width="120px">
          <el-input
            disabled
            v-model="myMsg.user_name"
            style="width: 320px"
            clearable
          ></el-input>
        </el-form-item>
        <el-form-item label="个人登录名" label-width="120px">
          <el-input
            disabled
            v-model="myMsg.user_login_name"
            style="width: 320px"
            clearable
          ></el-input>
        </el-form-item>

        <el-form-item label="个人电话" label-width="120px">
          <el-input
            disabled
            v-model="myMsg.user_tel"
            style="width: 320px"
            clearable
          ></el-input>
        </el-form-item>
      </el-form>
      <div slot="footer" class="dialog-footer">
        <el-button
          type="primary"
          @click="hideDailog"
          style="
            background-color: #258cba;
            color: #fff;
            border: 1px solid #258cba;
          "
          >确 定</el-button
        >
      </div>
    </el-dialog>


    
  </div>
  <!-- </VisualBox3> -->
</template>

<script>
import vHead from "./Header2.vue"; //标题栏子组件
// import mHead from "./Header.vue"; //标题栏子组件
import { mapGetters } from "vuex"; //引入vuex方法
import { mapActions } from "vuex"; //引入vuex方法

export default {
  data() {
    return {
      tagsList: ["process"], //标签列表
      myMsg: {
        //用户信息
        user_name: "",
        user_login_name: "",
        user_email: "",
        user_tel: "",
        user_login_pwd: "",
        user_check_pwd: "",
      },
      formLabelWidth: "120px", //标签宽度
    };
  },
  created() {},
  computed: {
    ...mapGetters("dailog", {
      isShow: "isShow",
      listShow: "listShow",
    }),
  },
  methods: {
    ...mapActions("dailog", [
      "hideDailog",
      "showDailog",
      "hideDailog2",
      "showDailog2",
    ]),
    // 获取用户信息
    getMyInfo() {
      this.myMsg = {
        user_name: JSON.parse(sessionStorage.getItem("current_user"))[
          "realName"
        ],
        user_login_name: JSON.parse(sessionStorage.getItem("current_user"))[
          "userName"
        ],
        user_tel: JSON.parse(sessionStorage.getItem("current_user"))[
          "phoneNum"
        ],
      };
    },
    // 关闭用户信息弹出框
    handleClose() {
      this.hideDailog();
    },
  },
  components: {
    vHead,
   
  },
};
</script>

<style scoped>
/* 导入样式 */
@import "../system_assets/css/home.css";
@import "../common_css/variables.css";

.client_system {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  background-color: var(--bg-tertiary);
}

.container1 {
  display: flex;
  flex: 1;
  height: calc(100% - 70px);
  overflow: hidden;
}

.content-box1 {
  flex: 1;
  min-width: 1300px;
  width: 100%;
  left: 0px;
  right: 0;
  top: 0;
  bottom: 0;
  -webkit-transition: left 0.3s ease-in-out;
  transition: left 0.3s ease-in-out;
  background: var(--bg-tertiary);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.content {
  flex: 1;
  overflow-y: auto;
  padding: var(--spacing-md);
  box-sizing: border-box;
}

.new-div {
  flex-grow: 1;
}

/* 对话框样式优化 */
.el-dialog {
  border-radius: var(--border-radius-large);
  box-shadow: var(--box-shadow-dark);
}

.el-dialog__header {
  background: linear-gradient(135deg, var(--primary-color) 0%, var(--primary-light) 100%);
  border-bottom: none;
  padding: var(--spacing-lg);
  border-radius: var(--border-radius-large) var(--border-radius-large) 0 0;
}

.el-dialog__title {
  font-size: var(--font-size-h3);
  font-weight: 600;
  color: #ffffff;
}

.el-dialog__headerbtn .el-dialog__close {
  color: #ffffff;
  font-size: var(--font-size-large);
}

.el-dialog__body {
  padding: var(--spacing-lg);
}

.el-dialog__footer {
  border-top: 1px solid var(--border-lighter);
  padding: var(--spacing-lg);
  background-color: var(--bg-secondary);
}

.dialog-footer .el-button {
  min-width: 80px;
}
</style>
