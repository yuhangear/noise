<template>
  <!-- 用户信息弹出框 -->
  <el-dialog
    title="用户信息"
    width="500px"
    :visible.sync="isShow"
    :before-close="handleClose"   
    @open="getMyInfo()"
  >
    <el-form :model="myMsg" status-icon>
      <el-form-item label="个人全名" :label-width="formLabelWidth">
        <el-input
          v-model="myMsg.user_name"
          style="width: 320px"
          clearable
        ></el-input>
      </el-form-item>
      <el-form-item label="个人登录名" :label-width="formLabelWidth">
        <el-input
          v-model="myMsg.user_login_name"
          style="width: 320px"
          clearable
        ></el-input>
      </el-form-item>
      <el-form-item label="个人邮箱" :label-width="formLabelWidth">
        <el-input
          v-model="myMsg.user_email"
          style="width: 320px"
          clearable
        ></el-input>
      </el-form-item>
      <el-form-item label="个人电话" :label-width="formLabelWidth">
        <el-input
          v-model="myMsg.user_tel"
          style="width: 320px"
          clearable
        ></el-input>
      </el-form-item>
    </el-form>
    <div slot="footer" class="dialog-footer">
      <el-button type="primary" @click="hideDailog">确 定</el-button>
    </div>
  </el-dialog>
</template>

<script>
import { mapGetters } from "vuex"; //引入vuex方法
import { mapActions } from "vuex"; //引入vuex方法

export default {
  data() {
    return {
      tagsList: [], //标签列表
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

  computed: {
    ...mapGetters("dailog", {
      isShow: "isShow",
    }),
  },
  methods: {
    ...mapActions("dailog", ["hideDailog", "showDailog"]),
    // 获取用户信息
    getMyInfo() {
      this.myMsg = {
        user_name: JSON.parse(sessionStorage.getItem("current_user"))[
          "user_name"
        ],
        user_login_name: JSON.parse(sessionStorage.getItem("current_user"))[
          "user_login_name"
        ],
        user_email: JSON.parse(sessionStorage.getItem("current_user"))[
          "user_email"
        ],
        user_tel: JSON.parse(sessionStorage.getItem("current_user"))[
          "user_tel"
        ],
      };
    },
    // 关闭用户信息弹出框
    handleClose() {
      this.hideDailog();
    },
  },
};
</script>

<style></style>
