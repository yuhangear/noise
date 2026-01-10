<template slot-scope="scope">
  <div class="merchant_view_box">
    <!-- 页首导航 -->
    <el-breadcrumb separator-class="el-icon-arrow-right">
      <el-breadcrumb-item :to="{ path: '/monitor' }">首页</el-breadcrumb-item>
      <el-breadcrumb-item>客户管理</el-breadcrumb-item>
      <el-breadcrumb-item>个人客户</el-breadcrumb-item>
    </el-breadcrumb>

    <!-- 卡片视图 -->
    <div class="merchant-card">
      <el-form :mode="this.queryInfo" label-width="80px">
        <el-row :gutter="30"
          ><!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="7">
            <el-form-item label="用户编号">
              <el-input
                placeholder="请输入内容"
                v-model="queryInfo.userId"
                clearable
                @clear="getUsersList()"
              >
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="用户名称">
              <el-input placeholder="请输入内容" v-model="queryInfo.username">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="5">
            <el-form-item label="企事业机构代码证"
              ><!--查询标签-->
              <!-- 分栏一共占24格，给搜索框7格，添加按钮4格 -->
              <!-- 搜索与添加区域 -->
              <el-input v-model="queryInfo.occ" :disabled="editDisable">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="5">
            <el-button type="primary" @click="queryUsersList(this)"
              >查询</el-button
            >
          </el-col>
        </el-row>
        <el-row :gutter="30"
          ><!-- gutter是指定每个分栏的间隔 -->
          <el-col :span="7">
            <el-form-item label="证件类型"
              ><!--查询标签-->
              <el-select v-model="queryInfo.idType" :disabled="editDisable"
                ><!--slot插槽-->
                <el-option label="请选择" />
                <el-option
                  v-for="idType in idTypes"
                  :key="idType.value"
                  :label="idType.label"
                  :value="idType.value"
                />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="7">
            <el-form-item label="证件号"
              ><!--查询标签-->
              <!-- 分栏一共占24格，给搜索框7格，添加按钮4格 -->
              <!-- 搜索与添加区域 -->
              <el-input v-model="queryInfo.idNo" :disabled="editDisable">
              </el-input>
            </el-form-item>
          </el-col>
          <el-col :span="5">
            <el-form-item label="接水点编号"
              ><!--查询标签-->
              <!-- 分栏一共占24格，给搜索框7格，添加按钮4格 -->
              <!-- 搜索与添加区域 -->
              <el-input v-model="queryInfo.connectId" :disabled="editDisable">
              </el-input>
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
      <el-table :data="userInfos" style="width: 100%" border stripe>
        <el-table-column prop="userId" label="用户号"> </el-table-column>
        <el-table-column prop="username" label="姓名"> </el-table-column>
        <el-table-column prop="address" label="地址"> </el-table-column>
        <el-table-column prop="status" label="状态">
          <template slot-scope="scope"
            ><!--把table里面的内容赋值为scope-->
            <span v-for="option in options">
              <span v-if="scope.row.status == option.value">{{
                option.label
              }}</span>
            </span>
          </template>
        </el-table-column>
        <el-table-column prop="updTime" label="更新时间"> </el-table-column>
        <el-table-column prop="oper" label="操作">
          <template slot-scope="scope">
            <el-button
              type="primary"
              icon="el-icon-search"
              size="mini"
              @click="handleQuery(scope.$index, scope.row)"
            ></el-button>
            <el-button
              type="warning"
              icon="el-icon-setting"
              size="mini"
              @click="handleEdit(scope.$index, scope.row)"
            ></el-button>
          </template>
        </el-table-column>
      </el-table>
      <!-- 分页区域 -->
      <el-pagination
        @size-change="handleSizeChange"
        @current-change="handleCurrentChange"
        :current-page="queryInfo.pagenum"
        :page-sizes="[1, 2, 5, 10]"
        :page-size="queryInfo.pagesize"
        layout="total, sizes, prev, pager, next, jumper"
        :total="queryInfo.pagecount"
      >
      </el-pagination>
    </div>

    <!--个人信息修改弹出框-->
    <el-dialog
      :title="dialogTitle"
      :visible.sync="editDialogVisible"
      width="40%"
      @close="editDialogClosed"
      :close-on-click-model="false"
      style="text-align: center; align-items: center"
    >
      <el-form
        label-position="left"
        :model="editUserForm"
        :rules="editUserFormRules"
        ref="editUserFormRef"
        label-width="70px"
      >
        <el-descriptions class="margin-top" :column="2" :size="size" border>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              用户编号
            </template>
            <el-input v-model="editUserForm.userId" :disabled="true"></el-input>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              用户名称
            </template>
            <el-input
              v-model="editUserForm.username"
              :disabled="editDisable"
            ></el-input>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              证件类型
            </template>
            <el-select v-model="queryInfo.idType" :disabled="editDisable"
              ><!--slot插槽-->
              <el-option label="请选择" />
              <el-option
                v-for="idType in idTypes"
                :key="idType.value"
                :label="idType.label"
                :value="idType.value"
              />
            </el-select>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              证件编号
            </template>
            <el-input
              v-model="editUserForm.idNo"
              :disabled="editDisable"
            ></el-input>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              接水点编号
            </template>
            <el-input
              v-model="editUserForm.connectId"
              :disabled="editDisable"
            ></el-input>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              企事业机构代码证
            </template>
            <el-input
              v-model="editUserForm.occ"
              :disabled="editDisable"
            ></el-input>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              用户地址
            </template>
            <el-input v-model="editUserForm.userAddress" :disabled="editDisable"
              ><el-button
                slot="append"
                icon="el-icon-location-outline"
                @click="getLocation('editUserForm_userAddress')"
              ></el-button
            ></el-input>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              开户用户编号
            </template>
            <el-input
              v-model="editUserForm.openUserId"
              :disabled="editDisable"
            ></el-input>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              经办人证件类型
            </template>
            <el-select v-model="editUserForm.hIdType" :disabled="editDisable"
              ><!--slot插槽-->
              <el-option label="请选择" />
              <el-option
                v-for="idType in idTypes"
                :key="idType.value"
                :label="idType.label"
                :value="idType.value"
              />
            </el-select>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              经办人证件编号
            </template>
            <el-input
              v-model="editUserForm.hIdNo"
              :disabled="editDisable"
            ></el-input>
          </el-descriptions-item>

          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              税务登记号
            </template>
            <el-input
              v-model="editUserForm.taxCode"
              :disabled="editDisable"
            ></el-input>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              税务登记号
            </template>
            <el-input
              v-model="editUserForm.tin"
              :disabled="editDisable"
            ></el-input>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              是否销户
            </template>
            <el-select v-model="editUserForm.isClose" :disabled="editDisable">
              <el-option
                v-for="isClose in isSimpleBoolean"
                :key="isClose.value"
                :label="isClose.label"
                :value="isClose.value"
              />
            </el-select>
          </el-descriptions-item>
          <el-descriptions-item span="1">
            <template slot="label">
              <i class="el-icon-user"></i>
              是否销户
            </template>
            <el-select
              v-model="editUserForm.isTransfer"
              :disabled="editDisable"
            >
              <el-option
                v-for="isTransfer in isSimpleBoolean"
                :key="isTransfer.value"
                :label="isTransfer.label"
                :value="isTransfer.value"
              />
            </el-select>
          </el-descriptions-item>

          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-user"></i>
              企业法人营业执照
            </template>
            <el-upload
              class="upload-demo"
              action="https://jsonplaceholder.typicode.com/posts/"
              :on-preview="handlePreview"
              :on-remove="handleRemove"
              :before-remove="beforeRemove"
              multiple
              :limit="3"
              :on-exceed="handleExceed"
              :file-list="fileList"
            >
              <el-button size="small" type="primary">点击上传</el-button>
              <div slot="tip" class="el-upload__tip">
                只能上传jpg/png文件，且不超过2MB
              </div>
            </el-upload>
          </el-descriptions-item>
          <el-descriptions-item span="2">
            <template slot="label">
              <i class="el-icon-user"></i>
              备注
            </template>
            <el-input
              type="textarea"
              :autosize="{ minRows: 3, maxRows: 5 }"
              v-model="editUserForm.remark"
              :disabled="editDisable"
            ></el-input>
          </el-descriptions-item>
        </el-descriptions>
      </el-form>
      <span slot="footer" class="dialog-footer">
        <el-button @click="editDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="editDialogVisible = false"
          >确定</el-button
        >
      </span>
    </el-dialog>
    <el-dialog
      title="地图定位"
      :visible.sync="showLocation"
      width="1000px"
      append-to-body
    >
      <mymap v-on:listenToMap="showMapInformation"></mymap>
      <div slot="footer" class="dialog-footer">
        <el-button type="primary" @click="editLocationDialogClosed()"
          >确定</el-button
        >
        <!-- <el-button type="primary" v-on:click="editLocationDialogClosed2()">确定</el-button> -->
        <el-button @click="showLocation = false">取消</el-button>
      </div>
    </el-dialog>
  </div>
</template>

<script>
import mymap from "./myMap.vue";
export default {
  name: "attractions",
  components: {
    mymap,
  },
  data() {
    var checkEmail = (rule, value, cb) => {
      // 验证邮箱的正则表达式
      const regEmail = /^([a-zA-Z0-9_-])+@([a-zA-Z0-9_-])+(\.[a-zA-Z0-9_-])+/;
      if (regEmail.test(value)) {
        // 合法的邮箱
        return cb();
      }
      cb(new Error("请输入合法的邮箱"));
    };

    //验证手机号的规则;
    var checkMobile = (rule, value, cb) => {
      // 验证手机号的正则表达式
      const regMobile =
        /^(0|86|17951)?(13[0-9]|15[012356789]|17[678]|18[0-9]|14[57])[0-9]{8}$/;
      if (regMobile.test(value)) {
        return cb();
      }
      cb(new Error("请输入合法的手机号"));
    };
    return {
      fileList: [
        {
          name: "法人营业执照.jpg",
//          url: "https://fuss10.elemecdn.com/3/63/4e7f3a15429bfda99bce42a18cdd1jpeg.jpeg?imageMogr2/thumbnail/360x360/format/webp/quality/100",
        },
      ],
      showLocation: false,
      locationInput: "test",
      address: "",
      options: [
        {
          label: "失效",
          value: 0,
        },
        {
          label: "有效",
          value: 1,
        },
        {
          label: "冻结",
          value: 2,
        },
      ],
      idTypes: [
        {
          label: "居民身份证",
          value: "01",
        },
        {
          label: "军官证",
          value: "02",
        },
        {
          label: "港澳通行证",
          value: "03",
        },
        {
          label: "护照",
          value: "04",
        },
      ],
      usedTypes: [
        {
          label: "住宅用水",
          value: "01",
        },
        {
          label: "工业用水",
          value: "02",
        },
      ],
      isResidences: [
        {
          label: "是",
          value: "01",
        },
        {
          label: "否",
          value: "02",
        },
      ],
      isSimpleBoolean: [
        {
          label: "是",
          value: true,
        },
        {
          label: "否",
          value: false,
        },
      ],
      queryInfo: {
        query: "",
        username: "",
        address: "",
        idType: "01",
        idNo: "",
        pagenum: 1, //当前的页数
        pagesize: 10, //每页的数量
        pagecount: 1, //
      },
      editDisable: false,
      dialogTitle: "提示框",
      userInfos: [], //分页后数据
      userInfos_demo: [
        //假数据
        {
          userId: "10001",
          username: "zuosc",
          userAddress: "上海市普陀区金沙江路 1518 弄",
          addressNo: "110004No1",
          idType: "01",
          idNo: "12345678910",
          connectId: "10001",
          occ: "123123123",
          hIdNo: "123123123123",
          hIdType: "01",
          openUserId: "042x123",
          taxCode: "1231e21e12sad",
          tin: "123asdqw",
          usedType: "01",
          isResidence: "01",
          phone: "18186104388",
          status: 0,
          isTransfer: true,
          isClose: false,
          remark: "",
          registerTime: "2023-09-11 12:23:00",
          updTime: "2023-09-11 12:23:00",
        },
      ],
      editDialogVisible: false,
      editUserForm: {},
      editUserFormRules: {
        email: [
          { requested: true, message: "请输入邮箱", trigger: "blur" },
          { validator: checkEmail, trigger: "blur" },
        ],
        mobile: [
          { requested: true, message: "请输入手机号", trigger: "blur" },
          { validator: checkMobile, trigger: "blur" },
        ],
      },
    };
  },
  created() {},
  methods: {
    change() {
      this.$forceUpdate(); //强制刷新
    },
    getUsersList() {
      //在前端分页代码
      let begin = (this.queryInfo.pagenum - 1) * this.queryInfo.pagesize;
      let end = this.queryInfo.pagenum * this.queryInfo.pagesize;
      this.userInfos = this.userInfos_demo.slice(begin, end);
      this.queryInfo.pagecount = this.userInfos_demo.length;
      //   console.log(this.userInfos_demo.length, this.queryInfo.pagesize, this.queryInfo.pagecount,Math.ceil(this.queryInfo.pagecount));
    },
    queryUsersList(obj) {
      this.getUsersList();
    },
    handleEdit(index, row) {
      console.log(
        "操作第" + index + "个目录:",
        "\n数据为userInfos" + this.userInfos[index].userId
      );
      this.editUserForm = this.userInfos[index];
      this.showEditDialog();
      this.editDisable = false;
      this.dialogTitle = "修改用户信息";
    },
    handleQuery(index, row) {
      console.log(
        "查看第" + index + "个目录:",
        "\n数据为userInfos" + this.userInfos[index].userId
      );
      this.editUserForm = this.userInfos[index];
      this.showEditDialog();
      this.editDisable = true;
      this.dialogTitle = "查询用户信息";
    },
    handleDelete(index, row) {
      console.log("删除第" + index + "个目录");
    },

    handleSizeChange(newSize) {
      console.log(newSize);
      this.queryInfo.pagesize = newSize; //重新指定每页数据量
      this.getUsersList();
    },
    //监听 页码值 改变的事件
    handleCurrentChange(newPage) {
      console.log(newPage);
      this.queryInfo.pagenum = newPage; //重新指定当前页
      this.getUsersList();
    },
    editDialogClosed() {
      this.$refs.editUserFormRef.resetFields();
    },
    showEditDialog() {
      this.editDialogVisible = true;
    },
    getLocation(obj) {
      this.showLocation = true;
      console.log("getlocation:", obj);
      this.locationInput = obj; //记录哪个框唤醒的，后续值输入到哪个框
    },
    editLocationDialogClosed() {
      this.showLocation = false;
      console.log(this.address);
      this[this.locationInput](); //动态选择需要把地图输入到哪个框内
    },
    //定义方法赋值
    editUserForm_userAddress() {
      this.editUserForm.userAddress = this.address;
    },
    handleRemove(file, fileList) {
      console.log(file, fileList);
    },
    handlePreview(file) {
      console.log(file);
    },
    handleExceed(files, fileList) {
      this.$message.warning(
        `当前限制选择 3 个文件，本次选择了 ${files.length} 个文件，共选择了 ${
          files.length + fileList.length
        } 个文件`
      );
    },
    beforeRemove(file, fileList) {
      return this.$confirm(`确定移除 ${file.name}？`);
    },
  },
};
</script>

<style scoped></style>
